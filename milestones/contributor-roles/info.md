# Contributor roles

This milestone turns the local photo experiments into instructions other agents can run from a checkout. The current scope covers finding and preparing source imagery, building the exterior, and reviewing the export.

The [research role](../../.agents/roles/research.md) verifies street photo angles and reuse rights and looks for overhead roof photos. The researcher hands off the photos, footprint-aligned roof crop when available, and coverage gaps. The orchestrator starts image cleanup automatically when that handoff contains usable photos. Its research skill is explicitly assigned to the researcher and orchestrator. The [image cleanup role](../../.agents/roles/image-cleanup.md) uses the photo guides to generate neutral straight-on walls and an overhead roof view. It checks and fixes window counts and positions before handing off the images and masks. Each included surface and detail needs support in a real photo.

The cleaner hands accepted views to the orchestrator, who starts [building depth](../../.agents/roles/building-depth.md). The depth agent follows the [depth-map skill](../../.agents/skills/build-building-depth-maps/SKILL.md), fits depth on the accepted image grids, and uses the [local writer](../../tools/building-depth/write_depth_map.py) to save matching color, depth, validity, preview, and placement files. The judge reviews the eventual export.

The earlier depth writer tests passed on synthetic samples and existing 115 Fifth Avenue wall and roof data. The live handoff and the optional hosted API launcher still need verification.

When the depth role reports `next_agent: building-splat`, the coordinator passes its bundles and placement to the [building splat role](../../.agents/roles/building-splat.md). Its [splat skill](../../.agents/skills/build-splat/SKILL.md) covers supported geometry, blank color-matched walls for missing photos, SPZ export, and review. The skill passed validation and its export commands passed a small fixture check.

The [evaluation skill](../../.agents/skills/review-rendered-scene/SKILL.md) makes the judge camera sweep reusable across building shapes and sizes. A change request includes saved poses and returns the affected building to research before the coordinator repeats cleanup, depth, splat generation, and review. The skill and role links passed static validation.

The splat skill uses the [checkout-local installer and launcher](../../tools/splat/info.md) to share the same commands across machines. Apple Silicon macOS passed installation, version checks, and an SPZ export and render. Linux and Windows archives passed checksum and extraction checks. Native runs on those systems are still pending.

Use the [README start prompt](../../README.md#copy-this-prompt) for a grid cell. For a named building, use the [single-building workflow](../../AGENTS.md#start-a-splat-for-one-building) to go from an address to a reviewed local SPZ.

The five [role prompts](../../.agents/roles/info.md) are plain Markdown. A coordinator can give them to workers or run the build stages in order and open a separate session for the judge. All five prompts and their linked skills were checked in a relocated copy with no client configuration.
