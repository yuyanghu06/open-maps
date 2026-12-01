# Open Maps

## Project scope

Open Maps is an open-source 3D map of real places. An agent gives the API or MCP a location and camera angle and gets back a view of the place. Start around Washington Square and expand through contributions. The first use case is finding a building entrance. Exporting scenes for robotics simulators is a later use case.

## How a contributor starts

- The public site shows a map with selectable grid cells and visible coverage. Show which cells are unmodeled, partially modeled, and complete.
- A contributor clicks a cell and copies one prompt into an agent that can browse and run local commands. The prompt includes the public repository URL and the cell ID and boundary. The agent clones the repository, reads its instructions, and uses its Markdown roles and skills to work through that cell.
- The repository contains the map index, local command-line tool, reusable skills, and subagent definitions. The default contribution starts with online reference research. A local capture is a way to fill a gap when online photos are insufficient.

## Start a splat for one building

Use this workflow when given a building name or street address. Pass any reference photos supplied by the user to research. If given only a name, have research confirm the full street address and city before modeling. A single-building draft can start without a cell ID. If the request includes a cell, check that the whole footprint fits before modeling.

Use the [Markdown role prompts](.agents/roles/info.md) directly. Pass the assigned role and skills to a worker session, or read them and follow the build stages yourself. Give the judge an independent session or report the review as pending.

```text
Build and review a local Open Maps splat for {building_name} at {street_address}, {city}.
Follow the single-building workflow in AGENTS.md.
```

