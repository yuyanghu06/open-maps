# Open Maps milestones

The `proofs/` directory holds local building studies and is ignored by Git. Links to that directory in this journal refer to files in the original workspace. The orchestrator creates this directory during setup for either a building or a cell. [First source commit](history/2026-11-30_21-38-50-529868-orchestrator-open-maps-source-push.md)

## 25 Water Street local model

The [rebuilt local model](../proofs/25-water-street/realism/info.md) passed the independent realism, completeness, and building identity checks at map and sidewalk distances across 106 matched views. It uses real photographs, generated material, and recessed openings on the measured shape. The final viewer keeps the storefronts visible at the starting zoom and supports orbit and zoom at both tested window sizes. Some exact entrance, screened rear, and roof finishes remain estimates. [Independent review](../proofs/25-water-street/realism/review/judge-report.md) · [Final acceptance](history/2026-11-30_21-24-53-795795-judge-25-water-final-realism-acceptance.md) [Realism photo handoff](history/2026-11-30_21-04-15-366836-researcher-25-water-reusable-realism-sources.md) [Realism loop restart](history/2026-11-30_21-00-03-072426-orchestrator-restart-25-water-realism-loop.md) [Wall material pass](history/2026-11-30_21-06-57-942598-image-cleanup-25-water-photo-guided-imagegen.md) · [Window depth and fit](history/2026-11-30_21-06-57-942949-building-depth-25-water-model-real-window-returns.md) · [Roof and entrance materials](history/2026-11-30_21-06-57-943053-building-splat-25-water-realistic-entrance-roof-finish.md) [Browser storefront repair](history/2026-11-30_21-23-05-573243-orchestrator-25-water-viewer-storefront-repair.md)

The independent [realism recheck](../proofs/25-water-street/revision/review/judge-realism-recheck.md) failed the previous 25 Water Street export. The building is recognizable and fully surfaced. Repeating glazing and flat window detail make it look computer-generated at normal map and sidewalk distances. [Realism recheck record](history/2026-11-30_20-52-30-251664-judge-25-water-realism-recheck.md) The image cleanup workflow also requires a realistic generation pass when a sketch or mockup was used for layout. [Realism checks and image guidance](history/2026-11-30_20-51-06-868900-orchestrator-add-realism-check-and-image-pass.md)

The [revised 25 Water Street model](../proofs/25-water-street/revision/info.md) passed the earlier rule for completeness and building identity. The first rebuild failed where three crown returns still looked plain. The repaired model carries the glazing around them and keeps the rear masonry, wells, roof, and entrance in place. A fresh independent evaluator accepted the exact export after 106 matched views. Chrome opened the local viewer and responded to orbit and zoom at two window sizes. [Map-scale acceptance and handoff](history/2026-11-30_20-47-19-186339-orchestrator-25-water-map-scale-acceptance.md)

[Continuous walls](history/2026-11-30_20-46-33-500421-image-cleanup-25-water-continuous-wall-materials.md) [Roof and entrance](history/2026-11-30_20-46-33-500981-building-splat-25-water-roof-and-entrance-finish.md) [First revision rejected](history/2026-11-30_20-46-33-501093-judge-25-water-crown-wrap-rejection.md) [Crown repaired](history/2026-11-30_20-46-33-501190-orchestrator-25-water-crown-wrap-repair.md) [Whole-exterior evidence](history/2026-11-30_20-39-38-049447-researcher-25-water-complete-exterior-evidence.md) [Appearance rule and restart](history/2026-11-30_20-35-23-714604-orchestrator-map-building-appearance-rule.md)

[Reference research](history/2026-11-30_20-18-18-472198-researcher-25-water-geometry-sources.md) · [Placed envelope and cameras](history/2026-11-30_20-18-18-472391-orchestrator-25-water-envelope-and-cameras.md) [Approved entrance location and coverage](history/2026-11-30_20-21-37-977406-researcher-25-water-entry-and-photo-handoff.md) [First aligned depth pairs](history/2026-11-30_20-22-53-484790-building-depth-25-water-first-pairs.md) [Accepted color](history/2026-11-30_20-29-04-804174-image-cleanup-25-water-verified-color.md) · [Final depth](history/2026-11-30_20-29-04-804442-building-depth-25-water-final-depth.md) · [Local export](history/2026-11-30_20-29-04-804535-building-splat-25-water-local-spz.md) · [Independent review](history/2026-11-30_20-29-04-804617-judge-25-water-all-angle-acceptance.md)

