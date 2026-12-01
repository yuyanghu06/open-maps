# Add a direct texture export

- Local timestamp / acting role / milestone: 2026-11-30T15:46:08-05:00 / coder / Bobst Library proof of concept
- Requested scope: Test whether sampling the existing wall texture can preserve more close-up detail.
- Starting repository state: The first Brush checkpoint still showed blur and doubled lines.
- Work performed / changed files: Built a direct PLY writer using fixed wall positions, close color samples, thin Gaussian shapes, and transparent gaps.
- Decisions: Keep the experiment as a flat-wall preview.
- Checks and evidence: A small fixture checked the PLY format and transparency. The integrated file reproduced identical full-model PLY bytes.
- Resulting state / acceptance: The script exported 1,314,088 Gaussians on the three existing walls.
- Remaining work and handoff: Compare it to the completed Brush fit and baseline.
