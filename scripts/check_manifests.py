"""Fails when a manifest is malformed in a way its client would ignore silently.

Every client here skips a bad manifest without an error. Codex drops an app
whose `id` is empty with a log warning and nothing else, which is how the
ChatGPT app declaration went missing for two months. This turns those cases
into a red build.
"""

from __future__ import annotations

import json
import pathlib
import os
import re
import subprocess
import sys
import tempfile
import zipfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import build_chatgpt_zip
import sync_versions

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugin"
ALLOWED_SUFFIXES = {".md", ".txt", ".json", ".yaml", ".yml", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico"}
ALLOWED_NAMES = {"LICENSE", "LICENSE.md", "LICENSE.txt", ".gitignore"}
FORBIDDEN_NAMES = {"AGENTS.md", "CLAUDE.md"}
MAX_DESCRIPTION = 120
LIVE_IMAGES = {
    ".claude-plugin/icon.png",
    "assets/composer-icon.png",
    "assets/directory-icon.png",
    "assets/icon.png",
    "assets/logo-dark.png",
    "assets/logo.png",
}
BINARY_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".ico", ".woff", ".woff2", ".ttf", ".otf", ".eot"}
MAX_NAME = 64
SEMVER = re.compile(r"^\d+\.\d+\.\d+(-[0-9A-Za-z.-]+)?(\+[0-9A-Za-z.-]+)?$")
ZIP_MAX_DESCRIPTION = 1024
LISTING_URLS = ("privacyPolicyUrl",)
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
VERSIONED = sync_versions.VERSIONED
RELEASE_BRANCH = "release/"
RELEASE_COMMIT = "chore(release): "


def parse_version(text: str) -> tuple[int, ...] | None:
    match = re.match(r"^(\d+)\.(\d+)\.(\d+)", text.strip())
    return tuple(int(part) for part in match.groups()) if match else None


def releasing() -> bool:
    if os.environ.get("GITHUB_HEAD_REF", "").startswith(RELEASE_BRANCH):
        return True

    subject = subprocess.run(
        ["git", "log", "-1", "--format=%s"],
        cwd=ROOT,
        capture_output=True,
        text=True,
    ).stdout

    return subject.startswith(RELEASE_COMMIT)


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

    for key in ("license",):
        if not data.get(key):
            errors.append(f"plugin/.claude-plugin/plugin.json: {key} is missing")

    keywords = data.get("keywords")
    if not isinstance(keywords, list) or not keywords or not all(isinstance(k, str) and k for k in keywords):
        errors.append("plugin/.claude-plugin/plugin.json: keywords must be a non-empty list of strings")

    if "icon" in data:
        errors.append("plugin/.claude-plugin/plugin.json: icon field is refused, the PNG is picked up without it")

    if not (PLUGIN / ".claude-plugin" / "icon.png").is_file():
        errors.append("plugin/.claude-plugin/icon.png: missing, the directory requires it")

    for path in sorted(PLUGIN.rglob("*")):
        if path.relative_to(PLUGIN).as_posix() in LIVE_IMAGES:
            continue

        if path.suffix.lower() in BINARY_SUFFIXES:
            errors.append(f"{path.relative_to(ROOT)}: images and fonts are refused by the directory's policy")

    skills = data.get("skills")
    if isinstance(skills, str) and not (PLUGIN / skills).is_dir():
        errors.append(f"plugin/.claude-plugin/plugin.json: skills points at missing path {skills}")

    for path in sorted(PLUGIN.rglob("*")):
        relative = path.relative_to(ROOT)

        if path.is_symlink():
            errors.append(f"{relative}: the Claude directory does not accept symlinks")
            continue

        if not path.is_file():
            continue

        accepted = path.name in ALLOWED_NAMES or path.suffix.lower() in ALLOWED_SUFFIXES

        if path.name in FORBIDDEN_NAMES or not accepted:
            errors.append(f"{relative}: the Claude directory does not accept this file")

        if path.suffix.lower() == ".md" and re.search(r"STACKIN_API_KEY|\$\{", path.read_text()):
            errors.append(f"{relative}: documentation must show YOUR_API_KEY, not a variable")


