"""Build the README screens of Stackin inside Claude, ChatGPT and Gemini.

Writes assets/screens/<client>.svg and mocks/<client>.html. Standard library only.
"""

from __future__ import annotations

import html
import pathlib
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
SVG_DIR = ROOT / "assets" / "screens"
HTML_DIR = ROOT / "mocks"

WIDTH = 1200
HEIGHT = 760
SIDEBAR = 260
ACCENT = "#16a34a"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
SERIF = "Georgia, 'Times New Roman', serif"

ICONS = {
    "square-pen": '<path d="M12 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"/><path d="M18.4 2.6a2.1 2.1 0 0 1 3 3L12 15l-4 1 1-4Z"/>',
    "search": '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
    "folder-open": '<path d="m6 14 1.5-2.9A2 2 0 0 1 9.2 10H20a2 2 0 0 1 1.9 2.5l-1.5 6A2 2 0 0 1 18.5 20H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h3.9a2 2 0 0 1 1.7.9l.8 1.2a2 2 0 0 0 1.7.9H18a2 2 0 0 1 2 2v2"/>',
    "layout-grid": '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/>',
    "plug": '<path d="M12 22v-5"/><path d="M9 8V2"/><path d="M15 8V2"/><path d="M18 8v5a4 4 0 0 1-4 4h-4a4 4 0 0 1-4-4V8Z"/>',
    "book-open": '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
    "image": '<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-3.1-3.1a2 2 0 0 0-2.8 0L6 21"/>',
    "calendar-clock": '<path d="M21 7.5V6a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h3.5"/><path d="M16 2v4"/><path d="M8 2v4"/><path d="M3 10h5"/><circle cx="16" cy="16" r="6"/><path d="M16 14v2l1 1"/>',
    "sliders": '<path d="M21 4h-7"/><path d="M10 4H3"/><path d="M21 12h-9"/><path d="M8 12H3"/><path d="M21 20h-5"/><path d="M12 20H3"/><path d="M14 2v4"/><path d="M8 10v4"/><path d="M16 18v4"/>',
    "ellipsis": '<circle cx="12" cy="12" r="1"/><circle cx="19" cy="12" r="1"/><circle cx="5" cy="12" r="1"/>',
    "panel-left": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M9 3v18"/>',
    "plus": '<path d="M5 12h14"/><path d="M12 5v14"/>',
    "arrow-up": '<path d="m5 12 7-7 7 7"/><path d="M12 19V5"/>',
    "chevron-down": '<path d="m6 9 6 6 6-6"/>',
    "mic": '<path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><path d="M12 19v3"/>',
    "file-text": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M16 13H8"/><path d="M16 17H8"/><path d="M10 9H8"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "download": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m7 10 5 5 5-5"/><path d="M12 15V3"/>',
    "wrench": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9Z"/>',
}

CONVERSATION = {
    "ask": "Issue a new invoice with the same data as the last one that succeeded",
    "tool_list": "list_invoices",
    "confirm": "I'll prepare the NFS-e with the same data as the last invoice. Confirm the details below?",
    "card_title": "Invoice data",
    "edit": "Edit",
    "fields": [
        ("Type", "NFS-e"),
        ("Client", "Empresa Exemplo Ltda"),
        ("Tax id", "00.000.000/0001-00"),
        ("Service", "Software development"),
        ("Amount", "R$ 5,000.00"),
        ("Environment", "Production"),
    ],
    "approve": "Yes, go ahead",
    "tool_issue": "issue_invoice",
    "issued": "The invoice was issued.",
    "success_title": "NFS-e issued",
    "success_body": "The tax authority authorized the document.",
    "file_name": "DANFSe-000081.pdf",
    "file_meta": "PDF · 248 KB",
    "connected": "Stackin connected",
    "user_name": "Example user",
    "avatar": "EU",
}

