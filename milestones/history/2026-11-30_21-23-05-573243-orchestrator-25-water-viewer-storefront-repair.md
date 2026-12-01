# Keep the storefronts visible in the browser

- Local timestamp / acting role / milestone: 2026-11-30 21:23:05 EST, orchestrator, 25 Water Street.
- Requested scope: Correct the browser-only dropout found during independent review, then rerender the full model.
- Starting repository state: The exported SPZ and offline SOG renders showed complete storefronts. The local viewer hid several bays at its opening zoom.
- Work performed / changed files: Compared the same camera across the exporter and viewer. Tested point count, graphics backends, and far clipping. Reduced point count for the local asset and increased the minimum footprint of the dense street-level wall samples, preserving their positions and colors.
- Decisions: Preserve the material and street-level layout. Fix the small-point dropout in the asset so the offline viewer can keep its usual camera settings.
- Checks and evidence: Matched browser start crops show the complete storefront strip after repair. Chrome loaded and orbited the local viewer at two viewport sizes. The 3,988,037-point SPZ was rebuilt byte for byte with pinned dependencies and rendered from all 106 saved poses.
- Resulting state / acceptance: Browser coverage repaired for SPZ SHA fc0141038d6626701f07f43fea2d11f4cad2b35fc9155cf96fb0561ac5759084. Independent visual verdict pending.
- Remaining work and handoff: Record the exact independent verdict and hand off the local model, viewer, and saved comparisons.