The [Bobst Library proof of concept](bobst-library/info.md) produced a local Brush model and rendered screenshots. The [model, screenshots, and credits](../proofs/bobst-library/info.md) are ready to inspect. The broader Washington Square entrance and outside-contributor milestone is still open.

Search by building address and name first. Use licensed photos from distinct angles as the source of appearance. COLMAP can improve camera alignment with enough overlap. The first Bobst attempt connected two of 17 independent photographs, and a second pass connected three. The delivered model uses manually aligned photo textures and approximate wall sizes from the city footprint instead. The original proof ran Brush and SplatTransform locally with downloaded references and dependencies in scratch storage. The project folder holds the SPZ, manifest, screenshots, and source credits.

Two independent reviewers accepted the local exterior study. SplatTransform reopened the SPZ and found 64,084 Gaussians. The north entrance lacks sufficient coverage. The east face and roof are missing. The model has no verified map alignment and is a local artifact. For the broader milestone, find or capture overlapping photos centered on the Washington Square entrance and verify the rendered doorway against real views.

The follow-up compared [targeted masking](../proofs/bobst-library/cleaned/info.md) with [multi-photo wall textures](../proofs/bobst-library/combined/info.md). Both were fitted locally in Brush and produced checked SPZ previews. The targeted pass removed the main street fixtures and preserved pixels outside the masks. The combined pass yielded a cleaner view from multiple cameras but inferred parts of the architecture. The contributor start guide now requires an image editor for the full workflow and describes the planned local key entry. Provider API connections remain to be implemented.

The [detail experiment](../proofs/bobst-library/detail/info.md) compared the previous model with a higher-resolution Brush fit and an export that places colored splats directly on the walls. Both use the same textures and camera positions in the comparisons. Brush made a modest improvement. The direct version preserved more visible stone joints, especially on the west wall, with more points to draw. Reviewers accepted both as previews. Actual surface depth and performance on weaker devices are unverified.

A repeat of the direct export produced the same SPZ file and two new wide renders from that file. The [detail guide](../proofs/bobst-library/detail/info.md) links the actual west wall input beside the output comparisons.

The [Bobst process walkthrough](../proofs/bobst-library/process/info.md) shows the traffic-light cleanup and the exact files supplied to the detailed Brush run.

The [115 Fifth Avenue trial](fifth-avenue-115/info.md) applied the same photo-to-splat workflow to the former Arnold Constable store. It produced local Brush and direct SPZ exports of three street faces. An independent reviewer accepted the direct preview. The photos span different dates. The current Fifth Avenue entrance and public map placement remain unverified. A [neutral-lighting follow-up](../proofs/115-fifth-avenue/neutral/info.md) matched the stone and slate colors and fitted 54 virtual frames, including two new camera groups aimed along East 19th Street. A full image-edited candidate was excluded after it redrew architectural details. Both neutral SPZ files reopened and rendered locally.

The [contributor roles](contributor-roles/info.md) now include the imagery researcher and the image cleaner. The researcher verifies photo sources and coverage. The cleaner chooses donor photos or approved image edits and records the repaired areas. The cleaner now requires real-photo support for every included surface and feature and uses one neutral lighting look across source edits and extra views. Cleanup also removes flags, hanging banners, temporary signs, and reflections on glass. The researcher now looks for reusable roof photos. The image agent uses the photo guides to regenerate neutral straight-on wall views and an overhead roof view, then checks and fixes the window layout. Usable building photo handoffs now instruct the orchestrator to start image cleanup automatically. After cleanup hands off accepted color views, the orchestrator now starts the building depth role. It uses the reusable writer to save aligned color, 16-bit depth, validity, preview, and placement metadata. The writer round-tripped the Fifth Avenue wall and roof grids and rejected invalid inputs. The private skill assignment controls discovery and handoff inside the workflow. Live contributor orchestration and the hosted API launcher remain pending.

