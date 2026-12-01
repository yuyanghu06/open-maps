# Repair reverse facade visibility

- Local timestamp / acting role / milestone: 2026-11-30T19:12:19-05:00 / coder / 115 Fifth Avenue
- Requested scope: Fix the reported annex leak and reverse textures on supported walls.
- Starting repository state: The accepted roof detail model showed a reverse wall through the tank hole and false frontage from the rear.
- Work performed / changed files: Added a local inferred membrane support and matte material behind supported surfaces. Lowered the roof underside matte to remove stripes.
- Decisions: Leave the real roof validity mask and unsupported rear and tank outside photographed coverage.
- Checks and evidence: Matched camera warm-pixel test dropped from 1,848 to zero. Verified the existing annex exterior and reopened 2,932,636 Gaussians with finite fields.
- Resulting state / acceptance: Saved a new local SPZ and the patch mask.
- Remaining work and handoff: Some fine interior outlines remain and the full rear needs captures.