HISTORY = ["Issue an NFS-e with Stackin", "List the latest invoices", "Cancel an invoice", "Get the invoice PDF"]

CLIENTS = {
    "chatgpt": {
        "name": "ChatGPT",
        "font": SANS,
        "colors": {"canvas": "#090b0a", "sidebar": "#0c0e0d", "card": "#151817", "line": "#282c29", "ink": "#f5f5f5", "muted": "#a3a3a3"},
        "nav": [("square-pen", "New chat"), ("search", "Search chats"), ("book-open", "Library"), ("folder-open", "Projects"), ("plug", "Plugins")],
        "section": "Today",
        "history": HISTORY,
        "plan": "Plus",
        "placeholder": "Send a message...",
        "model": "GPT-5.2",
        "mic": True,
    },
    "claude": {
        "name": "Claude",
        "font": SERIF,
        "colors": {"canvas": "#262624", "sidebar": "#1f1e1d", "card": "#30302e", "line": "#3d3d3a", "ink": "#faf9f5", "muted": "#b0aea5"},
        "nav": [("square-pen", "New chat"), ("search", "Search"), ("folder-open", "Projects"), ("layout-grid", "Artifacts"), ("plug", "Plugins")],
        "section": "Recents",
        "history": HISTORY,
        "plan": "Pro",
        "placeholder": "How can I help you today?",
        "model": "Claude Sonnet",
        "mic": False,
    },
    "gemini": {
        "name": "Gemini",
        "font": SANS,
        "colors": {"canvas": "#131314", "sidebar": "#1e1f20", "card": "#1e1f20", "line": "#37393b", "ink": "#e3e3e3", "muted": "#9aa0a6"},
        "nav": [("square-pen", "New chat"), ("layout-grid", "Library"), ("image", "Images"), ("calendar-clock", "Scheduled"), ("sliders", "Customize"), ("ellipsis", "More")],
        "section": "All",
        "history": ["Issue NFS-e with Stackin", "List latest invoices", "Cancel invoice", "Generate invoice PDF"],
        "plan": "Pro",
        "placeholder": "Ask Gemini",
        "model": "Pro",
        "mic": False,
    },
}


def text_width(text: str, size: float, mono: bool = False) -> float:
    """Conservative width estimate: wider than any common system font renders it."""
    if mono:
        return len(text) * size * 0.62

    total = 0.0

    for char in text:
        if char in "il.,:;'|!·":
            total += 0.32
        elif char in "mwMW@":
            total += 0.92
        elif char.isupper() or char.isdigit():
            total += 0.70
        else:
            total += 0.58

    return total * size


def wrap(text: str, size: float, limit: float) -> list[str]:
    lines: list[str] = []
    current = ""

    for word in text.split():
        candidate = f"{current} {word}".strip()

        if text_width(candidate, size) <= limit:
            current = candidate
        else:
            lines.append(current)
            current = word

    lines.append(current)

    return lines


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def icon(name: str, x: float, y: float, size: float, color: str, width: float = 2) -> str:
    scale = size / 24

    return (
        f'<g transform="translate({x:.1f} {y:.1f}) scale({scale:.4f})" fill="none" stroke="{color}" '
        f'stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</g>'
    )


def label(x: float, y: float, value: str, size: float, color: str, weight: int = 400, anchor: str = "start", mono: bool = False) -> str:
    family = ' font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"' if mono else ""

    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" font-weight="{weight}" '
        f'text-anchor="{anchor}"{family}>{esc(value)}</text>'
    )


def tool_chip(x: float, y: float, name: str, c: dict) -> tuple[str, float]:
    caption = f"Stackin · {name}"
    width = 30 + text_width(caption, 11.5, mono=True) + 12
    parts = [
        f'<rect x="{x}" y="{y}" width="{width:.1f}" height="24" rx="12" fill="{c["card"]}" stroke="{c["line"]}"/>',
        icon("wrench", x + 9, y + 5, 14, c["muted"]),
        label(x + 30, y + 16, caption, 11.5, c["muted"], mono=True),
    ]

    return "".join(parts), 24


