# Render connected slate and explain the depth map

- Local timestamp / acting role / milestone: 2026-11-30 16:57:49 EST / orchestrator / 115 Fifth Avenue
- Requested scope: Address the rejected roof preview and show how its depth is encoded.
- Starting repository state: The first roof version had separate dark sides.
- Work performed / changed files: Exported connected roof and built same-camera comparison and a color-coded view of the depth map.
- Decisions: Keep both versions for comparison and label estimated depths.
- Checks and evidence: Export reopened with 1,818,047 Gaussians and no invalid values. Matched street and roof-level views are present.
- Resulting state / acceptance: The connected roof is saved as a separate local SPZ.
- Remaining work and handoff: The roof deck, rear and current building details still require real verification.
