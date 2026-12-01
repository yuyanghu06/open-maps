---
name: build-splat
description: Build and export a placed Open Maps Gaussian splat from prepared photos or aligned color and depth. Use for local fitting, solid building geometry, SPZ export, and render checks.
---

# Build a placed splat

## 1. Check the handoff

Use the assigned subject, placement, original photo credits, coverage notes, and output directory. For a building, gather the footprint, height or roof evidence, and the accepted color, depth, validity, and metadata files for each wall or roof. If a building footprint crosses the assigned cell edge, record it as outside that cell's scope and move on. Use the [building depth skill](../build-building-depth-maps/SKILL.md) when aligned depth pairs still need to be prepared.

Open the input bundles and check that their dimensions match. Decode only valid depth pixels using their saved scale and reference level. In a bundle made by the project's depth writer, decode meters as `encoding_origin_m + (value - 32768) / 1000`. The new wall bundles use positive inward depth. Some older proof exporters use positive outward offsets. Convert once at that boundary. Roof depths measure height above the named level. Check axis directions and a visible corner or floor against the footprint before projecting color into space.

## 2. Build the supported shape

Place surfaces in the cell's coordinate frame using the footprint, known heights, and roof shape. Use the depth maps to position trim, recesses, steps, and roof levels. Join adjacent surfaces along the same edges. At depth steps, check the sides of projecting features from oblique angles and use the evidence to fit those sides. Keep details such as a skylight clear of any flat copy left in the deck image.

Build a closed, opaque building exterior wherever the geometry is known. Use photo masks to track source evidence. Finish visible gaps with building-matched materials and the layout supported by plans, other views, or verified repetition on the same building. Keep whole window rows and material lines intact through joins, returns, setbacks, and roof edges. Use plain materials where the real building is plain. Exposed placeholders, abrupt photo cutoffs, or unresolved defining details keep the result a draft. Keep the original masks and identify reconstructed areas separately.

For a road or surrounding feature, use its assigned geometry and evidence. Align the surface to the same cell coordinates and check its joins with the building, ground, or neighboring features.

## 3. Fit and export locally

Use the [checkout-local splat toolchain](../../../tools/splat/info.md). From the repository root, run `python3 tools/splat/toolchain.py install` once, then `python3 tools/splat/toolchain.py check` before a build. The launcher uses the pinned installs under `tools/splat/.runtime/` and chooses the correct platform directory. Record the installed tool versions with the export.

Run Brush through `python3 tools/splat/toolchain.py brush` with the dataset path and fitting options. Use calibrated, overlapping photos or posed views rendered from the aligned surfaces. Preserve camera poses, intrinsics, and masks. With generated training views, leave areas outside coverage masked or out of the frame. Generated views inherit the evidence limits of the source surfaces. See the [Bobst Brush run](../../../proofs/bobst-library/info.md) for an example.

When using reviewed color and depth with a known footprint, a direct export is suitable for a local proof. Place colored Gaussians on the supported surfaces and compare the result at oblique angles. The [115 Fifth Avenue proof](../../../proofs/115-fifth-avenue/orthographic-restart/splat/info.md) documents this path. Keep the Brush fit or direct export that best preserves the supported shape and appearance. Record which method produced the deliverable.

Write a binary Gaussian PLY with the position, rotation, scale, opacity, and color fields, then compress it with the local SplatTransform CLI. Reopen the SPZ and check the point count and finite values before rendering it.

```sh
python3 tools/splat/toolchain.py splat-transform building.ply building.spz
python3 tools/splat/toolchain.py splat-transform building.spz --stats json null
```

## 4. Review and hand off

Render the exported SPZ. Check the street front and at least one close oblique view while building, then hand the exact export to the [independent judge](../../roles/judge.md) for a full orbit at several heights. Include overhead, rear, corners, grazing views, and the underside when the viewer permits it. Look for translucent joins, reversed facade photos showing from behind, floating parts, and walls or fixtures showing through the roof. Keep camera poses fixed when checking a repair and repeat the full sweep on the revised export.

Hand off the SPZ, manifest, review cameras, evidence images, source credits, alignment, and files used to reproduce the export. Identify photo-backed, reconstructed, and unresolved surfaces in the manifest. The model is ready for the map once the independent judge passes its entire visible exterior. The coordinator handles any submission after review.
