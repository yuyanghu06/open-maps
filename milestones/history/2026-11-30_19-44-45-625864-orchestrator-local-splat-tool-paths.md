# Record the verified splat tool paths

- Local timestamp / acting role / milestone: 2026-11-30T19:44:45-05:00 / orchestrator / contributor roles
- Requested scope: Check where the installed splatting software is recorded and make its paths available through the splat skill.
- Starting repository state: The skill named Brush and SplatTransform. The Mac proof runs used binaries in a temporary tools directory.
- Work performed / changed files: Recorded the installed paths and versions in project notes and linked them from the skill and contributor guide.
- Decisions: Keep machine-specific paths in the notes and support PATH or explicit executable locations in the skill.
- Checks and evidence: Ran both documented executables with the exact version-check snippet. The skill validator passed.
- Resulting state / acceptance: Verified Brush 0.3.0 and SplatTransform 3.12.0 are discoverable through the project instructions.
- Remaining work and handoff: Recheck the temporary paths before a later build.
