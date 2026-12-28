"""Native release versions must come from the same application version."""
import ast
from pathlib import Path

import pytest
from PyInstaller.building import makespec

import build_release_metadata as metadata
from jingleplayer_version import APP_VERSION


@pytest.mark.parametrize("version,numeric,build,flags", [
    ("1.1.0-rc1", (1, 1, 0, 1), "1.1.0fc1", 2),
    ("1.1.0-rc2", (1, 1, 0, 2), "1.1.0fc2", 2),
    ("1.1.0", (1, 1, 0, 0), "1.1.0", 0),
])
def test_native_version_formats_and_prerelease_flags(version, numeric, build, flags):
    tree = ast.parse(metadata.windows_resource(version), mode="eval")
    fixed = next(node for node in ast.walk(tree) if isinstance(node, ast.Call)
                 and isinstance(node.func, ast.Name) and node.func.id == "FixedFileInfo")
    values = {kw.arg: ast.literal_eval(kw.value) for kw in fixed.keywords}
    assert values["filevers"] == values["prodvers"] == numeric
    assert values["flags"] == flags
    strings = {ast.literal_eval(node.args[0]): ast.literal_eval(node.args[1])
               for node in ast.walk(tree) if isinstance(node, ast.Call)
               and isinstance(node.func, ast.Name) and node.func.id == "StringStruct"}
    assert strings["FileVersion"] == strings["ProductVersion"] == version
    info = metadata.macos_info(version)
    assert info["CFBundleShortVersionString"] == "1.1.0"
    assert info["CFBundleVersion"] == build
    assert info["JingleplayerVersion"] == version


@pytest.mark.parametrize("version", ["1.1", "1.1.0-rc0", "1.1.0-rc256", "65536.0.0"])
def test_invalid_native_versions_are_rejected(version):
    with pytest.raises(ValueError):
        metadata.version_parts(version)


def test_actual_generated_mac_spec_keeps_resources_architecture_and_identity(tmp_path, monkeypatch):
    monkeypatch.setattr(makespec, "is_darwin", True)
    entry = tmp_path / "app.py"
    entry.write_text("pass\n", encoding="utf-8")
    spec = Path(makespec.main(
        [str(entry)], name="Jingleplayer", console=False,
        specpath=str(tmp_path / "spec with spaces"), target_arch="arm64",
        datas=[(str(tmp_path / "HELP.md"), ".")],
        bundle_identifier="org.jingleplayer.Jingleplayer", shorthand_manifest=None,
    ))
    before = ast.parse(spec.read_text(encoding="utf-8"))
    metadata.update_macos_spec(spec, APP_VERSION)
    after = ast.parse(spec.read_text(encoding="utf-8"))
    # Only BUNDLE metadata is modified; Analysis, EXE, PYZ and COLLECT stay intact.
    assert [ast.dump(node) for node in before.body[:-1]] == [ast.dump(node) for node in after.body[:-1]]
    bundle = after.body[-1].value
    keywords = {kw.arg: ast.literal_eval(kw.value) for kw in bundle.keywords}
    assert keywords["name"] == "Jingleplayer.app"
    assert keywords["bundle_identifier"] == "org.jingleplayer.Jingleplayer"
    assert keywords["info_plist"] == metadata.macos_info(APP_VERSION)
    assert keywords["version"] == metadata.macos_info(APP_VERSION)["CFBundleShortVersionString"]
