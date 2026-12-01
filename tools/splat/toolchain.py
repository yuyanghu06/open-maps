#!/usr/bin/env python3
"""Install and run the pinned Open Maps tools in this checkout."""

import argparse
from contextlib import contextmanager
from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import platform
import re
import shutil
import stat
import subprocess
import sys
import tarfile
import tempfile
from urllib.request import Request, urlopen
import zipfile


TOOL_ROOT = Path(__file__).resolve().parent
RUNTIME_ROOT = TOOL_ROOT / ".runtime"
BRUSH_VERSION = "0.3.0"
SPLAT_TRANSFORM_VERSION = "3.12.0"
BRUSH_RELEASE = f"https://github.com/ArthurBrussee/brush/releases/download/v{BRUSH_VERSION}/"
INSTALL_STATE = ".open-maps-install.json"
TRANSFORM_PACKAGE = Path("node_modules", "@playcanvas", "splat-transform")
TRANSFORM_ENTRY = TRANSFORM_PACKAGE / "bin/cli.mjs"
NPM_INPUTS = ("package.json", "package-lock.json")


@dataclass(frozen=True)
class Release:
    label: str
    archive: str
    sha256: str
    executable: str = "brush_app"


RELEASES = {
    ("Darwin", "arm64"): Release(
        "macos-arm64", "brush-app-aarch64-apple-darwin.tar.xz",
        "65b2631398c839be3c1d4d7160fe2326389dec87830aac0710985e6690a1048c",
    ),
    ("Linux", "x86_64"): Release(
        "linux-x64", "brush-app-x86_64-unknown-linux-gnu.tar.xz",
        "4f0f9a8785d1951c62df26aae247c02c5bba32b00f40b06df4e1c9b867399e20",
    ),
    ("Windows", "x86_64"): Release(
        "windows-x64", "brush-app-x86_64-pc-windows-msvc.zip",
        "b68e3e9cf052d51bf3ee30776fa5a364de7f2ba13b58443128ff797bb7bcfcd6", "brush_app.exe",
    ),
}


def current_release():
    system = platform.system()
    machine = platform.machine().lower()
    machine = {"amd64": "x86_64", "x64": "x86_64", "aarch64": "arm64"}.get(machine, machine)
    release = RELEASES.get((system, machine))
    if release is None:
        choices = ", ".join(item.label for item in RELEASES.values())
        raise RuntimeError(f"Unsupported platform {system}/{machine}. Supported platforms: {choices}.")
    return release


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def json_object(path):
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return value if isinstance(value, dict) else {}


def brush_state(release):
    return {"version": BRUSH_VERSION, "archive": release.archive, "sha256": release.sha256}


def transform_state():
    return {"version": SPLAT_TRANSFORM_VERSION, **{name: sha256(TOOL_ROOT / name) for name in NPM_INPUTS}}


def brush_ready(folder, release):
    executable = folder / release.executable
    return (executable.is_file() and executable.resolve() == executable and os.access(executable, os.X_OK)
            and json_object(folder / INSTALL_STATE) == brush_state(release))


def transform_ready(folder, expected):
    entry = folder / TRANSFORM_ENTRY
    return (entry.is_file() and entry.resolve() == entry
            and json_object(folder / TRANSFORM_PACKAGE / "package.json").get("version") == SPLAT_TRANSFORM_VERSION
            and json_object(folder / INSTALL_STATE) == expected)


def executable_on_path(name):
    found = shutil.which(name)
    if found is None:
        raise RuntimeError(f"{name} was not found on PATH. Install Node.js 22 or newer with npm.")
    return found


def require_node():
    node = executable_on_path("node")
    result = subprocess.run([node, "--version"], check=True, capture_output=True, text=True)
    match = re.fullmatch(r"v?(\d+)\.\d+\.\d+(?:[-+].*)?", result.stdout.strip())
    if not match or int(match.group(1)) < 22:
        raise RuntimeError(f"SplatTransform needs Node.js 22 or newer. Found {result.stdout.strip()!r}.")
    return node


def version_probe(command, name, version):
    result = subprocess.run([*command, "--version"], capture_output=True, text=True)
    output = "\n".join(part.strip() for part in (result.stdout, result.stderr) if part.strip())
    if result.returncode != 0 or not re.search(rf"\bv?{re.escape(version)}\b", output):
        raise RuntimeError(f"Could not verify {name} {version}. Output: {output or '(empty)'}")
    return output


def archive_path(name, wrapper):
    path = PurePosixPath(name)
    if (path.is_absolute() or not path.parts or "\\" in name or ":" in name or "\0" in name
            or any(part.endswith((".", " ")) for part in path.parts)):
        raise ValueError(f"Unsafe path in Brush release archive: {name!r}")
    if wrapper is None:
        return Path(*path.parts)
    if path.parts[0] != wrapper:
        raise ValueError(f"Brush release entry lies outside {wrapper!r}: {name!r}")
    return Path(*path.parts[1:])


