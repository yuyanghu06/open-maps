# Write the Open Maps image cleanup role

- Local timestamp / acting role / milestone: 2026-11-30T16:07:09.371797-05:00 / Orchestrator / Contributor roles
- Requested scope: Define an image cleaner and a model-agnostic skill covering edits, inputs, and API credentials.
- Starting repository state: The cleanup guide described the manual process and local proof runs. The role definition and reusable skill were still planned.
- Work performed / changed files: Added the standalone cleanup agent and skill. Updated the contributor prompt, project role notes, and cleanup guide. Documented image attachment, masks, source checks, API environment keys, and repair records.
- Decisions: Use the configured editor with the smallest repair region needed. Preserve observed source pixels and keep inferred areas visible in the handoff.
- Checks and evidence: Validated the skill and TOML and checked relative links. Local Codex listed the cleaner role and cleanup skill. The validation made no image API calls.
- Resulting state / acceptance: Cleanup instructions are available in the checkout and linked from the runbook.
- Remaining work and handoff: The optional provider launcher and hidden key prompt still need implementation and a live run.