def sidebar(cfg: dict) -> str:
    c = cfg["colors"]
    parts = [
        f'<rect x="0" y="0" width="{SIDEBAR}" height="{HEIGHT}" fill="{c["sidebar"]}"/>',
        f'<line x1="{SIDEBAR - 0.5}" y1="0" x2="{SIDEBAR - 0.5}" y2="{HEIGHT}" stroke="{c["line"]}"/>',
        f'<circle cx="34" cy="34" r="9" fill="none" stroke="{c["ink"]}" stroke-width="2"/>',
        label(54, 39, cfg["name"], 15, c["ink"], 600),
        icon("panel-left", 226, 27, 14, c["muted"]),
    ]
    y = 68

    for name, text in cfg["nav"]:
        parts.append(icon(name, 32, y + 8, 15, c["ink"]))
        parts.append(label(56, y + 20, text, 14, c["ink"]))
        y += 34

    parts.append(label(32, y + 26, cfg["section"], 12, c["muted"]))
    y += 40

    for index, text in enumerate(cfg["history"]):

        if index == 0:
            parts.append(f'<rect x="16" y="{y}" width="{SIDEBAR - 32}" height="32" rx="6" fill="#ffffff" fill-opacity="0.06"/>')

        parts.append(label(28, y + 21, text, 13, c["ink"] if index == 0 else c["muted"]))
        y += 34

    parts.append(f'<circle cx="39" cy="{HEIGHT - 40}" r="16" fill="{ACCENT}"/>')
    parts.append(label(39, HEIGHT - 36, CONVERSATION["avatar"], 11, "#ffffff", 700, "middle"))
    parts.append(label(64, HEIGHT - 44, CONVERSATION["user_name"], 13.5, c["ink"]))
    parts.append(label(64, HEIGHT - 27, cfg["plan"], 12, c["muted"]))

    return "".join(parts)


