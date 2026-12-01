# Render the roof and test standard angles

- Local timestamp / acting role / milestone: 2026-11-30 16:53:25 EST / orchestrator / 115 Fifth Avenue
- Requested scope: Try visible roof depth and a repeatable set of virtual cameras.
- Starting repository state: The previous proof had a sloped roof image and separately applied street wall relief.
- Work performed / changed files: Built the 13-dormer recipe, converted a full-resolution SPZ, rendered four matched camera angles, and added a standard plan with three views relative to one roof face.
- Decisions: Use repeatable viewpoints relative to the surface. Keep the local generated roof separate from the earlier proof.
- Checks and evidence: The SPZ has 2,031,189 Gaussians and reopened without invalid values. Captured angles demonstrate the new front and return surfaces.
- Resulting state / acceptance: The roof preview, camera definitions, and render comparisons are saved.
- Remaining work and handoff: The street roof geometry uses visual estimates. The actual deck and rear still need references.
