---
name: build-building-depth-maps
description: Build aligned color and depth images of a real building from reference photos and available height data. Validate the resulting geometry from every direction.
---

# Build building depth maps from images

## 1. Gather evidence for each surface

Start with the building address, an output folder, and the available reference photos. When image cleanup hands off a building, use its approved color images, straightened guides, masks, and the original research. For a standalone run, gather reusable front, side, rear, corner, and elevated views. Look for a mapped footprint and an aerial laser survey when available. Record the original source, date, license, and which surfaces each photo actually shows.

Make a coverage list for the walls, roof, entrances, and any important details. Mark hidden or undocumented areas and say which additional view would resolve each gap.

## 2. Make one aligned color image per face

Use the accepted cleaner images when available. Use matching landmarks to straighten each wall into a straight-on view with parallel edges. Use a straight-down view for the roof. Treat angled returns, setbacks, and sloping roof faces as separate surfaces where needed. Record the crop, orientation, scale, and matching corners so the color image can be placed on the footprint later.

When using an image editor, attach the original references and the straightened guide. Follow [clean-reference-images](../clean-reference-images/SKILL.md) and use a prompt like this.

> Make a straight-on view of this wall, or a straight-down view if this is the roof. Use neutral overcast lighting. Preserve the outline, window count and spacing, door positions, masonry joints, and permanent features. Remove cars, poles, and other foreground clutter where the references show what lies behind them. Keep unsupported areas marked.

Compare every result with the references. If a long wall gains or loses windows, split it at fixed landmarks such as stone piers, regenerate the sections, and verify the full row after joining them. Save the originals, guides, edited color images, and masks.

## 3. Fit depth to the same pixel grid

Use the finished color layout to align reconstructed areas to the same building planes and verified feature positions. Keep masks for original photo support alongside the color and depth used in the export. Label inferred window or wall depth in the metadata. A missing source photograph must not leave a visible hole or exposed placeholder in an accepted map model.

Define what a depth value means before computing it. For walls, use signed meters from a named wall plane, with recesses positive inward and projections negative. For the overhead roof, use height above a named reference level. Record the axes, units, origin, and pixel scale.

- **With survey data**, register the measurements to the color image. Fit decks, slopes, skylights, and raised sections individually. Filter isolated returns and smooth only within the same physical surface. Preserve real steps and edges.
- **With overlapping photos**, use camera positions and repeated landmarks to recover depth when the views support it. Tie the result to known dimensions or the footprint.
- **With sparse photos**, mark the wall plane and visible outlines. Estimate depth for supported forms such as projecting trim, window recesses, stair treads, and dormers. Label those values as estimates. A depth model can suggest shapes, and known dimensions are needed to give those shapes a metric scale.

Build the supported surfaces that become visible from an angle. For example, give a dormer a projecting front, returns on its sides, and glass behind the rim where the evidence supports those pieces. Connect them to the roof so they can hide one another correctly as the camera moves. Where a new raised feature replaces a detail painted on the deck, check for a flat duplicate. Keep unsupported areas outside the validity mask.

## 4. Save the color, depth, and validity together

Use the [reusable depth-map writer](../../../tools/building-depth/write_depth_map.py) from the repository root after fitting each face. Give it the aligned color image, a 2D NumPy array of depth values in meters, the depth validity PNG, and a JSON record for the face. Write to a new folder for each face.

```sh
python tools/building-depth/write_depth_map.py --color accepted-face.png \
  --depth-meters fitted-meters.npy --validity fitted-validity.png \
  --metadata face-metadata.json --output-dir output/face
```

The writer saves `color.png`, 16-bit `depth.png`, `validity.png`, `depth-preview.png`, and `metadata.json`. All images use the same dimensions, crop, and orientation. Check that the files reopen and sample a few known features at the same pixel coordinates in color and depth.

Save the sources, camera placement, fit method, measured and inferred areas, and coverage gaps in the input metadata. The writer encodes millimeter offsets as `round((meters - encoding_origin_m) * 1000) + 32768`. Its default encoding origin is zero. For a tall roof, choose an encoding origin near the measured heights and still supply meters above the named physical reference level. A zero validity pixel identifies unusable depth. See the [writer input and output guide](../../../tools/building-depth/info.md) for metadata and legacy proof conversion.

## 5. Review the exported geometry from every direction

Render the actual export. In the contributor workflow, give the depth pairs and placement notes to the orchestrator, who passes them to the modeler and starts the independent [judge](../../roles/judge.md) once the export is ready. Have the evaluator sweep 360° at street, facade, roof, and steep aerial heights. Save views every 15° or closer. Include overhead, rear, corners, grazing angles, close-ups of joins, and underneath if the camera can reach it.

Use matched straight-on and oblique views to check whether rims hide part of the glass, sills project, and roof pieces meet. Sample the matching depth pixels through a feature and its surroundings. Report these as model dimensions unless verified against measurements.

Check for floating parts, ripples, doubled features, wall textures showing through roofs, and street photos visible from behind. For each defect, save the camera pose and exact location. Fix the responsible image, mask, depth layer, or geometry. Rerender the same camera and nearby angles, then repeat the full sweep. Report visual acceptance and missing coverage separately. If the export is still pending, report the depth pairs as ready for modeling and leave visual acceptance pending.