def thread(cfg: dict) -> str:
    c = cfg["colors"]
    left = SIDEBAR + 28
    right = WIDTH - 28
    content_left = left + 34
    content_width = right - content_left
    parts: list[str] = []
    y = 78.0

    def user_bubble(text: str) -> None:
        nonlocal y
        lines = wrap(text, 14, (right - left) * 0.6)
        width = max(text_width(line, 14) for line in lines) + 32
        height = 20 * len(lines) + 20
        x = right - width
        parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{width:.1f}" height="{height}" rx="14" fill="#ffffff" fill-opacity="0.08"/>')

        for index, line in enumerate(lines):
            parts.append(label(x + 16, y + 25 + index * 20, line, 14, c["ink"]))

        y += height + 16

    def bot_text(text: str) -> None:
        nonlocal y
        lines = wrap(text, 14, content_width)

        for index, line in enumerate(lines):
            parts.append(label(content_left, y + 15 + index * 21, line, 14, c["ink"]))

        y += 21 * len(lines) + 10

    def bot_mark() -> None:
        parts.append(f'<circle cx="{left + 11}" cy="{y + 12}" r="10" fill="none" stroke="{c["muted"]}" stroke-width="2"/>')

    def chip(name: str) -> None:
        nonlocal y
        markup, height = tool_chip(content_left, y, name, c)
        parts.append(markup)
        y += height + 10

    user_bubble(CONVERSATION["ask"])

    bot_mark()
    chip(CONVERSATION["tool_list"])
    bot_text(CONVERSATION["confirm"])

    rows = CONVERSATION["fields"]
    card_height = 38 + 8 + 24 * len(rows) + 8
    card_width = min(content_width, 520)
    parts.append(f'<rect x="{content_left}" y="{y:.1f}" width="{card_width}" height="{card_height}" rx="10" fill="{c["card"]}" stroke="{c["line"]}"/>')
    parts.append(icon("file-text", content_left + 16, y + 12, 15, c["muted"]))
    parts.append(label(content_left + 40, y + 24, CONVERSATION["card_title"], 14, c["ink"], 600))
    edit_width = text_width(CONVERSATION["edit"], 11.5) + 20
    edit_x = content_left + card_width - 16 - edit_width
    parts.append(f'<rect x="{edit_x:.1f}" y="{y + 9:.1f}" width="{edit_width:.1f}" height="20" rx="10" fill="none" stroke="{c["line"]}"/>')
    parts.append(label(edit_x + edit_width / 2, y + 23, CONVERSATION["edit"], 11.5, c["muted"], anchor="middle"))
    parts.append(f'<line x1="{content_left}" y1="{y + 38:.1f}" x2="{content_left + card_width}" y2="{y + 38:.1f}" stroke="{c["line"]}"/>')
    row_y = y + 46

    for name, value in rows:
        parts.append(label(content_left + 16, row_y + 17, name, 14, c["muted"]))
        parts.append(label(content_left + 144, row_y + 17, value, 14, c["ink"]))
        row_y += 24

    y += card_height + 16

    user_bubble(CONVERSATION["approve"])

    bot_mark()
    chip(CONVERSATION["tool_issue"])
    bot_text(CONVERSATION["issued"])

    parts.append(f'<rect x="{content_left}" y="{y:.1f}" width="{card_width}" height="60" rx="10" fill="{c["card"]}" stroke="{ACCENT}" stroke-opacity="0.45"/>')
    parts.append(f'<rect x="{content_left + 16}" y="{y + 16:.1f}" width="28" height="28" rx="8" fill="{ACCENT}"/>')
    parts.append(icon("check", content_left + 23, y + 23, 14, "#ffffff", 2.5))
    parts.append(label(content_left + 56, y + 27, CONVERSATION["success_title"], 14, c["ink"], 600))
    parts.append(label(content_left + 56, y + 45, CONVERSATION["success_body"], 12.5, c["muted"]))
    y += 68

    parts.append(f'<rect x="{content_left}" y="{y:.1f}" width="{card_width}" height="50" rx="10" fill="{c["card"]}" stroke="{c["line"]}"/>')
    parts.append(f'<rect x="{content_left + 16}" y="{y + 10:.1f}" width="30" height="30" rx="6" fill="#b91c1c"/>')
    parts.append(label(content_left + 31, y + 28, "PDF", 9, "#ffffff", 700, "middle"))
    parts.append(label(content_left + 58, y + 22, CONVERSATION["file_name"], 14, c["ink"]))
    parts.append(label(content_left + 58, y + 39, CONVERSATION["file_meta"], 11.5, c["muted"]))
    parts.append(icon("download", content_left + card_width - 34, y + 16, 16, c["muted"]))
    y += 50

    if y > HEIGHT - 84:
        raise SystemExit(f"{cfg['name']}: thread ends at {y:.0f}, past the composer")

    return "".join(parts)


