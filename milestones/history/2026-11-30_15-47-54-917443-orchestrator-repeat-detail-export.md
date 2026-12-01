# Repeat the Bobst direct texture export

- Local timestamp / acting role / milestone: 2026-11-30T15:47:54-05:00 / orchestrator / Bobst Library proof of concept
- Requested scope: Rerun the sharper splat and identify whether the comparison panels were training inputs.
- Starting repository state: The direct SPZ and two matched-camera close-up comparisons were available.
- Work performed / changed files: Repeated the direct export from the three existing composite wall textures and rendered wide southwest and north views from the new file.
- Decisions: Used the same 0.08 m sample spacing and wall positions. Saved the new render outputs alongside the previous test.
- Checks and evidence: The new SPZ matches the earlier direct export byte for byte. SplatTransform reopened 1,314,088 Gaussians. Both 1400 × 1100 PNGs opened and were visually checked.
- Resulting state / acceptance: Repeatability confirmed. The comparison panels are renders, and the flat wall image is the actual input.
- Remaining work and handoff: The north doorway remains a preview, and physical wall depth and map placement are still unverified.
