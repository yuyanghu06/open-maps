# Plan a checkout-local installer

- Local timestamp / acting role / milestone: 2026-11-30 19:54:36.875634 EST / planner / contributor roles
- Requested scope: Choose a stable layout and working checks for a reusable toolchain.
- Starting repository state: The versions and official platform downloads were available.
- Work performed / changed files: Specified a Python launcher, npm lockfile, and local runtime folders. Planned a test from outside the checkout.
- Decisions: Choose the matching desktop binary at install time. Resolve tools from the launcher's location and keep data paths relative to the caller.
- Checks and evidence: Set acceptance checks for a fresh install, repeat install, native launches, and an SPZ export and render.
- Resulting state / acceptance: The scoped plan was accepted for implementation.
- Remaining work and handoff: Build the installer and document the shared location.
