# Building depth writer

[write_depth_map.py](write_depth_map.py) packages one already aligned face. It needs Python with NumPy and Pillow. Fit a depth grid using the [building depth skill](../../.agents/skills/build-building-depth-maps/SKILL.md), then run the writer from the repository root.

```sh
python tools/building-depth/write_depth_map.py --color front.png \
  --depth-meters front-meters.npy --validity front-mask.png \
  --metadata front.json --output-dir output/front
```

The color, depth, and mask inputs must already share a pixel grid. Save the depth values as a 2D NumPy `.npy` array in meters, indexed as `[row, column]`. Supply a grayscale validity PNG with 0 for unsupported pixels and 255 or 1 for supported pixels. Use an unused output directory.

Example input metadata for a wall:

```json
{
  "surface": "wall",
  "reference": "Fifth Avenue wall plane through the two outer pilasters",
  "pixel_scale_m": [0.025, 0.025],
  "axes": {
    "columns": "southwest along the wall",
    "rows": "down"
  },
  "origin": "The upper-left pixel center is at the top of the northeast pilaster",
  "fit_method": "photo-guided estimates",
  "sources": ["Reference photo IDs or source URLs"],
  "coverage_gaps": ["Doorway obscured at sidewalk level"]
}
```

Use `surface: "wall"` with signed distances, positive inward. Use `surface: "roof"` with heights positive upward from a named level. Supply a single `pixel_scale_m` number for square pixels or a pair in column, row order. Include placement, source credits, and measured and estimated regions in the metadata. For example, retain the paths to any separate maps showing which values came from measurements. The writer keeps those fields.

The outputs are `color.png`, `depth.png`, `validity.png`, `depth-preview.png`, and `metadata.json`. For valid pixels, decode meters as `encoding_origin_m + (depth_pixel - 32768) / 1000`. The optional `encoding_origin_m` defaults to 0. For a roof near 41 m above sidewalk level, set it near the measured height to keep millimeter offsets in range. Keep the input values referenced to the sidewalk. The preview shows depth variation. Read metric values from the 16-bit depth file together with validity and metadata.

The older [115 Fifth Avenue proof](../../proofs/115-fifth-avenue/orthographic-restart/info.md#what-the-depth-files-mean) stores wall projections as positive outward. To import those walls, decode the old offsets, negate them, and pass the result as meters. To import its roof, decode its heights as `34.25 + (depth_pixel - 32768) / 1000` and supply an encoding origin of 34.25 m to preserve the stored offsets. Modelers reading new bundles need to apply their recorded sign and reference level.
