# Plan a reusable per-face depth writer

- Local timestamp / acting role / milestone: 2026-11-30T19:22:23.002465-05:00 / Planner / Contributor roles
- Requested scope: Inspect the existing depth scripts and plan the contributor role and writer.
- Starting repository state: Fifth Avenue wall and roof proofs used different offset signs, reference levels, and output filenames.
- Work performed / changed files: Compared the proof formats and defined the new writer inputs, metadata, and acceptance tests.
- Decisions: Keep existing proof data in place. Use positive inward for new wall inputs and a separate encoding origin for tall roofs.
- Checks and evidence: Reviewed the old readers, encoders, and measured roof range.
- Resulting state / acceptance: The plan calls for a reusable writer for fitted depth grids and a separate independent export review.
- Remaining work and handoff: Implement and check wall, roof, and failure cases.
