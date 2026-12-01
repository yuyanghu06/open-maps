# Open Maps

Open Maps builds 3D views of real places. Start here to have an agent build and review a scene on your computer.

## Copy this prompt

Fill in the repository URL, grid cell ID, and boundary. Paste the prompt into an agent with web and terminal access. The full build also needs an image editor that can use multiple reference photos. The [role prompts](.agents/roles/info.md) and skills are plain Markdown that any agent can read.

```text
Build Open Maps cell {cell_id} with boundary {cell_boundary}.
The public repository is {repository_url}.

Find a local checkout of this repository first. A contributor fork with this repository configured as upstream also works. If there is no matching checkout, clone the public repository into a new directory. Preserve existing local work.

Read AGENTS.md and CONTRIBUTE_CELL.md from that checkout. Follow the numbered steps in CONTRIBUTE_CELL.md. Use the Markdown role prompts in .agents/roles/, the assigned skills, and the documented local commands. Check for a multi-image editor at startup and follow the local credential instructions if one is needed.

Give each subagent the role prompt, skills, task, inputs, and output folder. If you cannot start subagents, read each role and run the build stages in order. Use a separate session for the judge, or report that independent review is pending.

Build and review the cell locally. Default to a local package. Follow the submission steps only if I explicitly ask to submit. Report finished coverage, missing views, skipped boundary buildings, local output paths, and submission status.
```

For one building, give the agent its name and street address and use the [single-building instructions](AGENTS.md#start-a-splat-for-one-building).

## Install the local splat tools

Use Python 3.9 or newer and Node.js 22 or newer with npm. Run these commands from the repository root.

```sh
mkdir -p proofs
python3 tools/splat/toolchain.py install
python3 tools/splat/toolchain.py check
```

The `proofs/` folder holds local building studies and is ignored by Git. The installer downloads pinned versions of Brush and SplatTransform into `tools/splat/.runtime/<platform>/` in your checkout. Git tracks the installer, [package manifest](tools/splat/package.json), and [npm lockfile](tools/splat/package-lock.json). The [ignore rules](tools/splat/.gitignore) keep the downloaded binaries and installed npm packages out of Git. See the [tool setup guide](tools/splat/info.md) for supported systems.

The [contributor runbook](CONTRIBUTE_CELL.md) covers image editor setup and credentials, subagent assignments, review, and submission. The local building tools are available now. The public map, catalog, contributor CLI and MCP, and submission service are planned.
