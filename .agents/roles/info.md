# Open Maps agent roles

These Markdown files are the role prompts. For each assignment, give the worker the role text, its linked skills, the task, the relevant inputs, and its output folder. Open Markdown links relative to the document and run tool commands from the checkout root unless a step says otherwise. If the worker cannot read the checkout directly, give it the instruction text and the files it needs.

- [Research](research.md) confirms the place, finds usable photos, checks rights, and reports coverage.
- [Image cleanup](image-cleanup.md) prepares neutral, straight-on views and records how they were checked.
- [Building depth](building-depth.md) fits depth on the accepted color grids and writes aligned color, depth, and validity files for the modeler.
- [Building splat](building-splat.md) uses [build-splat](../skills/build-splat/SKILL.md) to export a closed, continuously finished building with sources recorded for the visible surfaces.
- [Judge](judge.md) uses [review-rendered-scene](../skills/review-rendered-scene/SKILL.md) to check whether the entire building passes as the real place on the map and return failed views to research.

Use subagents or separate sessions where available. A single agent can carry out the build stages in order. For independent review, start a separate worker or session with the judge prompt, exact export, source evidence, and saved camera poses. Keep review marked pending until an independent judge can complete it. The coordinator follows the `next_agent` handoffs in the [contributor runbook](../../CONTRIBUTE_CELL.md).
