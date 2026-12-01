# Add the manual cleanup tool

- Local timestamp / acting role / milestone: 2026-11-30T15:10:12-05:00 / coder / Bobst Library proof of concept
- Requested scope: Straighten walls and fill only selected regions from permitted donors.
- Starting repository state: The first proof had a scratch-only texture preparation workflow.
- Work performed / changed files: Added prepare_texture.py with four-corner warps, polygon masks, an optional donor validity mask, and a separate preview donor.
- Decisions: Keep unknown selected areas transparent unless the preview path is explicitly chosen.
- Checks and evidence: A small CLI fixture checked geometry, donor validity, unchanged pixels outside masks, and overwrite protection.
- Resulting state / acceptance: The utility is ready for repeatable manual cleanup.
- Remaining work and handoff: Compare it with the actual building renders.
