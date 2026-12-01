# Check the writer on wall and roof data

- Local timestamp / acting role / milestone: 2026-11-30T19:22:23.003464-05:00 / Tester / Contributor roles
- Requested scope: Verify the command with controlled examples and the real Fifth Avenue color and depth grids.
- Starting repository state: The new writer accepted fitted metric grids, a matching color image, a validity mask, and placement metadata.
- Work performed / changed files: Ran a synthetic signed wall and tall roof, then round-tripped one existing Fifth Avenue wall and its measured roof in scratch.
- Decisions: Converted the legacy wall sign and used the existing 34.25 m roof encoding origin.
- Checks and evidence: Reopened true 16-bit grayscale PNGs. Color and validity matched. Every usable wall and roof depth decoded exactly. Size, invalid sample, range, and collision checks rejected bad inputs.
- Resulting state / acceptance: PASS for per-face file writing and input checks.
- Remaining work and handoff: Depth fitting and review of a new export still need a live run.
