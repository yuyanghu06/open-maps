#!/usr/bin/env python3
"""Save one aligned building color image, metric depth grid, and validity mask."""

import argparse
import json
import math
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from PIL import Image


ZERO_CODE = 32768
UNITS_PER_METER = 1000
UINT16_MAX = 65535


def finite_number(value):
    return type(value) in (int, float) and math.isfinite(value)


def read_metadata(path):
    metadata = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(metadata, dict):
        raise ValueError("Metadata must be a JSON object.")
    if metadata.get("surface") not in ("wall", "roof"):
        raise ValueError("Metadata surface must be 'wall' or 'roof'.")
    reference = metadata.get("reference")
    if not isinstance(reference, str) or not reference.strip():
        raise ValueError("Metadata reference must name the physical zero level or wall plane.")
    for key in ("axes", "origin"):
        value = metadata.get(key)
        if not isinstance(value, (str, list, dict)) or not (value.strip() if isinstance(value, str) else value):
            raise ValueError(f"Metadata {key} must be a nonempty description, array, or object.")
    scale = metadata.get("pixel_scale_m")
    if not isinstance(scale, list):
        scale = [scale, scale]
    if len(scale) != 2 or any(not finite_number(value) or value <= 0 for value in scale):
        raise ValueError("Metadata pixel_scale_m must be positive, or [column_size, row_size] in meters.")
    encoding_origin = metadata.get("encoding_origin_m", 0)
    if not finite_number(encoding_origin):
        raise ValueError("Metadata encoding_origin_m must be a finite number.")
    metadata["encoding_origin_m"] = encoding_origin
    return metadata


def read_color(path):
    with Image.open(path) as source:
        has_alpha = "A" in source.getbands() or "transparency" in source.info
        color = source.convert("RGBA" if has_alpha else "RGB")
    color.info.pop("exif", None)
    return color


def read_grid(depth_path, validity_path, size):
    with depth_path.open("rb") as file:
        depth = np.load(file, allow_pickle=False)
    if not isinstance(depth, np.ndarray) or depth.ndim != 2 or depth.dtype.kind not in "fiu":
        raise ValueError("Depth must be a two-dimensional numeric NumPy .npy array in meters.")
    if depth.shape != (size[1], size[0]):
        raise ValueError("Depth grid dimensions must match the color image.")

    with Image.open(validity_path) as image:
        if image.format != "PNG" or image.mode not in ("1", "L", "I", "I;16"):
            raise ValueError("Validity must be a grayscale PNG with values 0, 1, or 255.")
        if image.size != size:
            raise ValueError("Validity mask dimensions must match the color image.")
        mask = np.asarray(image)
    if not np.isin(mask, (0, 1, 255)).all():
        raise ValueError("Validity must use 0 for unsupported pixels and 1 or 255 for usable pixels.")

    valid = mask != 0
    if not valid.any():
        raise ValueError("Validity must mark at least one usable depth pixel.")
    samples = depth[valid].astype(np.float64)
    if not np.isfinite(samples).all():
        raise ValueError("Every usable depth pixel must contain a finite value.")
    return valid, samples


def encode_depth(valid, samples, encoding_origin):
    with np.errstate(over="ignore"):
        codes = np.rint((samples - encoding_origin) * UNITS_PER_METER) + ZERO_CODE
    if ((codes < 0) | (codes > UINT16_MAX)).any():
        raise ValueError("Depth is out of range for 16-bit millimeter values. Adjust encoding_origin_m.")
    encoded = np.full(valid.shape, ZERO_CODE, dtype=np.uint16)
    encoded[valid] = codes.astype(np.uint16)
    return encoded


def depth_preview(valid, samples, low, high):
    preview = np.zeros((*valid.shape, 2), dtype=np.uint8)
    gray = np.rint(255 * (samples - low) / (high - low)) if high > low else 128
    preview[valid, 0] = gray
    preview[valid, 1] = 255
    return preview


def check_output(path):
    if path.exists() or path.is_symlink():
        raise ValueError(f"Output path already exists: {path}")


def write_depth_map(color_path, depth_path, validity_path, metadata_path, output_dir):
    check_output(output_dir)
    metadata = read_metadata(metadata_path)
    color = read_color(color_path)
    valid, samples = read_grid(depth_path, validity_path, color.size)
    encoding_origin = metadata["encoding_origin_m"]
    encoded = encode_depth(valid, samples, encoding_origin)
    low, high = float(samples.min()), float(samples.max())
    metadata.update(
        image_size_px=list(color.size),
        depth_encoding={
            "origin_m": encoding_origin,
            "zero_code": ZERO_CODE,
            "units_per_meter": UNITS_PER_METER,
            "decode_formula": "origin_m + (pixel - zero_code) / units_per_meter",
            "positive_direction": "inward" if metadata["surface"] == "wall" else "upward",
        },
        validity_codes={"unsupported": 0, "usable": 255},
        preview_range_m=[low, high],
    )
    metadata_json = json.dumps(metadata, indent=2, allow_nan=False) + "\n"

    output_dir.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output_dir.parent, prefix=".building-depth-") as temporary:
        staging = Path(temporary) / "face"
        staging.mkdir()
        color.save(staging / "color.png")
        Image.fromarray(encoded).save(staging / "depth.png")
        Image.fromarray(valid.astype(np.uint8) * 255).save(staging / "validity.png")
        Image.fromarray(depth_preview(valid, samples, low, high)).save(staging / "depth-preview.png")
        (staging / "metadata.json").write_text(metadata_json, encoding="utf-8")
        check_output(output_dir)
        staging.rename(output_dir)
    print(f"Wrote {np.count_nonzero(valid):,} usable depth pixels to {output_dir}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--color", type=Path, required=True, help="aligned color image")
    parser.add_argument("--depth-meters", type=Path, required=True, help="aligned height by width NumPy .npy array")
    parser.add_argument("--validity", type=Path, required=True, help="aligned grayscale PNG of usable depth pixels")
    parser.add_argument("--metadata", type=Path, required=True, help="JSON with the surface and coordinate reference")
    parser.add_argument("--output-dir", type=Path, required=True, help="new directory for the five output files")
    args = parser.parse_args()
    try:
        write_depth_map(args.color, args.depth_meters, args.validity, args.metadata, args.output_dir)
    except (OSError, OverflowError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