1. During setup, the orchestrator creates `proofs/` from the checkout root before handing work to subagents. Keep the building’s reference images, working files, and exports there. Git ignores this directory. Brush and SplatTransform install into `tools/splat/.runtime/<platform>/`, which Git ignores. Check [local tool requirements](tools/splat/info.md), [depth writer requirements](tools/building-depth/info.md), and [image editor setup](CONTRIBUTE_CELL.md#image-editor-and-credentials).

   ```sh
   mkdir -p proofs
   python3 tools/splat/toolchain.py install
   python3 tools/splat/toolchain.py check
   ```

2. Start the [research agent](.agents/roles/research.md) with the address and the [imagery research skill](.agents/role-skills/find-reusable-imagery/SKILL.md). Ask it to confirm the building and footprint, find reusable photos of each wall and the roof, find available height data, and record sources, licenses, and missing views. Gather other views, plans, and same-building repeating detail where photos have gaps. If the evidence cannot support a recognizable finished exterior, say which photos or measurements are needed.
3. Pass the accepted references, footprint, and coverage to [image cleanup](.agents/roles/image-cleanup.md) for straight-on wall images, a straight-down roof image where supported, and masks. Pass those files and the height evidence to [building depth](.agents/roles/building-depth.md) for matching color and depth bundles with placement.
4. Start [building splat](.agents/roles/building-splat.md) with the color and depth bundles. Follow the [splat skill](.agents/skills/build-splat/SKILL.md) to build the supported shape and export a local SPZ. Save a manifest with placement, source credits, and coverage beside the SPZ.
5. Give the export to the independent [judge](.agents/roles/judge.md). Review all sides, corners, and roof from street and elevated views. Require continuous appearance and a recognizable building at normal map framing. If the judge requests changes, send its failing camera poses and findings back to research and repeat the affected building's workflow. Hand back the reviewed SPZ, manifest, screenshots, and remaining gaps. Keep the result local unless the user asks to submit it.

## How agents build a cell

1. **Research agent.** Inventory the buildings one by one using a reusable map source. Also identify the roads and the surrounding features that need coverage. Search Google Images and other sources using each building's street address and name. Prioritize distinct angles that show the same building, especially photos that show two sides at a corner. Look for reusable overhead roof photos and save a crop aligned to the footprint when available. Record which surfaces are visible. Follow each result to the original source and record the URL, license, and required attribution. Use photos whose terms allow reconstruction and publication of the result. Google Images is a discovery tool. Exclude Google Maps and Street View imagery as reconstruction or tracing input. [Google Images usage rights](https://support.google.com/websearch/answer/29508?hl=en) · [Google Street View policies](https://developers.google.com/maps/documentation/streetview/policies)
2. **Image cleanup agent.** The orchestrator starts this agent as soon as research hands off usable building photos for cleanup. Build guides from the original photos and regenerate full straight-on color views for supported walls and a straight-down roof view when supported. Match every view to one neutral lighting look. Check and fix the generated window layout against the photos before handoff. Record coverage gaps and render any extra Brush angles only from photographed surfaces and features. [Image cleanup guide](docs/image-cleanup.md)
3. **Building depth agent.** The orchestrator starts the [project depth agent](.agents/roles/building-depth.md) when image cleanup hands off accepted color views for depth. Fit depth to the same pixel grid. Write color, depth, validity, and placement together, and record which dimensions came from measurements or estimates.
4. **Building splat agent.** Start the [building splat role](.agents/roles/building-splat.md) when the depth agent reports `next_agent: building-splat`. It follows the [splat skill](.agents/skills/build-splat/SKILL.md) for each building whose entire footprint fits inside the cell. Skip buildings cut by a cell edge and record them as outside the cell's scope. Close and finish every visible exterior surface using photos, plans, or same-building evidence. Match the footprint, heights, setbacks, window rows, and roof edges. Record reconstructed appearance and unresolved gaps. A visibly incomplete building stays a draft.
5. **Road splat agent.** Model the roads and streets in the entire selected cell in one pass. Align them to the same map coordinates as the buildings.
6. **Environment agent.** Model trees and other surroundings supported by the references. Align them to the buildings and roads so they form one scene.
7. **Judging agent.** Use the [project judge](.agents/roles/judge.md) and its [evaluation skill](.agents/skills/review-rendered-scene/SKILL.md) to independently inspect the packaged export. Adapt the full camera sweep to the building and record defects and coverage separately. When the judge reports `next_agent: research`, restart research, image cleanup, depth, splat generation, and evaluation for the affected building. Compare the revised export at the same failing poses and repeat the full sweep.

An agent can coordinate these roles in batches. Use online photos from different angles as the main visual inputs and Brush to fit splats locally. Use COLMAP to improve camera alignment when enough photos overlap. If a model uses flat walls or other approximate geometry, record that approximation and the surfaces the photos do not cover. The resulting package contains compressed SPZ files and a manifest with the cell and scene IDs, filenames, location, alignment, sources, and licenses. A contributor chooses whether to use a hosted image editor and whether to submit the finished package.

## Contributions and publishing

- Contributors open a JSON-only pull request. Approval unlocks a one-time upload for that pull request. The ZIP goes to private Supabase staging.
- A maintainer agent reviews scan quality and overlap with existing coverage. A separate protected bot verifies the uploaded files and merges only the catalog JSON.
- Passing new coverage publishes automatically. The public map and query service pick up the published positions and coverage without a code change. Mark a cell partial when it has gaps in the coverage it is meant to include. Buildings skipped at the boundary are outside that scope. Existing scans stay live unless a side-by-side review shows the replacement is better.
- Agents can query published scenes without upload access.

## Contributor runbook

Use the [README start prompt](README.md#copy-this-prompt) and the [contributor runbook](CONTRIBUTE_CELL.md) for each subagent's skills, local build and review, and submission. The public map fills in the repository URL, cell ID, and cell boundary in that prompt.

The orchestrator and research subagent load the assigned imagery research skill. Give other roles the photos and coverage report, with a fresh assignment context when supported. The image cleanup subagent loads its own cleanup skill from the checkout. [Project roles](.agents/roles/info.md)

## First milestone

Validate one entrance around Washington Square end to end, including its placement and view from the sidewalk. Then have someone outside the team select a cell from the public map and use the copied prompt to add a second scene. An agent must be able to look around the published scene without a code change. The public map must show any remaining gaps.

## Working instructions

This file records the project brief. Wait for an explicit request before starting implementation. Use the repo's Markdown roles and instructions for contributor runs.

Make shared paths, links, commands, and configuration work from a fresh checkout on as many machines as possible. Use paths relative to the checkout in project docs and manifests, and stable public URLs for external references. Resolve paths from the script or repository location when a command can run from another folder. Put platform-specific choices in the installer or launcher. Keep dependencies pinned and install them to a documented location inside each checkout. Store personal paths, temporary directories, and machine-specific overrides in local configuration.
