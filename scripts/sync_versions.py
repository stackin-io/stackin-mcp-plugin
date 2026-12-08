"""Writes LAST_VERSION into every versioned manifest.

Usage: python3 scripts/sync_versions.py [--check]
"""

from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LAST_VERSION = ROOT / "LAST_VERSION"
VERSIONED = [
    "server.json",
    "gemini-extension.json",
    "plugin/.claude-plugin/plugin.json",
    ".codex-plugin/plugin.json",
    ".cursor-plugin/plugin.json",
]
VERSION_FIELD = re.compile(r'^(\s{2}"version":\s*")([^"]*)(")', re.M)


def last_version() -> str:
    return LAST_VERSION.read_text().strip()


def stamp(text: str, version: str) -> str:
    return VERSION_FIELD.sub(rf"\g<1>{version}\g<3>", text, count=1)


def declared(text: str) -> str | None:
    match = VERSION_FIELD.search(text)

    return match.group(2) if match else None


def drift(version: str) -> dict[str, str | None]:
    found = {name: declared((ROOT / name).read_text()) for name in VERSIONED}

    return {name: value for name, value in found.items() if value != version}


def sync(version: str) -> list[str]:
    touched = []

    for name in VERSIONED:
        path = ROOT / name
        text = path.read_text()
        updated = stamp(text, version)

        if updated != text:
            path.write_text(updated)
            touched.append(name)

    return touched


def main() -> int:
    version = last_version()

    if "--check" in sys.argv[1:]:
        wrong = drift(version)

        for name, value in wrong.items():
            print(f"{name}: version {value!r}, LAST_VERSION is {version}")

        return 1 if wrong else 0

    for name in sync(version):
        print(f"{name} -> {version}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
