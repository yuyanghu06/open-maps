# Test the installed tools and release files

- Local timestamp / acting role / milestone: 2026-11-30 19:54:36.875803 EST / tester / contributor roles
- Requested scope: Verify portable paths, archive handling, and the real macOS tool launch.
- Starting repository state: The launcher was implemented and the pinned macOS tools were installed.
- Work performed / changed files: Ran independent scratch checks and launched the checkout-local executables from outside the project.
- Decisions: Keep Linux and Windows archive checks distinct from a native launch.
- Checks and evidence: Confirmed OS selection, wrong-checksum handling, path forwarding, and rejection of unsafe archive entries. Verified official Linux and Windows checksums and extraction paths. Brush and SplatTransform launched on Mac.
- Resulting state / acceptance: Passed the tested scope.
- Remaining work and handoff: Review the final files and test evidence. Native Linux and Windows use remains to be checked.
