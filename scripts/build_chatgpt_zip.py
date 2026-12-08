"""Builds the ChatGPT (OpenAI Platform) plugin ZIP from this repository.

Usage: python3 scripts/build_chatgpt_zip.py [output.zip]
"""

from __future__ import annotations

import json
import pathlib
import sys
import zipfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import sync_versions

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_OUTPUT = ROOT / "dist" / "stackin-chatgpt-plugin.zip"
MANIFEST = ".codex-plugin/plugin.json"
CONFIG = ROOT / "scripts" / "chatgpt_zip.json"
MCP_TARGET = ".mcp.json"
ASSETS = ("composer-icon.png", "logo.png", "logo-dark.png")
EXCLUDED_KEYS = ("apps",)
FIXED_TIME = (2020, 1, 1, 0, 0, 0)


def config() -> dict:
    return json.loads(CONFIG.read_text())


def mcp_bytes() -> bytes:
    data = {"mcpServers": config()["mcpServers"]}

    return (json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode()


def manifest_bytes() -> bytes:
    data = json.loads((ROOT / MANIFEST).read_text())

    for key in EXCLUDED_KEYS:
        data.pop(key, None)

    data["name"] = config()["name"]
    data["version"] = sync_versions.last_version()
    data["skills"] = "./skills/"
    data["mcpServers"] = f"./{MCP_TARGET}"
    data["extensions"] = {"com.openai": {"review": {"test_cases": config()["test_cases"]}}}

    return (json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode()


def entries() -> list[tuple[str, bytes]]:
    files = [
        (MANIFEST, manifest_bytes()),
        (MCP_TARGET, mcp_bytes()),
        ("LICENSE", (ROOT / "LICENSE").read_bytes()),
    ]

    for name in ASSETS:
        files.append((f"assets/{name}", (ROOT / "assets" / name).read_bytes()))

    skills = ROOT / "plugin" / "skills"

    for path in sorted(skills.rglob("*")):
        if path.is_file():
            files.append((f"skills/{path.relative_to(skills).as_posix()}", path.read_bytes()))

    return files


def build(output: pathlib.Path) -> pathlib.Path:
    output.parent.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, content in entries():
            info = zipfile.ZipInfo(name, FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, content)

    return output


def main() -> int:
    output = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else DEFAULT_OUTPUT
    print(build(output))

    return 0


if __name__ == "__main__":
    sys.exit(main())
