# Require photo-supported cleanup and neutral lighting

- Local timestamp / acting role / milestone: 2026-11-30T16:32:53.829360-05:00 / Orchestrator / Contributor roles
- Requested scope: Limit cleanup and extra training views to photographed walls and features. Match every output to one neutral lighting look.
- Starting repository state: The cleanup skill allowed preview repairs without requiring photo support for every repaired detail. Neutral lighting was described in the cleanup guide and the Fifth Avenue follow-up.
- Work performed / changed files: Updated the cleanup skill, edit example, cleanup guide, project instructions, and contributor runbook.
- Decisions: Mask or skip unsupported areas and use known virtual cameras for extra training views. Match lighting across both cleaned source images and rendered training views.
- Checks and evidence: The skill validator passed. Checked relative links and read the updated cleanup instructions together for consistency.
- Resulting state / acceptance: The research coverage record now bounds the image cleanup stage and any extra training views it produces.
- Remaining work and handoff: Apply these instructions in the next live contributor run.