A separate [115 Fifth Avenue generated-texture experiment](../proofs/115-fifth-avenue/neutral/texture-preview/info.md) uses the previously excluded East 19th elevation as an explicitly synthetic source and tests neutral glazing on Fifth. A second export adds estimated window recesses and projecting trim on both sides. The original color-matched local proof is still available. The generated models remain unverified for navigation or publication.

The [115 Fifth roof follow-up](../proofs/115-fifth-avenue/neutral/texture-preview/roof-preview/info.md) adds true fronts, sides, and caps to 13 visible dormers. It also tests a repeatable straight-ahead and two-sided camera setup relative to one roof face. The dark side colors and depths are approximations, with no deck or rear coverage.

The [connected roof relief](../proofs/115-fifth-avenue/neutral/texture-preview/roof-relief/info.md) replaces the separate dormer side panels with smooth raised slate and recessed glass. Its depth maps use signed distances assigned to marked areas. The existing roof textures and cameras are shared with the earlier trials.

The [primary agent's roof evaluation](../proofs/115-fifth-avenue/neutral/texture-preview/roof-relief/evaluation/info.md) failed the connected preview as a roof reconstruction. Overhead and rear views reveal three open street planes, and the roof-level cameras show unsupported corners and weak pavilion depth. The SPZ itself passes numeric checks.

The [115 Fifth elevated-reference rebuild](../proofs/115-fifth-avenue/neutral/texture-preview/roof-rebuilt/info.md) used the city’s 2024 aerial photo and 2017 laser survey to add the deck, raised sections, rear annex, and tank. It closes the street-corner gaps and provides above and street level screenshots. Some rear and equipment surfaces are approximate. The earlier street-wall proof and its review remain available.

The [115 Fifth Avenue restart](../proofs/115-fifth-avenue/orthographic-restart/info.md) is at the input-image stage. Built-in ImageGen produced four straight-on walls and an overhead roof. Four wall depth maps use estimated offsets. The roof uses city laser survey heights over about 94% of the footprint. Independent review accepted the five pairs as drafts. East 19th has visible roof seams and the full south wall remains a gap. No splat ran for this restart.

The [local 115 Fifth Avenue splat](../proofs/115-fifth-avenue/orthographic-restart/splat/info.md) uses the five revised color and depth pairs. It removes floating roof returns, protects the street-facing roof details, and adds window and stair relief. The evaluator checked the true depth from several angles and accepted it as a local proof. The model reopened with 2,390,108 Gaussians. The full rear and tank remain gaps.

The [mansard and roof depth rebuild](../proofs/115-fifth-avenue/orthographic-restart/splat/roof-detail/info.md) gives East 19th an aligned front-depth map and a sloped, projecting mansard. Eleven roof features were fitted from the laser survey. The evaluator accepted the 2,577,196-point local variant after the skylight and deck revisions. Fine trim and equipment remain approximate.

The [all-angle repair](../proofs/115-fifth-avenue/orthographic-restart/splat/roof-detail/all-angle-review/info.md) fixes the annex wall showing through the tank gap. The independent judge checked 104 poses, accepted visibility behavior on supported surfaces, and recorded partial coverage. The [judge definition](../.agents/roles/judge.md) now requires full orbits and matching before-and-after cameras.

The [building splat role](../.agents/roles/building-splat.md) calls for a closed exterior that follows the known footprint, heights, setbacks, and roof edges. Walls without photo coverage use a plain color matched to the building. The judge checks geometry, joins, and coverage.

The [splat skill](../.agents/skills/build-splat/SKILL.md) now covers placement from accepted depth pairs, solid color-matched walls for missing photos, local SPZ export, and independent review. The contributor guide starts modeling after the building depth handoff. Skill validation and a small export and reopen check passed.

The [evaluation skill](../.agents/skills/review-rendered-scene/SKILL.md) adapts the all-angle review to each building and routes change requests back to research. The coordinator repeats the building cycle and evaluates the revised export from the matched problem views and a full sweep. The skill and configured handoff references passed static validation.

The [splat toolchain](../tools/splat/info.md) installs pinned versions of Brush and SplatTransform under `tools/splat/.runtime/` inside each checkout. The splat skill and contributor runbook use that launcher. On Apple Silicon macOS, Brush fitted sample Bobst frames and SplatTransform exported, reopened, and rendered a sample SPZ from outside the checkout. The Linux and Windows archives matched their checksums and unpacked. Native runs on those platforms are still pending. The project instructions require shared paths, references, commands, and configuration to work from fresh checkouts.

The [README](../README.md) is the contributor start page. It contains the pasteable cell prompt and local tool setup. [AGENTS.md](../AGENTS.md#start-a-splat-for-one-building) gives the steps for building and reviewing a local splat from a building name or address.

The [contributor roles](../.agents/roles/info.md) are plain Markdown. The README and runbook tell the coordinator how to pass each prompt and skill to a worker or run the build stages in order. Independent review still uses a separate worker or session. The five role-to-skill paths and handoffs passed checks in a relocated copy without client configuration.

## Pass history

- [Plan the local run](history/2026-11-30_14-55-07-043245-planner-local-tools.md)
- [Research Bobst Library photos](history/2026-11-30_14-55-07-044028-researcher-bobst-photos.md)
- [Prepare the local Brush inputs](history/2026-11-30_14-55-07-044479-coder-photo-dataset.md)
- [Fit and render the photo study](history/2026-11-30_14-55-07-044945-orchestrator-brush-fit.md)
- [Check the local screenshots and SPZ](history/2026-11-30_14-55-07-045305-tester-render-review.md)
- [Review the corrected proof of concept](history/2026-11-30_14-55-07-045642-evaluator-poc-acceptance.md)

## Image cleanup pass history

- [Research photos for cleanup](history/2026-11-30_15-10-12-336024-researcher-cleanup-angles.md)
- [Add the manual cleanup tool](history/2026-11-30_15-10-12-336400-coder-manual-texture-tool.md)
- [Run both Brush cleanup experiments](history/2026-11-30_15-10-12-336512-orchestrator-two-cleanup-fits.md)
- [Check the rerun renders and exports](history/2026-11-30_15-10-12-336598-tester-cleanup-render-checks.md)
- [Accept the cleanup previews](history/2026-11-30_15-10-12-336675-evaluator-cleanup-preview-acceptance.md)
- [Record the image editor requirement](history/2026-11-30_15-10-12-336816-orchestrator-image-editor-start-doc.md)

## Close-up detail pass history

- [Plan the close-up detail test](history/2026-11-30_15-46-08-533115-planner-facade-detail.md)
- [Add overlapping close-up training views](history/2026-11-30_15-46-08-533733-coder-close-views.md)
- [Add a direct texture export](history/2026-11-30_15-46-08-534228-coder-direct-texture-export.md)
- [Fit and render both detail variants](history/2026-11-30_15-46-08-534458-orchestrator-fit-and-compare.md)
- [Check the matched camera renders](history/2026-11-30_15-46-08-534575-tester-detail-render-review.md)
- [Accept both detail previews](history/2026-11-30_15-46-08-534663-evaluator-detail-acceptance.md)
- [Repeat the Bobst direct texture export](history/2026-11-30_15-47-54-917443-orchestrator-repeat-detail-export.md)

## Bobst walkthrough and 115 Fifth Avenue pass history

- [Show what went into Bobst Brush](history/2026-11-30_16-05-48-835284-tester-bobst-actual-frames.md)
- [Find licensed 115 Fifth Avenue photos](history/2026-11-30_16-05-48-835910-researcher-115-fifth-sources.md)
- [Add the three-face proof builder](history/2026-11-30_16-05-48-836292-coder-115-fifth-facade-builder.md)
- [Fit and render 115 Fifth Avenue](history/2026-11-30_16-05-48-836664-orchestrator-115-fifth-local-fits.md)
- [Review the 115 Fifth Avenue preview](history/2026-11-30_16-05-48-836955-evaluator-115-fifth-visual-review.md)

## Contributor role history

- [Write the Open Maps research role](history/2026-11-30_16-07-09-371358-orchestrator-project-research-role.md)
- [Write the Open Maps image cleanup role](history/2026-11-30_16-07-09-371797-orchestrator-project-image-cleanup-role.md)
- [Require photo-supported cleanup and neutral lighting](history/2026-11-30_16-32-53-829360-orchestrator-photo-support-neutral-lighting.md)
- [Remove flags and window reflections during cleanup](history/2026-11-30_16-35-47-199545-orchestrator-clean-flags-window-reflections.md)
- [Regenerate and verify building color views](history/2026-11-30_19-03-15-689668-orchestrator-regenerate-building-views.md)
- [Hand building research to image cleanup automatically](history/2026-11-30_19-08-17-329896-orchestrator-auto-handoff-to-image-cleanup.md)
- [Plan a reusable per-face depth writer](history/2026-11-30_19-22-23-002465-planner-plan-building-depth-writer.md)
- [Implement the building depth writer](history/2026-11-30_19-22-23-003322-coder-implement-building-depth-writer.md)
- [Check the writer on wall and roof data](history/2026-11-30_19-22-23-003464-tester-test-building-depth-bundles.md)
- [Review the writer and cleaner handoff](history/2026-11-30_19-22-23-003575-evaluator-accept-building-depth-workflow.md)
- [Add building depth to the contributor workflow](history/2026-11-30_19-22-23-003664-orchestrator-integrate-building-depth-role.md)

## Neutral lighting pass history

- [Match stone and roof colors across source textures](history/2026-11-30_16-09-34-131233-coder-115-fifth-color-matching.md)
- [Fit the neutral preview from additional cameras](history/2026-11-30_16-09-34-132245-orchestrator-115-fifth-neutral-fit.md)
- [Review the corrected lighting and generated angle](history/2026-11-30_16-09-34-132579-evaluator-115-fifth-neutral-review.md)

## Generated texture and depth pass history

- [Export real depth offsets as Gaussians](history/2026-11-30_16-42-18-222493-coder-115-fifth-depth-export.md)
- [Try generated textures and recessed windows](history/2026-11-30_16-42-18-223069-orchestrator-115-fifth-textures-and-relief.md)
- [Review the window-depth comparison](history/2026-11-30_16-42-18-223183-evaluator-115-fifth-relief-review.md)

## Roof geometry and standard camera angles pass history

- [Build the dormer fronts, sides, and caps](history/2026-11-30_16-53-25-230544-coder-115-fifth-dormer-geometry.md)
- [Render the roof and test standard angles](history/2026-11-30_16-53-25-230947-orchestrator-115-fifth-roof-and-angles.md)
- [Review the separate roof surfaces](history/2026-11-30_16-53-25-231232-evaluator-115-fifth-roof-visual-check.md)

## Connected roof relief pass history

- [Check the actual mansard roof](history/2026-11-30_16-57-49-103157-researcher-115-fifth-connected-roof-references.md)
- [Generate continuous roof depth maps](history/2026-11-30_16-57-49-103671-coder-115-fifth-roof-depth-maps.md)
- [Render connected slate and explain the depth map](history/2026-11-30_16-57-49-103802-orchestrator-115-fifth-connected-roof-export.md)
- [Review the connected roof](history/2026-11-30_16-58-08-305337-evaluator-115-fifth-connected-roof.md)

## Roof evaluation pass

- [Evaluate the 115 Fifth Avenue roof](history/2026-11-30_17-04-56-409635-orchestrator-115-fifth-roof-evaluation.md)

## Elevated-reference roof rebuild pass history

- [Find elevated roof photos and height measurements](history/2026-11-30_17-25-24-456068-researcher-115-fifth-elevated-roof-evidence.md)
- [Build the enclosed roof export](history/2026-11-30_17-25-24-456498-coder-115-fifth-roof-rebuild-tool.md)
- [Rebuild and render the 115 Fifth Avenue roof](history/2026-11-30_17-25-24-456614-orchestrator-115-fifth-elevated-roof-rebuild.md)
- [Review the rebuilt street corners and deck](history/2026-11-30_17-25-24-456711-evaluator-115-fifth-rebuilt-roof-review.md)

## Straight-on 115 Fifth Avenue restart history

- [Check straight-on 115 Fifth Avenue evidence](history/2026-11-30_18-04-50-245598-researcher-115-fifth-ortho-evidence.md)
- [Build depth files for the new views](history/2026-11-30_18-04-50-246427-coder-115-fifth-ortho-depth.md)
- [Generate 115 Fifth Avenue image and depth pairs](history/2026-11-30_18-04-50-246541-orchestrator-115-fifth-orthographic-restart.md)
- [Review the new 115 Fifth Avenue inputs](history/2026-11-30_18-04-50-246634-evaluator-115-fifth-orthographic-review.md)

## Straight-on splat build history

- [Plan the build from color and depth](history/2026-11-30_18-20-34-340101-planner-115-fifth-straight-splat.md)
- [Clean the color and depth pairs and build relief](history/2026-11-30_18-20-34-340901-coder-115-fifth-clean-splat-inputs.md)
- [Export the corrected 115 Fifth Avenue splat](history/2026-11-30_18-20-34-341004-orchestrator-115-fifth-straight-splat.md)
- [Judge the roof, walls, and geometric faults](history/2026-11-30_18-20-34-341090-evaluator-115-fifth-straight-splat-review.md)

## 115 Fifth Avenue mansard refinement history

- [Locate the smaller roof structures](history/2026-11-30_18-37-25-748110-researcher-fifth-roof-detail-evidence.md)
- [Rebuild the mansard and roof depth maps](history/2026-11-30_18-37-25-751176-coder-fifth-roof-detailed-depth.md)
- [Export and show the rebuilt roof depth](history/2026-11-30_18-37-25-751315-orchestrator-fifth-roof-depth-display.md)
- [Review the new mansard depth and rooftop geometry](history/2026-11-30_18-37-25-751446-evaluator-fifth-roof-depth-acceptance.md)

## 115 Fifth Avenue all-angle review history

- [Trace the annex wall showing through the roof](history/2026-11-30_19-12-19-771288-planner-annex-visibility-cause.md)
- [Define full-angle evaluator checks](history/2026-11-30_19-12-19-771977-orchestrator-project-judge-angles.md)
- [Repair reverse facade visibility](history/2026-11-30_19-12-19-772062-coder-annex-visibility-repair.md)
- [Review 104 angles on the corrected model](history/2026-11-30_19-12-19-772144-evaluator-fifth-all-angle-audit.md)

## Building wall coverage instructions

- [Record plain walls for solid building geometry](history/2026-11-30_19-18-22-822081-orchestrator-color-matched-blank-walls.md)

## Splat skill history

- [Create the splat-building skill and depth handoff](history/2026-11-30_19-30-40-826950-orchestrator-build-splat-skill.md)

## Evaluation skill history

- [Add an all-building evaluation skill and research restart](history/2026-11-30_19-38-51-423693-orchestrator-evaluation-skill-research-loop.md)

## Splat tool locations

- [Record the verified splat tool paths](history/2026-11-30_19-44-45-625864-orchestrator-local-splat-tool-paths.md)

## Portable splat toolchain history

- [Verify the upstream splat tools](history/2026-11-30_19-54-36-875364-researcher-portable-splat-artifacts.md)
- [Plan a checkout-local installer](history/2026-11-30_19-54-36-875634-planner-portable-splat-plan.md)
- [Build the local splat launcher](history/2026-11-30_19-54-36-875725-coder-portable-splat-launcher.md)
- [Test the installed tools and release files](history/2026-11-30_19-54-36-875803-tester-portable-splat-checks.md)
- [Install the toolchain and record the portability rule](history/2026-11-30_19-58-09-610730-orchestrator-splat-toolchain-portability.md)
- [Review the splat toolchain and portability instructions](history/2026-11-30_19-58-39-555153-evaluator-accept-portable-splat-toolchain.md)

## Contributor startup history

- [Put startup instructions in the README and project guide](history/2026-11-30_20-08-08-765558-orchestrator-readme-and-building-start.md)
- [Make contributor role prompts reusable across agents](history/2026-11-30_20-15-37-207971-orchestrator-portable-agent-role-prompts.md)
