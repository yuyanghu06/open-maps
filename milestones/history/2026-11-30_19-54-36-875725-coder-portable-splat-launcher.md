# Build the local splat launcher

- Local timestamp / acting role / milestone: 2026-11-30 19:54:36.875725 EST / coder / contributor roles
- Requested scope: Install and run both pinned splat tools inside the checkout.
- Starting repository state: Upstream artifacts and the checkout layout had been chosen.
- Work performed / changed files: Added tools/splat/toolchain.py, the npm package and lockfile, and ignore rules for installed files.
- Decisions: Verify the Brush archive before extracting. Check versions before putting the tools in their final locations.
- Checks and evidence: Python 3.9.6 passed compilation, clean-checkout error handling, archive checks, forwarding paths with spaces, caller working directory, and child exit status.
- Resulting state / acceptance: The launcher and dependency files were ready for end-to-end checks.
- Remaining work and handoff: Run the real installer and verify its installed executables.
