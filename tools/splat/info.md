# Local splat toolchain

Run from the checkout root to install and verify the pinned tools.

```sh
python3 tools/splat/toolchain.py install
python3 tools/splat/toolchain.py check
```

Use Python 3.9 or later for the installer and Node.js 22 or later with npm. On Windows, use `py -3` in place of `python3` if that is how Python is installed. The first install downloads Brush from its official release and installs SplatTransform from the npm lockfile. Later runs reuse the verified copies. Brush training and SplatTransform rendering also need a supported graphics driver.

| Platform | Runtime directory |
| --- | --- |
| Apple Silicon macOS 26 or later | `tools/splat/.runtime/macos-arm64/` |
| x64 Linux with glibc 2.35 or later and libstdc++ with `GLIBCXX_3.4.30` | `tools/splat/.runtime/linux-x64/` |
| x64 Windows | `tools/splat/.runtime/windows-x64/` |

Each platform directory has a `brush/` installation and a `splat-transform/` npm installation. The launcher chooses the directory for the host and keeps the caller's working directory for data paths. The runtime directory is ignored by Git. Each computer runs the same installer inside its own checkout.

```sh
python3 tools/splat/toolchain.py brush --version
python3 tools/splat/toolchain.py splat-transform building.ply building.spz
python3 tools/splat/toolchain.py splat-transform building.spz --stats json null
```

From another working directory, pass the path to the launcher in your checkout. Input and output paths stay relative to the working directory you ran the command from. Use the [build-splat skill](../../.agents/skills/build-splat/SKILL.md) for fitting and validation.

The toolchain pins Brush **0.3.0** and SplatTransform **3.12.0**. The platform list follows the desktop binaries from the pinned Brush release and the native graphics library shipped by SplatTransform's WebGPU dependency. [Brush release](https://github.com/ArthurBrussee/brush/releases/tag/v0.3.0) · [SplatTransform npm package](https://www.npmjs.com/package/@playcanvas/splat-transform/v/3.12.0) · [WebGPU npm package](https://www.npmjs.com/package/webgpu/v/0.6.2)
