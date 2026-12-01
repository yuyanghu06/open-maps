# Add an all-building evaluation skill and research restart

- Local timestamp / acting role / milestone: 2026-11-30T19:38:51-05:00 / orchestrator / contributor roles
- Requested scope: Turn the splat review into a skill for any building and restart research when the judge requests changes.
- Starting repository state: The judge role had an all-angle checklist. Revisions went directly to the modeler.
- Work performed / changed files: Added the review skill, connected it to the judge, and documented the research restart in the contributor instructions and research role.
- Decisions: Adapt the camera sweep to the model, separate visual defects from evidence gaps, and reuse verified inputs on subsequent passes.
- Checks and evidence: Skill validator passed. Parsed both updated role files and checked local links and next-agent routing across the skill and contributor instructions.
- Resulting state / acceptance: Failed reviews return the relevant building to research with matched camera evidence and an explicit retest.
- Remaining work and handoff: Try the complete research-to-retest cycle on a live contribution.
