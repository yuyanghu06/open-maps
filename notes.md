# Project notes

- 2026-11-30. Start building research with online photos from multiple angles found by street address and name. Use COLMAP to improve camera alignment when the photos support it. The [Bobst Library proof of concept](proofs/bobst-library/info.md) records the first local Brush result. The [contributor runbook](CONTRIBUTE_CELL.md) describes the grid workflow.
- 2026-11-30. Add an image cleanup step before Brush. Compare matching photos first, then track any generated fills as inferred previews. The [contributor setup](CONTRIBUTE_CELL.md#image-editor-and-credentials) requires a multi-reference image editor for the full workflow and describes the planned local key entry.
- 2026-11-30. For the [115 Fifth Avenue restart](proofs/115-fifth-avenue/orthographic-restart/info.md), look for reusable photos of the front, sides, back and roof. Generate one straight-on color image per observed face and a matching depth map before fitting a splat. Use a straight-down roof image and measured heights where available.
- 2026-11-30. The [building splat role](.agents/roles/building-splat.md) closes supported building geometry with solid, blank walls in matching building colors where photo detail is missing. Follow the footprint, heights, setbacks, and roof edges.
- 2026-11-30. The [splat-building skill](.agents/skills/build-splat/SKILL.md) takes the accepted depth bundles through placement, local export, and an independent review.
- 2026-11-30. The [evaluation skill](.agents/skills/review-rendered-scene/SKILL.md) scales the camera sweep to each building. When the judge requests changes, restart at research and carry forward the exact failing poses.

## Local splat tool paths

Use the [checkout-local splat installer](tools/splat/info.md) to install and verify Brush and SplatTransform under `tools/splat/.runtime/`. Run the [splat skill](.agents/skills/build-splat/SKILL.md) with the same launcher in each checkout.
