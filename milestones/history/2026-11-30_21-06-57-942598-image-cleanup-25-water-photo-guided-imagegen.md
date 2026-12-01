# Generate a realistic finish for the measured wall layouts

- Local timestamp / acting role / milestone: 2026-11-30 21:06:57 EST, image-cleanup, 25 Water Street.
- Requested scope: Replace repeat-pattern rendering with photo-anchored glass and materials.
- Starting repository state: The prior SPZ failed realism at normal map and sidewalk poses despite correct overall coverage.
- Work performed / changed files: Prepared locked-layout guides and eight built-in ImageGen atlases. Mapped verified photo cores where they agree with the measured opening. Saved alignment measurements and source credits.
- Decisions: Keep layout and material generation separate. Use generated appearance in the gaps and retain licensed photo detail where the images agree.
- Checks and evidence: The Water layout retained all 52 upper slots. Tested face samplers against 204 segments. The first trial exposed near-white patches in crown fallback glass, which were corrected with a glass-only crop, dark transfer material and new crown face images.
- Resulting state / acceptance: The aligned texture sampler is ready for the realistic export.
- Remaining work and handoff: Check the frozen result from every saved pose.
