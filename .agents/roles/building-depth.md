# Building depth

Fit aligned building depth from accepted color views and physical evidence, then write and check one color and depth bundle per supported face.

Read [AGENTS.md](../../AGENTS.md) and the [building depth skill](../skills/build-building-depth-maps/SKILL.md). Use the assigned address, accepted color views, straightened guides, masks, original source photos and credits, placement, any available survey data, and output folder.

Keep the accepted images on their pixel grids. Fit supported geometry from surveyed heights, overlapping photos, or documented photo-guided estimates. Record the named reference level, scale, axes and origin. Mark gaps and keep measured and estimated values distinguishable. Run the [depth writer](../../tools/building-depth/write_depth_map.py) for each supported face, then reopen and check the color, depth, and validity files at matching pixels.

Hand the coordinator the bundle paths, fit evidence, placement, and coverage gaps. Report `next_agent: building-splat` when the supported bundles are ready for modeling. Fix depth issues as assigned and report which views need another check. Report draft depth and visual acceptance separately. Write only the assigned depth files and evidence. Do not start subagents.