def copy_archive_file(source, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    with source, target.open("xb") as file:
        shutil.copyfileobj(source, file)


def extract_release(archive, destination, release):
    destination.mkdir()
    if release.archive.endswith(".zip"):
        with zipfile.ZipFile(archive) as package:
            for member in package.infolist():
                target = destination / archive_path(member.filename, None)
                mode = stat.S_IFMT(member.external_attr >> 16)
                if mode not in (0, stat.S_IFREG, stat.S_IFDIR):
                    raise ValueError(f"Unsupported entry in Brush ZIP: {member.filename!r}")
                if member.is_dir():
                    target.mkdir(parents=True, exist_ok=True)
                else:
                    copy_archive_file(package.open(member), target)
    else:
        wrapper = release.archive.removesuffix(".tar.xz")
        with tarfile.open(archive, "r:xz") as package:
            for member in package:
                target = destination / archive_path(member.name, wrapper)
                if member.isdir():
                    target.mkdir(parents=True, exist_ok=True)
                elif member.isfile():
                    copy_archive_file(package.extractfile(member), target)
                else:
                    raise ValueError(f"Unsupported entry in Brush tarball: {member.name!r}")


def save_state(folder, state):
    (folder / INSTALL_STATE).write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")


def stage_brush(staging, release):
    archive = staging / release.archive
    request = Request(BRUSH_RELEASE + release.archive, headers={"User-Agent": "Open-Maps-Splat-Toolchain"})
    print(f"Downloading Brush {BRUSH_VERSION} for {release.label}", flush=True)
    with urlopen(request, timeout=90) as response, archive.open("xb") as file:
        shutil.copyfileobj(response, file)
    if sha256(archive) != release.sha256:
        raise ValueError(f"SHA-256 mismatch for {release.archive}; the downloaded archive was not installed.")

    destination = staging / "new"
    extract_release(archive, destination, release)
    executable = destination / release.executable
    if not executable.is_file():
        raise RuntimeError(f"The Brush release does not contain {release.executable} in the expected directory.")
    if os.name != "nt":
        executable.chmod(0o755)
    version_probe([str(executable)], "Brush", BRUSH_VERSION)
    save_state(destination, brush_state(release))
    return destination


def stage_transform(staging, node, npm, state):
    destination = staging / "new"
    destination.mkdir()
    for file in NPM_INPUTS:
        shutil.copyfile(TOOL_ROOT / file, destination / file)
    print(f"Installing SplatTransform {SPLAT_TRANSFORM_VERSION} with npm ci", flush=True)
    subprocess.run([npm, "ci", "--no-audit", "--no-fund"], cwd=destination, check=True)
    if json_object(destination / TRANSFORM_PACKAGE / "package.json").get("version") != SPLAT_TRANSFORM_VERSION:
        raise RuntimeError(f"npm did not install the expected SplatTransform {SPLAT_TRANSFORM_VERSION} package.")
    if not (destination / TRANSFORM_ENTRY).is_file():
        raise RuntimeError(f"The SplatTransform package is missing its expected entry file: {TRANSFORM_ENTRY}")
    version_probe([node, str(destination / TRANSFORM_ENTRY)], "SplatTransform", SPLAT_TRANSFORM_VERSION)
    save_state(destination, state)
    return destination


def publish(staged, current):
    previous = staged.parent / "previous"
    had_previous = current.exists() or current.is_symlink()
    if had_previous:
        current.rename(previous)
    try:
        staged.rename(current)
    except OSError:
        if had_previous:
            previous.rename(current)
        raise


@contextmanager
def install_lock(folder):
    # The OS releases the lock even if the installer is interrupted.
    with (folder / ".install.lock").open("a+b") as file:
        file.seek(0)
        try:
            if os.name == "nt":
                import msvcrt
                msvcrt.locking(file.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(file.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as error:
            raise RuntimeError(f"Another toolchain installation is using {folder}. Retry after it finishes.") from error
        yield


def install(release, runtime):
    if runtime.resolve() != runtime:
        raise RuntimeError(f"Toolchain runtime cannot point outside its checkout: {runtime}")
    runtime.mkdir(parents=True, exist_ok=True)
    with install_lock(runtime):
        expected = transform_state()
        brush = runtime / "brush"
        transform = runtime / "splat-transform"
        if not brush_ready(brush, release):
            with tempfile.TemporaryDirectory(prefix=".brush-", dir=runtime) as staging:
                publish(stage_brush(Path(staging), release), brush)
        if not transform_ready(transform, expected):
            node = require_node()
            npm = executable_on_path("npm.cmd" if os.name == "nt" else "npm")
            with tempfile.TemporaryDirectory(prefix=".splat-transform-", dir=runtime) as staging:
                publish(stage_transform(Path(staging), node, npm, expected), transform)
        print(f"Brush {BRUSH_VERSION} and SplatTransform {SPLAT_TRANSFORM_VERSION} installed in {runtime}")


def command_for(name, release, runtime):
    folder = runtime / name
    if name == "brush" and brush_ready(folder, release):
        return [str(folder / release.executable)]
    if name == "splat-transform" and transform_ready(folder, transform_state()):
        return [require_node(), str(folder / TRANSFORM_ENTRY)]
    raise RuntimeError(f"{name} is missing or out of date. Run {sys.executable} {TOOL_ROOT / 'toolchain.py'} install.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("install", "check", "brush", "splat-transform"))
    parser.add_argument("arguments", nargs=argparse.REMAINDER, help="arguments passed to Brush or SplatTransform")
    args = parser.parse_args()
    if args.command in ("install", "check") and args.arguments:
        parser.error(f"{args.command} does not accept extra arguments")

    try:
        release = current_release()
        runtime = RUNTIME_ROOT / release.label
        if args.command == "install":
            install(release, runtime)
        elif args.command == "check":
            for command, name, version in (("brush", "Brush", BRUSH_VERSION),
                                           ("splat-transform", "SplatTransform", SPLAT_TRANSFORM_VERSION)):
                launcher = command_for(command, release, runtime)
                print(f"{version_probe(launcher, name, version)} ({launcher[-1]})", flush=True)
        else:
            launcher = command_for(args.command, release, runtime)
            result = subprocess.run([*launcher, *args.arguments])
            return result.returncode if result.returncode >= 0 else 128 - result.returncode
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError, tarfile.TarError, zipfile.BadZipFile) as error:
        print(f"Open Maps toolchain: {error}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        return 130
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
