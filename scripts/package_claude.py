"""Build deterministic Claude Desktop ZIPs or compare them to the source files."""
import argparse
import io
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def bundle(entry):
    folder = ROOT / "plugins" / entry["name"]
    if entry["source"] != f"./plugins/{entry['name']}":
        raise ValueError(f"Unexpected marketplace path for {entry['name']}")
    manifest = read_json(folder / ".claude-plugin/plugin.json")
    if manifest["name"] != entry["name"]:
        raise ValueError(f"Manifest name mismatch in {folder}")
    # Only include the Claude manifest, public MCP configuration, icon and skills.
    files = [folder / ".claude-plugin/plugin.json", folder / ".mcp.json",
             folder / manifest["icon"], *sorted(folder.glob("skills/*/SKILL.md"))]
    output = io.BytesIO()
    with ZipFile(output, "w") as archive:
        for path in files:
            if path.resolve() != path or not path.is_file():
                raise ValueError(f"Invalid plugin file: {path}")
            info = ZipInfo(path.relative_to(folder).as_posix())
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes())
    return output.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if an archive is missing or stale")
    args = parser.parse_args()
    for entry in read_json(ROOT / ".claude-plugin/marketplace.json")["plugins"]:
        path = ROOT / "downloads" / (entry["name"] + ".zip")
        data = bundle(entry)
        if args.check:
            if not path.is_file() or path.read_bytes() != data:
                raise SystemExit(f"Rebuild {path.name} with python3 scripts/package_claude.py")
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(data)
        print(path.name, len(data), "bytes")


if __name__ == "__main__":
    main()