def panel(cfg: dict) -> str:
    c = cfg["colors"]
    left = SIDEBAR
    parts = [
        label(left + 28, 36, f"{cfg['name']} › With Stackin", 13, c["muted"]),
        f'<line x1="{left}" y1="58.5" x2="{WIDTH}" y2="58.5" stroke="{c["line"]}"/>',
    ]
    pill_width = text_width(CONVERSATION["connected"], 12) + 34
    pill_x = WIDTH - 28 - pill_width
    parts.append(f'<rect x="{pill_x:.1f}" y="17" width="{pill_width:.1f}" height="24" rx="12" fill="none" stroke="{ACCENT}" stroke-opacity="0.4"/>')
    parts.append(f'<circle cx="{pill_x + 14:.1f}" cy="29" r="3.5" fill="{ACCENT}"/>')
    parts.append(label(pill_x + 24, 33, CONVERSATION["connected"], 12, ACCENT))

    parts.append(thread(cfg))

    top = HEIGHT - 72
    composer_left = left + 28
    composer_right = WIDTH - 28
    parts.append(f'<rect x="{composer_left}" y="{top}" width="{composer_right - composer_left}" height="48" rx="24" fill="none" stroke="{c["line"]}"/>')
    parts.append(icon("plus", composer_left + 16, top + 15, 18, c["muted"]))
    parts.append(label(composer_left + 46, top + 29, cfg["placeholder"], 14, c["muted"]))
    x = composer_right - 12 - 30
    parts.append(f'<circle cx="{x + 15}" cy="{top + 24}" r="15" fill="#ffffff" fill-opacity="0.14"/>')
    parts.append(icon("arrow-up", x + 7, top + 16, 16, c["ink"]))

    if cfg["mic"]:
        x -= 28
        parts.append(icon("mic", x, top + 15, 17, c["muted"]))

    model_width = text_width(cfg["model"], 12.5)
    x -= 26
    parts.append(icon("chevron-down", x + 4, top + 18, 13, c["muted"]))
    parts.append(label(x, top + 29, cfg["model"], 12.5, c["muted"], anchor="end"))

    if composer_left + 46 + text_width(cfg["placeholder"], 14) > x - model_width - 12:
        raise SystemExit(f"{cfg['name']}: composer text overlaps the model label")

    return "".join(parts)


def build_svg(key: str, cfg: dict) -> str:
    c = cfg["colors"]
    title = f"Stackin in {cfg['name']}: issuing an NFS-e from the chat (invented data)"

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}" '
        f'role="img" aria-labelledby="t-{key}" font-family="{esc(cfg["font"])}">'
        f'<title id="t-{key}">{esc(title)}</title>'
        f'<defs><clipPath id="frame-{key}"><rect width="{WIDTH}" height="{HEIGHT}" rx="12"/></clipPath></defs>'
        f'<g clip-path="url(#frame-{key})">'
        f'<rect width="{WIDTH}" height="{HEIGHT}" fill="{c["canvas"]}"/>'
        f"{sidebar(cfg)}{panel(cfg)}</g>"
        f'<rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{HEIGHT - 1}" rx="12" fill="none" stroke="{c["line"]}"/>'
        "</svg>\n"
    )


def svg_icon(name: str, size: int = 15) -> str:
    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'
    )


