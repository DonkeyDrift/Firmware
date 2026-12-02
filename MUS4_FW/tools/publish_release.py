#!/usr/bin/env python3
"""Publish the MUS4_FW firmware build as a GitHub Release.

发布约定（与固件 mus4_update 一键更新对齐）：

- tag 即 ``BuildInfo.h`` 里的版本号（``vX.Y.Z``），release 资产名固定
  ``MUS4_FW.ino.bin``（固件按这个名字在 release assets 里找平台资产）。
- **Tony 分支 → prerelease（Beta 渠道）**；**main 分支 → stable（GitHub latest）**。
  其它分支默认拒绝发布（避免把未同步的中间态当成更新源），确需发布用
  ``--force-channel`` 显式指定。
- release notes 取自 ``CHANGELOG.md`` 中该版本小节（``## <date> <tag>`` 到下一个
  ``## `` 标题之间），没有对应小节时退化为一行说明。

用法（在 MUS4_FW 目录或其子目录运行）::

    python tools/publish_release.py                 # 编译 + 创建 release
    python tools/publish_release.py --skip-build    # 直接用 build/ 里的产物
    python tools/publish_release.py --dry-run       # 只打印将要执行的命令

依赖：``git``（当前分支）、``gh`` CLI（已登录 DonkeyDrift 账号）、
``arduino-cli.py``（--skip-build 时不需要）。

退出码：0 成功；2 参数/状态问题；3 编译或 gh 失败。
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path
from typing import Callable, List, Optional

PROJECT_ROOT = Path(__file__).resolve().parents[1]
BUILD_INFO = PROJECT_ROOT / "libraries" / "mus4_core" / "src" / "BuildInfo.h"
CHANGELOG = PROJECT_ROOT / "CHANGELOG.md"
DEFAULT_ASSET = PROJECT_ROOT / "build" / "MUS4_FW.ino.bin"
DEFAULT_REPO = "DonkeyDrift/Firmware"

PRERELEASE_BRANCH = "Tony"   # Beta 渠道来源分支
STABLE_BRANCH = "main"       # stable（GitHub latest）来源分支

_BUILD_VERSION_RE = re.compile(r'#define MUS4_FIRMWARE_VERSION\s+"([^"]+)"')
_VERSION_TAG_RE = re.compile(r"^v\d+\.\d+\.\d+$")
_CHANGELOG_HEADING_RE = re.compile(r"^## .*? (v\d+\.\d+\.\d+)\s*$", re.MULTILINE)
# esp_app_desc_t 的魔数（小端 0xABCD5432），其后 +16 字节起是 version[32]。
_APP_DESC_MAGIC = b"\x32\x54\xcd\xab"
_APP_DESC_VERSION_OFFSET = 16
_APP_DESC_VERSION_LEN = 32

Runner = Callable[..., subprocess.CompletedProcess]


def read_build_version(build_info_text: str) -> str:
    """Return MUS4_FIRMWARE_VERSION from BuildInfo.h content (e.g. ``v1.10.17``)."""
    match = _BUILD_VERSION_RE.search(build_info_text)
    if match is None:
        raise SystemExit("error: BuildInfo.h has no MUS4_FIRMWARE_VERSION define")
    version = match.group(1).strip()
    if not _VERSION_TAG_RE.match(version):
        raise SystemExit("error: MUS4_FIRMWARE_VERSION %r is not a vX.Y.Z tag" % version)
    return version


def read_image_version(image_bytes: bytes) -> Optional[str]:
    """Extract the embedded firmware version from an ESP32 app image.

    Scans for the esp_app_desc_t magic word and reads the version[32] field
    that follows the 16-byte header (magic + secure_version + reserv1).  The
    linker keeps exactly one app descriptor per image.  Returns None when the
    magic is absent or the version field is not a printable vX.Y.Z tag.
    """
    index = image_bytes.find(_APP_DESC_MAGIC)
    if index < 0:
        return None
    field = image_bytes[index + _APP_DESC_VERSION_OFFSET : index + _APP_DESC_VERSION_OFFSET + _APP_DESC_VERSION_LEN]
    version = field.split(b"\x00", 1)[0].decode("utf-8", "replace").strip()
    if not _VERSION_TAG_RE.match(version):
        return None
    return version


def branch_to_channel(branch: str) -> Optional[str]:
    """Map a git branch to the release channel: Tony→prerelease, main→stable."""
    branch = (branch or "").strip()
    if branch == PRERELEASE_BRANCH:
        return "prerelease"
    if branch == STABLE_BRANCH:
        return "stable"
    return None


def extract_changelog_notes(changelog_text: str, version: str) -> str:
    """Return the CHANGELOG section body for ``version`` (heading line excluded).

    The section spans from the ``## <date> <version>`` heading to the next
    ``## `` heading (or EOF).  Returns an empty string when there is no such
    section.
    """
    body = changelog_text.splitlines()
    start = None
    for index, line in enumerate(body):
        if line.startswith("## ") and line.rstrip().endswith(" " + version):
            start = index + 1
            break
    if start is None:
        return ""
    section: List[str] = []
    for line in body[start:]:
        if line.startswith("## "):
            break
        section.append(line)
    return "\n".join(section).strip()


def build_gh_command(
    tag: str,
    asset: Path,
    channel: str,
    repo: str,
    notes: str,
    target_branch: Optional[str],
) -> List[str]:
    """Compose the ``gh release create`` argv for this release."""
    cmd = ["gh", "release", "create", tag, str(asset), "--repo", repo, "--title", "MUS4_FW " + tag]
    if notes:
        cmd += ["--notes", notes]
    else:
        cmd += ["--notes", "Release " + tag]
    if channel == "prerelease":
        cmd.append("--prerelease")
    if target_branch:
        cmd += ["--target", target_branch]
    return cmd


def compile_command() -> List[str]:
    """Compose the firmware compile command (python arduino-cli.py -c)."""
    return [sys.executable, str(PROJECT_ROOT / "arduino-cli.py"), "-c", "--sketch", "MUS4_FW.ino"]


def _run(cmd: List[str], runner: Runner = subprocess.run, **kwargs) -> subprocess.CompletedProcess:
    kwargs.setdefault("capture_output", True)
    kwargs.setdefault("text", True)
    return runner(cmd, **kwargs)


def publish(
    argv: Optional[List[str]] = None,
    runner: Runner = subprocess.run,
    build_info_path: Optional[Path] = None,
    changelog_path: Optional[Path] = None,
) -> int:
    parser = argparse.ArgumentParser(
        prog="publish_release",
        description="Compile MUS4_FW and publish it as a GitHub Release (Tony→prerelease, main→stable).",
    )
    parser.add_argument("--repo", default=DEFAULT_REPO, help="GitHub repository owner/name (default: %(default)s)")
    parser.add_argument("--asset", type=Path, default=DEFAULT_ASSET, help="path of the .bin to upload")
    parser.add_argument("--skip-build", action="store_true", help="use the existing build output, do not compile")
    parser.add_argument("--force-channel", choices=["prerelease", "stable"], help="override the branch→channel mapping")
    parser.add_argument("--dry-run", action="store_true", help="print the commands without running compile/gh")
    args = parser.parse_args(argv)

    version = read_build_version((build_info_path or BUILD_INFO).read_text(encoding="utf-8"))

    branch_result = _run(["git", "rev-parse", "--abbrev-ref", "HEAD"], runner=runner)
    branch = (branch_result.stdout or "").strip()
    if branch_result.returncode != 0:
        print("error: cannot determine current git branch: %s" % (branch_result.stderr or "").strip(), file=sys.stderr)
        return 2
    channel = args.force_channel or branch_to_channel(branch)
    if channel is None:
        print(
            "error: branch %r is neither %s (prerelease) nor %s (stable); use --force-channel to override"
            % (branch, PRERELEASE_BRANCH, STABLE_BRANCH),
            file=sys.stderr,
        )
        return 2

    if not args.skip_build:
        compile_cmd = compile_command()
        if args.dry_run:
            print("dry-run compile: %s" % " ".join(compile_cmd))
        else:
            print("compiling firmware (%s, channel=%s)..." % (version, channel))
            result = _run(compile_cmd, runner=runner, cwd=PROJECT_ROOT)
            if result.returncode != 0:
                print("error: compile failed:\n%s%s" % (result.stdout or "", result.stderr or ""), file=sys.stderr)
                return 3

    asset: Path = args.asset
    if not asset.is_file():
        print("error: firmware binary not found: %s (run arduino-cli.py -c first)" % asset, file=sys.stderr)
        return 2

    if args.skip_build:
        # 跳过构建时必须验证资产与当前 BuildInfo 的构建身份一致（Issue #239）：
        # 陈旧残留或任意文件不得以当前版本 tag 发布，否则 Release/OTA 内容与版本不符。
        try:
            image_bytes = asset.read_bytes()
        except OSError as exc:
            print("error: cannot read %s: %s" % (asset, exc), file=sys.stderr)
            return 2
        image_version = read_image_version(image_bytes)
        if image_version is None:
            print(
                "error: %s has no readable embedded firmware version; refusing to publish a stale or foreign asset"
                % asset,
                file=sys.stderr,
            )
            return 2
        if image_version != version:
            print(
                "error: %s embeds version %s but BuildInfo.h is %s; rebuild or pass the matching asset"
                % (asset, image_version, version),
                file=sys.stderr,
            )
            return 2

    tag_result = _run(["gh", "release", "view", version, "--repo", args.repo], runner=runner)
    if tag_result.returncode == 0:
        print("error: release %s already exists in %s" % (version, args.repo), file=sys.stderr)
        return 2

    notes = extract_changelog_notes((changelog_path or CHANGELOG).read_text(encoding="utf-8"), version)
    # Release target must be a branch that exists on the remote. With
    # --force-channel the local branch may be a short-lived sync/CI branch
    # that no longer exists by the time the release is created, so map the
    # channel to the canonical remote branch instead.
    target_branch = "Tony" if channel == "prerelease" else "main"
    gh_cmd = build_gh_command(version, asset, channel, args.repo, notes, target_branch=target_branch)
    if args.dry_run:
        print("dry-run release: %s" % " ".join(gh_cmd))
        return 0

    print("creating %s release %s in %s..." % (channel, version, args.repo))
    result = _run(gh_cmd, runner=runner)
    if result.returncode != 0:
        print("error: gh release create failed:\n%s%s" % (result.stdout or "", result.stderr or ""), file=sys.stderr)
        return 3
    url = (result.stdout or "").strip()
    print("published %s (%s): %s" % (version, channel, url or "ok"))
    return 0


if __name__ == "__main__":
    sys.exit(publish())
