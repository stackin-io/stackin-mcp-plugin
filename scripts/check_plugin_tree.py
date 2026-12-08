"""Validates the tree published on the `claude-plugin` branch."""

from __future__ import annotations

import pathlib
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from check_manifests import ALLOWED_NAMES, ALLOWED_SUFFIXES, FORBIDDEN_NAMES

MANIFEST = ".claude-plugin/plugin.json"
SYMLINK_MODE = "120000"


def check(ref: str) -> list[str]:
    output = subprocess.run(
        ["git", "ls-tree", "-r", "-z", ref],
        check=True,
        capture_output=True,
        text=True,
    ).stdout

    errors: list[str] = []
    paths: list[str] = []

    for entry in filter(None, output.split("\0")):
        meta, path = entry.split("\t", 1)
        mode = meta.split()[0]
        paths.append(path)
        name = pathlib.PurePosixPath(path).name
        suffix = pathlib.PurePosixPath(path).suffix.lower()

        if mode == SYMLINK_MODE:
            errors.append(f"{path}: symlinks are not accepted")

        if name in FORBIDDEN_NAMES or not (name in ALLOWED_NAMES or suffix in ALLOWED_SUFFIXES):
            errors.append(f"{path}: file type is not accepted")

    if MANIFEST not in paths:
        errors.append(f"{MANIFEST}: missing at the root")

    return errors


def main() -> int:
    ref = sys.argv[1] if len(sys.argv) > 1 else "HEAD"
    errors = check(ref)

    for error in errors:
        print(error)

    print(f"{ref}: {len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
