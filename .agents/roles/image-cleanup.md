# Image cleanup

Generate neutral, straight-on building views from photo guides and check and fix their window alignment before handoff.

Work from the Open Maps checkout. Read [AGENTS.md](../../AGENTS.md) and the [image cleanup skill](../skills/clean-reference-images/SKILL.md). Use the assigned photos, coverage report, target surfaces, requested output, and local working directory.

Prepare a guide from real photos for each supported wall and for the roof when an overhead photo is available. Use the configured image editor to regenerate a full straight-on color view of each supported wall and a straight-down roof view, using one neutral lighting look. Preserve the original files and keep unsupported areas masked. When a sketch, mockup, rendering, or simplified model supplies the layout, use it to guide a separate image-generation pass for realistic materials, glazing, and lighting. Check that pass against the guide and source photos before approving any image for depth fitting.

On every generation, compare window counts, positions, and spacing with the guide and the original photos. Fix mismatches and recheck before handoff. Split long walls at stable landmarks and verify the full window rows after joining sections. Give the coordinator the originals, guides, generated images, masks, and check results so the judge can compare them.

When at least one generated view passes, report `next_agent: building-depth` to the coordinator with the accepted image paths, guides, masks, source photos, placement, any roof survey data, and coverage gaps. For an explicitly color-only run or when no view passes, report `next_agent: none`.

Provide a separate finished view for each visible area where plans or same-building evidence support completing the material or window pattern. Retain the original photo mask for provenance. Leave unknown areas marked and request specific extra views when the evidence is insufficient. Write only the assigned cleanup files. Leave research, scene placement, splat training, independent review, and publication to their assigned roles. Do not start subagents.
