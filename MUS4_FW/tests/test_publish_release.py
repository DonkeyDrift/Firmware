"""tools/publish_release.py 的单元测试：版本解析、分支→渠道映射、CHANGELOG 抽取、
gh 命令组装与 dry-run 主流程（subprocess 全部打桩，不发网络请求）。"""

import importlib.util
import pathlib
import subprocess

PROJECT_ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPT_PATH = PROJECT_ROOT / "tools" / "publish_release.py"

_SPEC = importlib.util.spec_from_file_location("publish_release", SCRIPT_PATH)
PUBLISH = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(PUBLISH)


class _FakeRunner:
    """按命令前缀返回预设结果，并记录全部调用。"""

    def __init__(self, results):
        self.results = results  # list of (prefix_tuple, CompletedProcess-like)
        self.calls = []

    def __call__(self, cmd, capture_output=True, text=True, cwd=None):
        self.calls.append(list(cmd))
        for prefixes, result in self.results:
            if tuple(cmd[: len(prefixes)]) == prefixes:
                return result
        raise AssertionError("unexpected command: %r" % (cmd,))


def _result(returncode=0, stdout="", stderr=""):
    return subprocess.CompletedProcess(args=[], returncode=returncode, stdout=stdout, stderr=stderr)


def test_read_build_version_parses_current_format():
    text = '#define MUS4_FIRMWARE_NAME "MUS4"\n#define MUS4_FIRMWARE_VERSION "v1.10.18"\n'
    assert PUBLISH.read_build_version(text) == "v1.10.18"


def test_read_build_version_rejects_non_semver():
    import pytest

    with pytest.raises(SystemExit):
        PUBLISH.read_build_version('#define MUS4_FIRMWARE_VERSION "latest"\n')


def test_branch_mapping_tony_prerelease_main_stable_other_refused():
    assert PUBLISH.branch_to_channel("Tony") == "prerelease"
    assert PUBLISH.branch_to_channel("main") == "stable"
    assert PUBLISH.branch_to_channel("Tony-audit-fixes-1129") is None
    assert PUBLISH.branch_to_channel("beta") is None
    assert PUBLISH.branch_to_channel("") is None


def test_changelog_notes_extracts_section_between_headings():
    changelog = (
        "# CHANGELOG.md\n"
        "\n"
        "## 2026-11-29 v1.10.18\n"
        "\n"
        "- feat(ota): 一键更新\n"
        "  - 细节 A\n"
        "  - 细节 B\n"
        "\n"
        "## 2026-11-20 v1.10.17\n"
        "\n"
        "- fix(web,cloud): 假死修复\n"
    )
    notes = PUBLISH.extract_changelog_notes(changelog, "v1.10.18")
    assert "feat(ota): 一键更新" in notes
    assert "细节 B" in notes
    assert "v1.10.17" not in notes
    assert PUBLISH.extract_changelog_notes(changelog, "v9.9.9") == ""


def test_gh_command_marks_prerelease_and_targets_branch():
    asset = pathlib.Path("build/MUS4_FW.ino.bin")
    cmd = PUBLISH.build_gh_command("v1.10.18", asset, "prerelease", "DonkeyDrift/Firmware", "notes", "Tony")
    assert cmd[:3] == ["gh", "release", "create"]
    assert "v1.10.18" in cmd
    assert "--prerelease" in cmd
    assert "--target" in cmd and cmd[cmd.index("--target") + 1] == "Tony"

    cmd_stable = PUBLISH.build_gh_command("v1.11.0", asset, "stable", "DonkeyDrift/Firmware", "", "main")
    assert "--prerelease" not in cmd_stable
    assert cmd_stable[cmd_stable.index("--target") + 1] == "main"


def test_dry_run_publishes_prerelease_from_tony_without_network(tmp_path, capsys):
    build_info = tmp_path / "BuildInfo.h"
    build_info.write_text('#define MUS4_FIRMWARE_VERSION "v1.10.18"\n', encoding="utf-8")
    changelog = tmp_path / "CHANGELOG.md"
    changelog.write_text("# CHANGELOG.md\n\n## 2026-11-29 v1.10.18\n\n- feat(ota): 一键更新\n", encoding="utf-8")
    runner = _FakeRunner(
        [
            (("git", "rev-parse"), _result(stdout="Tony\n")),
            (("gh", "release", "view"), _result(returncode=1, stderr="release not found")),
        ]
    )

    code = PUBLISH.publish(
        ["--skip-build", "--dry-run", "--asset", str(SCRIPT_PATH)],  # 用任意存在文件顶替 bin
        runner=runner,
        build_info_path=build_info,
        changelog_path=changelog,
    )
    assert code == 0
    # dry-run 不真正执行 gh release create，只打印完整命令
    assert not any(call[:3] == ["gh", "release", "create"] for call in runner.calls)
    out = capsys.readouterr().out
    create_line = next(line for line in out.splitlines() if line.startswith("dry-run release: gh release create"))
    assert "gh release create v1.10.18" in create_line
    assert "--prerelease" in create_line
    assert "--target Tony" in create_line
    assert "--repo DonkeyDrift/Firmware" in create_line
    assert "feat(ota)" in create_line  # CHANGELOG 小节作为 release notes 传入


def test_publish_refuses_non_release_branch(tmp_path):
    build_info = tmp_path / "BuildInfo.h"
    build_info.write_text('#define MUS4_FIRMWARE_VERSION "v1.10.18"\n', encoding="utf-8")
    runner = _FakeRunner([(("git", "rev-parse"), _result(stdout="feature-x\n"))])
    code = PUBLISH.publish(
        ["--skip-build", "--dry-run", "--asset", str(SCRIPT_PATH)],
        runner=runner,
        build_info_path=build_info,
        changelog_path=tmp_path / "CHANGELOG.md",
    )
    assert code == 2
    assert all(call[0] != "gh" for call in runner.calls)


def test_publish_refuses_existing_release(tmp_path):
    build_info = tmp_path / "BuildInfo.h"
    build_info.write_text('#define MUS4_FIRMWARE_VERSION "v1.10.18"\n', encoding="utf-8")
    runner = _FakeRunner(
        [
            (("git", "rev-parse"), _result(stdout="Tony\n")),
            (("gh", "release", "view"), _result(returncode=0, stdout="v1.10.18 exists")),
        ]
    )
    code = PUBLISH.publish(
        ["--skip-build", "--dry-run", "--asset", str(SCRIPT_PATH)],
        runner=runner,
        build_info_path=build_info,
        changelog_path=tmp_path / "CHANGELOG.md",
    )
    assert code == 2
    assert not any(call[:3] == ["gh", "release", "create"] for call in runner.calls)
