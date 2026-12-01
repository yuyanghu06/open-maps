# Hand building research to image cleanup automatically

- Local timestamp / acting role / milestone: 2026-11-30T19:08:17.329896-05:00 / Orchestrator / Contributor roles
- Requested scope: Start image cleanup when research finishes and check whether the cleaner produces depth maps.
- Starting repository state: The research role returned photos to the orchestrator. The contributor runbook listed cleanup as the next step. The cleaner's standard handoff was generated color views and evidence.
- Work performed / changed files: Added the next agent marker to the research skill and role. Updated the project instructions, contributor runbook, and role skill guide. Checked the Fifth Avenue depth outputs and scripts.
- Decisions: The orchestrator launches the cleaner on a handoff with usable building photos. Partial photo coverage can proceed. Explicitly research-only requests and reports with no usable photos end with the research findings.
- Checks and evidence: The skill validator passed. Checked both role definitions, the handoff directions, and local links. The Fifth Avenue proof shows depth maps made with separate scripts from annotated wall estimates and roof survey heights.
- Resulting state / acceptance: The agent instructions define an automatic research-to-cleaner handoff. A live end-to-end run of that handoff has yet to be checked.
- Remaining work and handoff: Apply the handoff in a live contributor run. The cleaner's standard output remains generated color imagery and check evidence.
