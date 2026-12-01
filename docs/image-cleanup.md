# Generate building views for a splat

1. **Make photo guides.** Straighten several reusable photos into one guide per photographed wall. Use an overhead photo aligned to the footprint for the roof. Keep the source images and mark missing areas and the expected window layout.
2. **Generate the views.** Give the configured image editor the guides and original photos. Request one full straight-on color view per supported wall and a straight-down roof view where the overhead photo supports it. Use the same neutral lighting and white balance everywhere. Keep the real material colors and remove flags, banners, street clutter, glare, and strong distracting reflections where the photos support the uncovered detail.
3. **Generate realistic color from drawings.** When the layout comes from a sketch, architectural mockup, or simplified model, use it as the guide for a separate realistic generation pass. Keep the shape and openings, and use applicable photos for materials and lighting. Verify the finished image before handoff.
4. **Check and fix.** Compare each generated view with the guide and the original photos. Match every row's window count, positions, and spacing. Fix and recheck any mismatch before handing off the view. Split long walls at fixed features such as stone piers and recheck all rows after joining the panels. Keep unknown areas masked.

Hand off the accepted color images and their guides, masks, and original photo evidence. Report `next_agent: building-depth` so the orchestrator starts the [depth agent](../.agents/roles/building-depth.md) with those files. Any additional Brush training angles use known cameras and photographed surfaces.

The [image cleanup role](../.agents/roles/image-cleanup.md) uses the [cleanup skill](../.agents/skills/clean-reference-images/SKILL.md) for prompts, checks, and handoff. [Contributor setup and credentials](../CONTRIBUTE_CELL.md#image-editor-and-credentials)
