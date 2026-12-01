# Add window depth that reads during camera motion

- Local timestamp / acting role / milestone: 2026-11-30 21:06:57 EST, building-depth, 25 Water Street.
- Requested scope: Fit the new finishes to physical window recesses, jambs, sills and heads.
- Starting repository state: Earlier glass had shallow color transitions that looked flat from the sidewalk.
- Work performed / changed files: Added sampled side surfaces to the exporter and saved three aligned color, depth and validity bundles with original photo support masks.
- Decisions: Keep the placed footprint and openings. Use photo-based estimates for the recesses.
- Checks and evidence: The independent fit check sampled 204 wall segments and found no positive-depth center outside the solid. The largest modeled depth is 0.325 m. The three depth bundles round-trip to 0.5 mm.
- Resulting state / acceptance: Placement and fitted depth passed. A separate final judge still decides realism.
- Remaining work and handoff: Repeat the failing map and sidewalk poses on the exact export.
