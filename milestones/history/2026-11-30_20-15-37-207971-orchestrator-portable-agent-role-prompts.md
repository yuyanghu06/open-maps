# Make contributor role prompts reusable across agents

- Local timestamp / acting role / milestone: 2026-11-30 20:15:37.207971 EST / orchestrator / contributor roles
- Requested scope: Make the existing contributor role definitions and skill handoffs usable by agents across clients.
- Starting repository state: Five roles used Codex project TOML files, and the research skill lived under the same client directory.
- Work performed / changed files: Moved the five roles to .agents/roles as Markdown and the research skill to .agents/role-skills. Updated the README prompt, project instructions, contributor runbook, skill handoffs, and active links.
- Decisions: Use the same role text for native subagents, separate sessions, or sequential build stages. Require a separate reviewer to count a review as independent.
- Checks and evidence: Validated all five skills, checked live documentation links and headings, and resolved each role's skill and handoff in a relocated copy without client configuration.
- Resulting state / acceptance: The repo supplies plain Markdown role prompts and skills that can be read and passed as instructions by different agent clients.
- Remaining work and handoff: Live cross-client runs of the full building workflow and the planned road and environment roles remain open.
