"""Fails when a manifest is malformed in a way its client would ignore silently.

Every client here skips a bad manifest without an error. Codex drops an app
whose `id` is empty with a log warning and nothing else, which is how the
ChatGPT app declaration went missing for two months. This turns those cases
into a red build.
"""

from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugin"
ALLOWED_SUFFIXES = {".md", ".txt", ".json", ".yaml", ".yml", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico"}
ALLOWED_NAMES = {"LICENSE", "LICENSE.md", "LICENSE.txt", ".gitignore"}
FORBIDDEN_NAMES = {"AGENTS.md", "CLAUDE.md"}
MAX_DESCRIPTION = 120
LISTING_URLS = ("documentationUrl", "supportUrl", "privacyPolicyUrl", "termsOfServiceUrl")
APP_ID = re.compile(r"^asdk_app_[0-9a-f]{32}$")
MANIFESTS = [
    ".app.json",
    "plugin/.mcp.json",
    "server.json",
    "gemini-extension.json",
    "plugin/.claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    ".codex-plugin/plugin.json",
    ".cursor-plugin/plugin.json",
    ".agents/plugins/marketplace.json",
]
VERSIONED = [
    "server.json",
    "gemini-extension.json",
    "plugin/.claude-plugin/plugin.json",
    ".codex-plugin/plugin.json",
    ".cursor-plugin/plugin.json",
]


def parse_version(text: str) -> tuple[int, ...] | None:
    match = re.match(r"^(\d+)\.(\d+)\.(\d+)", text.strip())
    return tuple(int(part) for part in match.groups()) if match else None


def load(relative: str, errors: list[str]) -> dict | None:
    path = ROOT / relative
    if not path.is_file():
        errors.append(f"{relative}: missing")
        return None
    try:
        return json.loads(path.read_text())
    except json.JSONDecodeError as error:
        errors.append(f"{relative}: invalid JSON ({error})")
        return None


def check_apps(data: dict, errors: list[str]) -> None:
    apps = data.get("apps")
    if not isinstance(apps, dict) or not apps:
        errors.append(".app.json: `apps` must be a non-empty object keyed by app name")
        return
    for name, app in apps.items():
        app_id = (app or {}).get("id", "")
        if not APP_ID.match(app_id.strip()):
            errors.append(
                f".app.json: apps.{name}.id is {app_id!r}; Codex drops an app "
                "without a valid asdk_app_ id, silently"
            )


def check_paths(relative: str, data: dict, errors: list[str]) -> None:
    base = (ROOT / relative).parent.parent
    interface = data.get("interface", {})
    for key in ("composerIcon", "logo", "logoDark"):
        value = interface.get(key) or (data.get(key) if relative.startswith(".cursor") else None)
        if value and not (base / value).is_file():
            errors.append(f"{relative}: {key} points at missing file {value}")
    for key in ("skills", "apps", "mcpServers"):
        value = data.get(key)
        if isinstance(value, str) and not (base / value).exists():
            errors.append(f"{relative}: {key} points at missing path {value}")


def check_claude_plugin(data: dict, errors: list[str]) -> None:
    for key in LISTING_URLS:
        if not str(data.get(key, "")).startswith("https://"):
            errors.append(f"plugin/.claude-plugin/plugin.json: {key} is missing or not https")

    description = str(data.get("description", ""))
    if not description or len(description) > MAX_DESCRIPTION:
        errors.append(
            f"plugin/.claude-plugin/plugin.json: description must be 1 to {MAX_DESCRIPTION} characters"
        )

    for key in ("homepage", "repository", "license"):
        if not data.get(key):
            errors.append(f"plugin/.claude-plugin/plugin.json: {key} is missing")

    keywords = data.get("keywords")
    if not isinstance(keywords, list) or not keywords or not all(isinstance(k, str) and k for k in keywords):
        errors.append("plugin/.claude-plugin/plugin.json: keywords must be a non-empty list of strings")

    icon = data.get("icon")
    if not icon or not (PLUGIN / icon).is_file():
        errors.append(f"plugin/.claude-plugin/plugin.json: icon points at missing file {icon}")

    skills = data.get("skills")
    if isinstance(skills, str) and not (PLUGIN / skills).is_dir():
        errors.append(f"plugin/.claude-plugin/plugin.json: skills points at missing path {skills}")

    for path in sorted(PLUGIN.rglob("*")):
        if not path.is_file():
            continue

        relative = path.relative_to(ROOT)
        accepted = path.name in ALLOWED_NAMES or path.suffix.lower() in ALLOWED_SUFFIXES

        if path.name in FORBIDDEN_NAMES or not accepted:
            errors.append(f"{relative}: the Claude directory does not accept this file")

        if path.suffix.lower() == ".md" and re.search(r"STACKIN_API_KEY|\$\{", path.read_text()):
            errors.append(f"{relative}: documentation must show YOUR_API_KEY, not a variable")


def main() -> int:
    errors: list[str] = []
    loaded = {name: load(name, errors) for name in MANIFESTS}

    if loaded[".app.json"] is not None:
        check_apps(loaded[".app.json"], errors)

    for name in (".codex-plugin/plugin.json", ".cursor-plugin/plugin.json"):
        if loaded[name] is not None:
            check_paths(name, loaded[name], errors)

    claude = loaded["plugin/.claude-plugin/plugin.json"]
    if claude is not None:
        check_claude_plugin(claude, errors)

    gemini = loaded["gemini-extension.json"]
    if gemini is not None:
        context = gemini.get("contextFileName", "GEMINI.md")
        if not (ROOT / context).is_file():
            errors.append(f"gemini-extension.json: contextFileName {context} is missing")

    versions = {
        name: loaded[name].get("version") for name in VERSIONED if loaded[name] is not None
    }
    if len(set(versions.values())) > 1:
        errors.append(f"versions disagree: {versions}")

    last_file = ROOT / "LAST_VERSION"
    last = parse_version(last_file.read_text()) if last_file.is_file() else None

    if last is not None:
        for name, version in versions.items():
            current = parse_version(str(version or ""))
            if current is None or current < last:
                errors.append(f"{name}: version {version} is older than LAST_VERSION {'.'.join(map(str, last))}")

    for error in errors:
        print(error)
    print(f"{len(MANIFESTS)} manifests, version {sorted(set(versions.values()))}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