def build_html(key: str, cfg: dict) -> str:
    c = cfg["colors"]
    t = CONVERSATION
    nav = "".join(f"<li>{svg_icon(name)}{esc(text)}</li>" for name, text in cfg["nav"])
    history = "".join(
        f'<li class="{"active" if index == 0 else ""}">{esc(text)}</li>' for index, text in enumerate(cfg["history"])
    )
    rows = "".join(f"<dt>{esc(name)}</dt><dd>{esc(value)}</dd>" for name, value in t["fields"])
    mic = svg_icon("mic") if cfg["mic"] else ""

    def chip(name: str) -> str:
        return f'<p class="tool">{svg_icon("wrench", 13)}<code>Stackin · {esc(name)}</code></p>'

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Stackin in {esc(cfg["name"])} — mock (invented data)</title>
<style>
:root {{ --canvas: {c["canvas"]}; --sidebar: {c["sidebar"]}; --card: {c["card"]}; --line: {c["line"]}; --ink: {c["ink"]}; --muted: {c["muted"]}; --accent: {ACCENT}; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; padding: 24px; background: #000; font-family: {cfg["font"]}; }}
.app {{ display: grid; grid-template-columns: {SIDEBAR}px minmax(0, 1fr); max-width: {WIDTH}px; min-height: {HEIGHT}px; margin: 0 auto; border: 1px solid var(--line); border-radius: 12px; overflow: hidden; background: var(--canvas); color: var(--ink); font-size: 14px; }}
aside {{ display: flex; flex-direction: column; gap: 4px; padding: 16px; background: var(--sidebar); border-right: 1px solid var(--line); }}
.head {{ display: flex; align-items: center; gap: 8px; padding: 4px 8px 16px; color: var(--muted); }}
.mark {{ width: 20px; height: 20px; border: 2px solid var(--ink); border-radius: 50%; }}
.head strong {{ flex: 1; color: var(--ink); }}
ul {{ list-style: none; margin: 0; padding: 0; }}
nav li {{ display: flex; align-items: center; gap: 8px; padding: 7px 8px; }}
.label {{ padding: 16px 8px 4px; font-size: 12px; color: var(--muted); }}
.history li {{ padding: 7px 8px; border-radius: 6px; color: var(--muted); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
.history li.active {{ background: rgba(255, 255, 255, 0.06); color: var(--ink); }}
.user {{ display: flex; align-items: center; gap: 8px; margin-top: auto; padding-top: 16px; }}
.avatar {{ display: inline-flex; align-items: center; justify-content: center; width: 30px; height: 30px; border-radius: 50%; background: var(--accent); color: #fff; font-size: 11px; font-weight: 700; }}
.user small {{ display: block; color: var(--muted); }}
main {{ display: flex; flex-direction: column; min-width: 0; }}
header {{ display: flex; justify-content: space-between; align-items: center; padding: 16px 24px; border-bottom: 1px solid var(--line); color: var(--muted); font-size: 13px; }}
.connected {{ display: inline-flex; align-items: center; gap: 6px; padding: 3px 8px; border: 1px solid rgba(22, 163, 74, 0.4); border-radius: 999px; color: var(--accent); font-size: 12px; }}
.connected::before {{ content: ""; width: 6px; height: 6px; border-radius: 50%; background: var(--accent); }}
.thread {{ flex: 1; display: flex; flex-direction: column; gap: 16px; padding: 24px; }}
.ask {{ align-self: flex-end; max-width: 60%; margin: 0; padding: 8px 16px; border-radius: 14px; background: rgba(255, 255, 255, 0.08); line-height: 1.5; }}
.bot {{ display: flex; gap: 12px; }}
.bot-mark {{ width: 22px; height: 22px; flex-shrink: 0; border: 2px solid var(--muted); border-radius: 50%; }}
.bot > div {{ flex: 1; max-width: 520px; }}
.bot p {{ margin: 0 0 10px; line-height: 1.55; }}
.tool {{ display: inline-flex; align-items: center; gap: 6px; padding: 3px 12px; border: 1px solid var(--line); border-radius: 999px; background: var(--card); color: var(--muted); font-size: 12px; }}
.card, .success, .file {{ border: 1px solid var(--line); border-radius: 10px; background: var(--card); }}
.card-head {{ display: flex; align-items: center; gap: 8px; padding: 8px 16px; border-bottom: 1px solid var(--line); color: var(--muted); }}
.card-head strong {{ flex: 1; color: var(--ink); }}
.card-head span {{ padding: 2px 8px; border: 1px solid var(--line); border-radius: 999px; font-size: 12px; }}
dl {{ display: grid; grid-template-columns: 120px minmax(0, 1fr); gap: 8px; margin: 0; padding: 12px 16px; }}
dt {{ color: var(--muted); }}
dd {{ margin: 0; }}
.success {{ display: flex; align-items: center; gap: 12px; margin-bottom: 10px; padding: 16px; border-color: rgba(22, 163, 74, 0.45); }}
.check {{ display: inline-flex; align-items: center; justify-content: center; width: 28px; height: 28px; border-radius: 8px; background: var(--accent); color: #fff; }}
.success small, .file small {{ display: block; color: var(--muted); }}
.file {{ display: flex; align-items: center; gap: 12px; margin-top: 8px; padding: 10px 16px; }}
.pdf {{ display: inline-flex; align-items: center; justify-content: center; width: 30px; height: 30px; border-radius: 6px; background: #b91c1c; color: #fff; font-size: 9px; font-weight: 700; }}
.file > svg {{ margin-left: auto; color: var(--muted); }}
.composer {{ display: flex; align-items: center; gap: 10px; margin: 0 24px 24px; padding: 10px 16px; border: 1px solid var(--line); border-radius: 999px; color: var(--muted); }}
.composer .field {{ flex: 1; }}
.send {{ display: inline-flex; align-items: center; justify-content: center; width: 30px; height: 30px; border-radius: 50%; background: rgba(255, 255, 255, 0.14); color: var(--ink); }}
@media (max-width: 760px) {{ .app {{ grid-template-columns: minmax(0, 1fr); }} aside {{ display: none; }} }}
</style>
</head>
<body>
<div class="app" role="img" aria-label="Stackin in {esc(cfg["name"])}: issuing an NFS-e from the chat (invented data)">
<aside>
<div class="head"><span class="mark"></span><strong>{esc(cfg["name"])}</strong>{svg_icon("panel-left", 14)}</div>
<nav><ul>{nav}</ul></nav>
<span class="label">{esc(cfg["section"])}</span>
<ul class="history">{history}</ul>
<div class="user"><span class="avatar">{esc(t["avatar"])}</span><span>{esc(t["user_name"])}<small>{esc(cfg["plan"])}</small></span></div>
</aside>
<main>
<header><span>{esc(cfg["name"])} › With Stackin</span><span class="connected">{esc(t["connected"])}</span></header>
<div class="thread">
<p class="ask">{esc(t["ask"])}</p>
<div class="bot"><span class="bot-mark"></span><div>
{chip(t["tool_list"])}
<p>{esc(t["confirm"])}</p>
<div class="card"><div class="card-head">{svg_icon("file-text")}<strong>{esc(t["card_title"])}</strong><span>{esc(t["edit"])}</span></div><dl>{rows}</dl></div>
</div></div>
<p class="ask">{esc(t["approve"])}</p>
<div class="bot"><span class="bot-mark"></span><div>
{chip(t["tool_issue"])}
<p>{esc(t["issued"])}</p>
<div class="success"><span class="check">{svg_icon("check", 14)}</span><span><strong>{esc(t["success_title"])}</strong><small>{esc(t["success_body"])}</small></span></div>
<div class="file"><span class="pdf">PDF</span><span>{esc(t["file_name"])}<small>{esc(t["file_meta"])}</small></span>{svg_icon("download", 16)}</div>
</div></div>
</div>
<div class="composer">{svg_icon("plus", 16)}<span class="field">{esc(cfg["placeholder"])}</span><span>{esc(cfg["model"])}</span>{mic}<span class="send">{svg_icon("arrow-up", 14)}</span></div>
</main>
</div>
</body>
</html>
"""


def check_svg(path: pathlib.Path) -> None:
    raw = path.read_text(encoding="utf-8")
    ET.fromstring(raw)

    for banned in ("<script", "foreignObject", "href=", "<image", "@import", "url(http"):

        if banned in raw:
            raise SystemExit(f"{path.name}: contains {banned}")

    if len(raw.encode()) > 60_000:
        raise SystemExit(f"{path.name}: {len(raw.encode())} bytes, over 60 KB")


def main() -> None:
    SVG_DIR.mkdir(parents=True, exist_ok=True)

    for key, cfg in CLIENTS.items():
        svg_path = SVG_DIR / f"{key}.svg"
        svg_path.write_text(build_svg(key, cfg), encoding="utf-8")
        check_svg(svg_path)
        (HTML_DIR / f"{key}.html").write_text(build_html(key, cfg), encoding="utf-8")
        print(f"{svg_path.relative_to(ROOT)} {svg_path.stat().st_size} bytes")


if __name__ == "__main__":
    main()
