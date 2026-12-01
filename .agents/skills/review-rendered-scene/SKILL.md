---
name: review-rendered-scene
description: Independently decide if an exported building looks complete, recognizable, and realistic on the map. Check all angles and send failed renders back to research.
---

# Review a building splat

## 1. Establish the evidence

Open the exact export being evaluated and record its path and identifier or checksum. Keep the export read-only and save review evidence separately. Use the footprint, original photos, placement, height evidence, color and depth images, and validity masks for that version. Review the scenes where the user reported a defect. Record the surfaces the evidence covers and the places with approximate or missing detail.

## 2. Set cameras for this building

Derive the camera target, orbit distance, and heights from the building's footprint, grade, roof, and tallest sections. Frame the entire building and keep its ground contact visible in the street sweep. Move closer at the supported approach to each entrance and at complicated joins. For stepped or multiwing buildings, add views of the recesses, connecting wings, and levels that a single orbit would miss.

Review a full 360° orbit at street, facade, roof, and steep aerial heights. Save frames at 15° intervals or closer and inspect each frame. Add face-on and corner views, grazing angles, straight overhead, and views below if the viewer permits them. Inspect the rear, exposed light wells, setbacks, and roof. Include normal map framing and the user-reported view. Save position, target or orientation, field of view, and resolution for each pose. For an assembled cell, also check the joins with adjoining buildings, sidewalks, and roads.

## 3. Find the surface causing each defect

- Compare the complete exterior with the evidence. Check the footprint, scale, ground contact, silhouette, roof profile, and opening layout. Trace the appearance to the edges of every visible wall, return, setback, light well, and roof surface. Check that window rows, masonry, cladding, and roof materials meet correctly at corners and level changes.
- Treat photo-shaped patches, exposed fallback color, abrupt changes at mask edges, cut-off window rows, and defining doors or roof features reduced to blocks as failures. Check normal map framing and zoom in on suspect boundaries. A real unfenestrated wall can pass when its material and edges match the evidence. Check reconstructed appearance against plans, other views, or verified repetition on that same building.
- Compare a close face-on view with an oblique view of the same detail. Check that real projections shift and partially hide recessed surfaces as the camera moves. Sample the matching color, depth, and validity pixels through the feature. Label numbers as model dimensions unless verified against a measurement.
- Look above, around, and behind thin or incomplete surfaces. Check for see-through walls, rear views showing the backs of street photos, floating pieces, inverted textures, duplicate objects painted into another surface, distorted edges, clipping, and seams that flash during movement.
- Trace a suspect image area to its actual surface before proposing a fix. For example, compare the roof color and mask with a roof-only render or a view from behind. A wall visible through a roof opening calls for a different fix from wall color baked into the roof texture.

## 4. Check realism against real photos

Compare the rendered building with photos of the same building from comparable angles and distances. Use at least one normal map view and one sidewalk view. Include elevated views where photos show the roof or upper facade. Use close crops to diagnose a difference when it is already visible at the intended viewing distance. Note any important differences in camera angle, date, or lighting.

- Check that brick, stone, glass, and metal have the color, surface detail, and variation visible in the photos. Look for identical panes, repeated wear or reflection patterns, and broad flat fills where the actual materials vary.
- Check that window recesses, trim, and projections cast or block light in believable ways. Compare how they look from two angles. Look for uniformly shaded walls, flat printed details, or overly clean edges that make the structure read as an illustration or a game asset.
- When reviewing an assembled map scene, also check that the building meets the sidewalk and surrounding scene naturally. For an isolated building, use the scene's framing to understand the view and judge the building surfaces themselves.

Record realism as `pass`, `fail`, or `review_pending` separately from completeness, building identity, and photo coverage. Include the render, camera pose, reference photo, and visible difference for each material failure. Allow changes in lighting and small reconstructed details that still read plausibly at the intended scale. Fail visible stylization that materially changes that impression. A recognizable building with complete surfaces can still fail this check. If evidence is insufficient to make the comparison and there is no demonstrated failure, mark realism pending.

## 5. Report and restart the cycle

Record the decision for the exact export as `accept`, `request_changes`, or `review_pending`. Report visual quality and photo or geometry coverage separately. State the completed camera groups and any views still pending. Each issue should name the subject and surface, show the failing frame and saved pose, cite the relevant evidence, and give an observable retest. Describe where the failure comes from when the evidence identifies it.

Accept only when the building looks like the actual place and every visible exterior surface looks finished across the sweep. Acceptance also requires a passing realism check. Request changes if realism fails or a placeholder, exposed texture boundary, unsupported defining feature, or other material defect remains. Keep the result a draft. Mark review pending if the camera sweep or an evidence check is still in progress. Missing photos can coexist with acceptance when other evidence supports a credible reconstruction of the visible exterior.

On `request_changes`, report `next_agent: research` to the coordinator. Send the failing poses, coverage or geometry questions, and available source references. The coordinator restarts **research → image cleanup → building depth → building splat → evaluation** for the affected building. Research checks existing evidence first and looks for additional views or measurements where needed. The next stages can reuse inputs that already passed. If the evidence still leaves a gap, record the view or measurement needed to resolve it.

On the revised export, repeat the exact failing poses and compare nearby angles for regressions. Repeat the complete sweep before acceptance. Include a before-and-after comparison for each reported defect. Report which surfaces are photo-backed, reconstructed from other evidence, or unresolved. Any unresolved surface that makes the building visibly incomplete keeps the result at `request_changes`.
