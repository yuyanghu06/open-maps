# Verify the upstream splat tools

- Local timestamp / acting role / milestone: 2026-11-30 19:54:36.875364 EST / researcher / contributor roles
- Requested scope: Find pinned upstream packages and their supported desktop systems.
- Starting repository state: The splat skill pointed at tools in local scratch folders.
- Work performed / changed files: Compared the official Brush assets and npm metadata for SplatTransform and its WebGPU dependency.
- Decisions: Pin Brush 0.3.0 and SplatTransform 3.12.0. Document the requirements of their packaged binaries.
- Checks and evidence: Verified three official Brush archive layouts and hashes, the npm package version and CLI entry, and the native graphics dependency requirements.
- Resulting state / acceptance: The release files and dependency versions were identified for the launcher.
- Remaining work and handoff: Use these pins and verify a fresh install.
