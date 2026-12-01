# Implement the building depth writer

- Local timestamp / acting role / milestone: 2026-11-30T19:22:23.003322-05:00 / Coder / Contributor roles
- Requested scope: Write a local command that stores one aligned color and depth bundle.
- Starting repository state: The repository had per-proof scripts and no shared writer.
- Work performed / changed files: Added tools/building-depth/write_depth_map.py using NumPy and Pillow.
- Decisions: Require explicit validity and placement data. Stage all five files before publishing the face folder.
- Checks and evidence: Checked signed wall offsets, roof offsets, masked pixels, 16-bit PNG format, and failed writes in scratch.
- Resulting state / acceptance: The writer exports color, depth, validity, a preview, and metadata.
- Remaining work and handoff: Run independent replay and failure tests.