def check_chatgpt_zip(errors: list[str]) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        try:
            output = build_chatgpt_zip.build(pathlib.Path(tmp) / "stackin-chatgpt-plugin.zip")
        except OSError as error:
            errors.append(f"chatgpt zip: build failed ({error})")
            return

        with zipfile.ZipFile(output) as archive:
            names = set(archive.namelist())
            manifest = json.loads(archive.read(".codex-plugin/plugin.json"))
            mcp = json.loads(archive.read(".mcp.json")) if ".mcp.json" in names else None

    if "apps" in manifest:
        errors.append("chatgpt zip: manifest must not declare `apps`")

    if ".app.json" in names:
        errors.append("chatgpt zip: .app.json must not be inside the ZIP")

    name = str(manifest.get("name", ""))
    if not re.match(r"^[a-z0-9][a-z0-9-]*$", name) or len(name) > MAX_NAME:
        errors.append(f"chatgpt zip: name {name!r} must be lowercase kebab-case up to {MAX_NAME} characters")

    if not SEMVER.match(str(manifest.get("version", ""))):
        errors.append(f"chatgpt zip: version {manifest.get('version')!r} is not semver")

    description = str(manifest.get("description", ""))
    if not description or len(description) > ZIP_MAX_DESCRIPTION:
        errors.append(f"chatgpt zip: description must be 1 to {ZIP_MAX_DESCRIPTION} characters")

    interface = manifest.get("interface", {})
    for key in ("composerIcon", "logo", "logoDark"):
        value = interface.get(key)

        if value and value.removeprefix("./") not in names:
            errors.append(f"chatgpt zip: {key} {value} is not inside the ZIP")

    if not str(interface.get("supportURL", "")).startswith("https://"):
        errors.append("chatgpt zip: interface.supportURL is missing or not https")

    mcp_path = manifest.get("mcpServers")
    if not isinstance(mcp_path, str) or mcp_path.removeprefix("./") not in names:
        errors.append(f"chatgpt zip: mcpServers {mcp_path!r} is not inside the ZIP")

    skills = str(manifest.get("skills", "")).removeprefix("./")
    if not skills or not any(item.startswith(skills) for item in names):
        errors.append(f"chatgpt zip: skills {manifest.get('skills')!r} has no files inside the ZIP")

    server = ((mcp or {}).get("mcpServers") or {}).get("stackin") or {}
    if not str(server.get("url", "")).startswith("https://") or "extensions" in server:
        errors.append("chatgpt zip: .mcp.json needs an https url and no auth extension")

    cases = (((manifest.get("extensions") or {}).get("com.openai") or {}).get("review") or {}).get("test_cases") or {}
    positive = cases.get("positive") or []
    negative = cases.get("negative") or []

    if len(positive) != 5 or len(negative) != 3:
        errors.append("chatgpt zip: review test_cases need 5 positive and 3 negative cases")

    for case in positive:
        if set(case) != {"description", "prompt", "tools_triggered", "expected_behavior"} or not isinstance(
            case.get("tools_triggered"), str
        ):
            errors.append(f"chatgpt zip: malformed positive test case {case.get('prompt')!r}")

    for case in negative:
        if set(case) != {"description", "prompt"}:
            errors.append(f"chatgpt zip: malformed negative test case {case.get('prompt')!r}")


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

    last = sync_versions.last_version()

    if not releasing() and set(versions.values()) != {last}:
        errors.append(
            f"manifest versions {sorted(set(versions.values()))} differ from LAST_VERSION {last}; "
            "run python3 scripts/sync_versions.py"
        )

    check_chatgpt_zip(errors)

    for error in errors:
        print(error)
    print(f"{len(MANIFESTS)} manifests, version {sorted(set(versions.values()))}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
