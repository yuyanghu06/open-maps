# Build and contribute an Open Maps cell

Use this guide with an agent that can browse and run commands on your computer. The full workflow also requires an image editing model that can use several reference photos. The public map will fill in the repository URL, cell ID, and boundary when you select a cell. Fill in those fields yourself when using the README prompt. Submission is opt-in.

**Current status.** The research, image cleanup, building depth, building splat, and judge roles are available in this checkout. The building depth role has a local writer for fitting results. Road and environment roles, the contributor CLI and MCP, public map, and submission workflow are still planned.

## Copy this prompt

Use the [copy-paste start prompt in the README](README.md#copy-this-prompt).

## 1. Check the checkout and local tools

During setup, the orchestrator runs `mkdir -p proofs` from the checkout root. Save the selected cell’s inputs, working files, and exports under this Git-ignored directory.

Match the selected cell and boundary against the repository's map index. Read its published coverage to see what already exists. If the ID and boundary disagree, ask for the correct selection before building.

Run `python3 tools/splat/toolchain.py install` and `python3 tools/splat/toolchain.py check` before handing work to the modeling agents. The [checkout-local toolchain](tools/splat/info.md) installs pinned versions of Brush and SplatTransform under `tools/splat/.runtime/`. COLMAP can improve camera alignment where enough photos overlap. Record approximate geometry and missing sides. If a required tool, role definition, or skill is missing, report its name and the stage it blocks.

### Image editor and credentials

- Use a connected image editor that accepts multiple reference images, or choose an API provider and model that support editing with image inputs. [Image cleanup skill](.agents/skills/clean-reference-images/SKILL.md)
- For a bring-your-own-key setup, the planned image-editor launcher reads the selected provider's key from its local environment. Common variable names are `OPENAI_API_KEY` and `GEMINI_API_KEY`. If the matching variable is missing in an interactive run, prompt on the contributor's computer with hidden input. Keep the key in the image editor process for the run. Keep it out of chat prompts, files, logs, manifests, and submissions. [OpenAI Docs](https://developers.openai.com/api/reference/resources/images/methods/edit) · [Gemini API keys](https://ai.google.dev/gemini-api/docs/api-key)
- An API editor sends the selected images to that provider. Confirm the contributor has chosen that path before sending images. Brush fitting and packaging run locally. The checkout still needs an image-editor launcher and provider API connections. [Image cleanup guide](docs/image-cleanup.md)

Keep the inputs, intermediate files, and outputs in a local workspace for the selected cell. Give each writer its own output files. The coordinator keeps track of the current scene, evidence, and next step.

## 2. Load the roles and their skills

Read the [Markdown role prompts](.agents/roles/info.md) directly. Give each worker the role text, its assigned skills, task, input files, and a dedicated output folder. Keep at most three subagents active at once. If the agent cannot start workers, it can read the roles and run the build stages in order. Use a separate worker or session for the judge and record review as pending if neither is available.

| Subagent | Skills and tools it can use | What it hands back |
| --- | --- | --- |
| [`research`](.agents/roles/research.md) | The researcher and the coordinator explicitly load [`find-reusable-imagery`](.agents/role-skills/find-reusable-imagery/SKILL.md), which covers the map and photo research | Building footprints, roads, surroundings, street and overhead roof photos where available, source rights, and coverage gaps |
| [`image-cleanup`](.agents/roles/image-cleanup.md) | [`clean-reference-images`](.agents/skills/clean-reference-images/SKILL.md), local perspective and mask tools, and the configured image editor | Photo guides, regenerated straight-on wall and overhead roof views, masks, and window alignment checks |
| [`building-depth`](.agents/roles/building-depth.md) | [`build-building-depth-maps`](.agents/skills/build-building-depth-maps/SKILL.md) and the [local depth writer](tools/building-depth/write_depth_map.py) | One aligned color, depth, and validity bundle per supported face, with placement and sources |
| [`building-splat`](.agents/roles/building-splat.md) | [`build-splat`](.agents/skills/build-splat/SKILL.md) and the local splat tools | One placed splat per fully contained building with a continuous exterior finish and documented evidence |
| `road-splat` | `build-splat`, `align-scene`, and the local splat CLI or MCP | One road pass for the whole cell, placed against the same map coordinates as the buildings |
| `environment` | `build-splat`, `align-scene`, and the local splat CLI or MCP | Placed trees and other surrounding features supported by the source material |
| [`judge`](.agents/roles/judge.md) | [`review-rendered-scene`](.agents/skills/review-rendered-scene/SKILL.md) and the local viewer or renderer | A full-angle review of the export with saved poses, coverage findings, and a research handoff when changes are needed |

Each assignment says what to read, what to produce, and which files the worker may write. Give the cleaner and downstream roles the research evidence packet. The researcher and coordinator read the imagery research skill explicitly. The judge reads the evidence and writes review findings separately. Modeling agents can revise their own outputs. The coordinator handles packaging and any authorized submission.

## 3. Research, build, and judge the cell

1. Start `research` first. Make an inventory before modeling. Search Google Images and other sources by street address and building name. Collect different angles showing the same building. Look for corner photos that show two sides and reusable city aerial photos of the roof. Save an overhead crop aligned to the footprint when possible and record which surfaces the photos cover. Verify at the original source that the rights allow reconstruction and publication, then record the original links, license, and attribution. Exclude Google Maps and Street View imagery as reconstruction inputs.
2. Continue with `image-cleanup` when research reports `next_agent: image-cleanup`. Pass along the photo paths, coverage report, supported surfaces, any roof crop, and a local output folder. The cleaner makes straightened wall and roof guides from the source photos. It regenerates each supported wall square-on and the supported roof straight down with one neutral lighting look. It fixes and rechecks window count or alignment errors. Give the judge the guides, masks, source links, and check results. [Image cleanup guide](docs/image-cleanup.md)
3. Continue with `building-depth` when the cleaner reports `next_agent: building-depth`. Pass the accepted generated images, guides, masks, research evidence, any placement and roof survey data, and an assigned output folder. The depth agent fits measured or estimated geometry to the color grid and writes the depth pairs.
4. Continue with `building-splat` when the depth agent reports `next_agent: building-splat`. Pass the aligned depth pairs, placement, and research evidence. Use the [splat skill](.agents/skills/build-splat/SKILL.md) to build and export the complete visible exterior. Use plans, other views, and same-building repetition to finish gaps in photo coverage. When the planned road and environment roles are available, hand them the prepared inputs, build roads in one pass for the whole cell, and place every output in the same map coordinates, with matching scale, orientation, and ground level.
5. Assemble and export the scene and start `judge`. Give it the packaged model, references, inventory, depth maps, and coverage masks. Require a full orbit adapted to the building, including close views of joins and reported defects. If the client cannot start an independent judge or finish the sweep, report that review is pending.
6. When the judge requests changes and reports `next_agent: research`, send its failing poses, affected surfaces, and evidence questions back to `research`. Repeat research, image cleanup, building depth, building splat, and evaluation for the affected building. Reuse verified inputs that are still usable. Compare the exact failing poses and repeat the full sweep on the revised export.
7. Record missing or unusable views as coverage gaps and explain what photos would fill them. A cell may have partial coverage because some buildings are unfinished. A building with exposed placeholders or cut-off appearance stays a draft. Buildings skipped at the boundary are outside the cell's scope.

## 4. Package and, if requested, submit

Package the reviewed SPZ files and manifest locally. Include cell and scene IDs, filenames, map location and alignment, source URLs, licenses, and required attribution. Before you call the package ready to submit, confirm that the manifest matches the files and that the judge has passed the packaged coverage.

Once the contributor opts in to submit, use their account to push a contribution branch to a fork if needed. Open a pull request against the public Open Maps repository containing only the catalog JSON. Wait for approval to unlock the one-time upload for that pull request. Upload the ZIP to private Supabase staging using that link. The maintainer reviews quality and overlap. The protected bot verifies the uploaded files and merges the catalog JSON. New coverage publishes after those checks. A replacement requires a side-by-side review before it can take the old scene's place.

After publishing, check that the public map shows the right coverage status and that a query for the published location and camera angle returns the expected view. Report what actually happened, including whether the work is local, awaiting approval, staged, or live.
