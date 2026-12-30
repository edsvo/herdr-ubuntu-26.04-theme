#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Generate the README preview SVGs from the Herdr theme files."""

from __future__ import annotations

import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THEMES = {
    "dark": ROOT / "themes" / "ubuntu-26.04-dark.json",
    "light": ROOT / "themes" / "ubuntu-26.04-light.json",
}
OUT_DIR = ROOT / "assets"

UI_SWATCHES = [
    ("background", "background"),
    ("surface", "surface"),
    ("chrome", "chrome"),
    ("popover", "popover"),
    ("raised", "raised"),
    ("accent", "accent"),
    ("selection", "selection"),
    ("muted", "muted"),
    ("working", "working"),
    ("blocked", "blocked"),
    ("done", "done"),
]


def box(x: float, y: float, w: float, h: float, fill: str, r: float = 0, stroke: str = "none") -> str:
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="1"/>'
    )


def text(x: float, y: float, content: str, fill: str, size: int = 14, weight: str = "400", anchor: str = "start") -> str:
    return (
        f'<text x="{x}" y="{y}" fill="{fill}" font-family="Inter, Cantarell, Ubuntu, sans-serif" '
        f'font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(content)}</text>'
    )


def mono(x: float, y: float, content: str, fill: str, size: int = 11, anchor: str = "start") -> str:
    return (
        f'<text x="{x}" y="{y}" fill="{fill}" font-family="JetBrains Mono, Ubuntu Mono, monospace" '
        f'font-size="{size}" text-anchor="{anchor}">{escape(content)}</text>'
    )


def render(kind: str) -> str:
    theme = json.loads(THEMES[kind].read_text(encoding="utf-8"))
    c = theme["colors"]
    ansi = theme["ansi"]
    title = f"Ubuntu 26.04  /  Ptyxis {kind.title()}"
    parts: list[str] = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="570" viewBox="0 0 1200 570" role="img" '
        f'aria-label="{escape(title)} Herdr theme preview">',
        box(0, 0, 1200, 570, c["chrome"]),
        box(28, 28, 1144, 514, c["background"], 16, c["border"]),
        text(60, 78, title, c["foreground"], 24, "600"),
        text(1140, 78, "Herdr theme", c["muted"], 14, "500", "end"),
        box(60, 98, 1080, 1, c["border"]),
        text(60, 138, "ANSI", c["muted"], 12, "600"),
    ]

    for i, color in enumerate(ansi):
        x = 60 + i * 66.5
        parts.append(box(x, 154, 54, 54, color, 8, c["border"]))
        parts.append(mono(x + 27, 231, str(i), c["dim"], 11, "middle"))

    parts.append(text(60, 276, "Interface tokens", c["muted"], 12, "600"))
    for i, (label, token) in enumerate(UI_SWATCHES):
        col = i % 6
        row = i // 6
        x = 60 + col * 178
        y = 294 + row * 78
        parts.append(box(x, y, 156, 36, c[token], 8, c["border"]))
        parts.append(text(x, y + 55, label, c["foreground"], 12, "500"))
        parts.append(mono(x + 156, y + 55, c[token], c["dim"], 10, "end"))

    sample_y = 486
    parts.append(box(60, sample_y - 22, 1080, 48, c["surface"], 8, c["border"]))
    parts.append(mono(78, sample_y + 7, "user@ubuntu:~$ echo $TERM   # Ubuntu 26.04 / Ptyxis palette", c["terminal_foreground"], 13))
    parts.append(box(922, sample_y - 8, 10, 20, c.get("cursor", theme["cursor"]), 2))
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def main() -> None:
    OUT_DIR.mkdir(exist_ok=True)
    for kind in THEMES:
        out = OUT_DIR / f"preview-{kind}.svg"
        out.write_text(render(kind), encoding="utf-8")
        print(out.relative_to(ROOT))


if __name__ == "__main__":
    main()
