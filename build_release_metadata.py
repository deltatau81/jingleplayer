"""Generate native version metadata from the central application version."""
import argparse
import ast
from pathlib import Path
import re

from jingleplayer_version import APP_VERSION


def version_parts(version):
    match = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)(?:-rc(\d+))?", version)
    if not match:
        raise ValueError(f"Unsupported release version: {version}")
    major, minor, patch = map(int, match.groups()[:3])
    candidate = int(match[4]) if match[4] else 0
    if max(major, minor, patch) > 65535 or (match[4] and not 1 <= candidate <= 255):
        raise ValueError("Version exceeds native metadata ranges")
    return major, minor, patch, candidate


def macos_info(version):
    major, minor, patch, candidate = version_parts(version)
    short = f"{major}.{minor}.{patch}"
    return {
        "CFBundleShortVersionString": short,
        "CFBundleVersion": short + (f"fc{candidate}" if candidate else ""),
        "CFBundleGetInfoString": f"Jingleplayer {version}",
        "JingleplayerVersion": version,
    }


def windows_resource(version):
    parts = version_parts(version)
    flags = 2 if parts[3] else 0
    strings = {
        "FileDescription": "Jingleplayer",
        "FileVersion": version,
        "InternalName": "Jingleplayer",
        "OriginalFilename": "Jingleplayer.exe",
        "ProductName": "Jingleplayer",
        "ProductVersion": version,
    }
    entries = ",\n".join(f"StringStruct({key!r}, {value!r})" for key, value in strings.items())
    return f"""VSVersionInfo(
    ffi=FixedFileInfo(filevers={parts!r}, prodvers={parts!r}, mask=0x3f,
                      flags={flags}, OS=0x40004, fileType=1, subtype=0, date=(0, 0)),
    kids=[StringFileInfo([StringTable('040904B0', [{entries}])]),
          VarFileInfo([VarStruct('Translation', [1033, 1200])])])
"""


def update_macos_spec(path, version):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    bundles = [node for node in ast.walk(tree) if isinstance(node, ast.Call)
               and isinstance(node.func, ast.Name) and node.func.id == "BUNDLE"]
    if len(bundles) != 1:
        raise ValueError("Expected exactly one generated macOS BUNDLE")
    bundle = bundles[0]
    info = macos_info(version)
    existing = next((kw for kw in bundle.keywords if kw.arg == "info_plist"), None)
    if existing is not None:
        previous = ast.literal_eval(existing.value)
        if previous is not None:
            info = {**previous, **info}
    bundle.keywords = [kw for kw in bundle.keywords if kw.arg not in ("version", "info_plist")]
    bundle.keywords.extend([
        ast.keyword(arg="version", value=ast.Constant(info["CFBundleShortVersionString"])),
        ast.keyword(arg="info_plist", value=ast.parse(repr(info), mode="eval").body),
    ])
    ast.fix_missing_locations(tree)
    path.write_text(ast.unparse(tree) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("platform", choices=("windows", "macos"))
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    if args.platform == "windows":
        args.path.write_text(windows_resource(APP_VERSION), encoding="utf-8")
    else:
        update_macos_spec(args.path, APP_VERSION)


if __name__ == "__main__":
    main()
