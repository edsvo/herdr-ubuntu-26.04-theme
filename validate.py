#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Validate the Herdr themes against Canonical's Ubuntu 26.04 Ptyxis palette."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PALETTE_PATH = ROOT / "reference" / "Ubuntu.palette"
THEME_PATHS = {
    "Dark": ROOT / "themes" / "ubuntu-26.04-dark.json",
    "Light": ROOT / "themes" / "ubuntu-26.04-light.json",
}

HEX6 = re.compile(r"^#[0-9a-fA-F]{6}$")
HEX8 = re.compile(r"^#[0-9a-fA-F]{8}$")
PALETTE_KEY = re.compile(r"^(Background|Foreground|Cursor|Color(?:[0-9]|1[0-5]))$")

TOP_LEVEL_KEYS = {"background", "foreground", "selection", "cursor", "ansi", "colors"}
REQUIRED_TOP_LEVEL_KEYS = {"background", "foreground", "selection", "ansi"}
TOKENS = {
    "accent",
    "accent_foreground",
    "background",
    "blocked",
    "border",
    "canvas",
    "chrome",
    "cursor",
    "dim",
    "done",
    "foreground",
    "hover",
    "idle",
    "input",
    "muted",
    "popover",
    "raised",
    "ring",
    "selected",
    "selection",
    "solid",
    "solid_foreground",
    "surface",
    "terminal_foreground",
    "unknown",
    "working",
    *(f"ansi{i}" for i in range(16)),
}


def fail(message: str) -> None:
    print(f"validate: {message}", file=sys.stderr)
    raise SystemExit(1)


def no_duplicate_keys(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result: dict[str, object] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def load_json(path: Path) -> dict[str, object]:
    try:
        return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=no_duplicate_keys)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        fail(f"{path.relative_to(ROOT)}: {exc}")


def parse_palette(path: Path) -> dict[str, dict[str, str]]:
    if not path.is_file():
        fail(f"missing reference palette: {path.relative_to(ROOT)}")
    sections: dict[str, dict[str, str]] = {}
    current: dict[str, str] | None = None
    for lineno, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("[") and line.endswith("]"):
            name = line[1:-1]
            current = sections.setdefault(name, {})
            continue
        if current is None or "=" not in line:
            fail(f"{path.relative_to(ROOT)}:{lineno}: malformed line")
        key, value = (part.strip() for part in line.split("=", 1))
        if not PALETTE_KEY.match(key):
            continue
        if not HEX6.match(value):
            fail(f"{path.relative_to(ROOT)}:{lineno}: invalid color for {key}: {value}")
        current[key] = value.upper()

    for section in ("Light", "Dark"):
        if section not in sections:
            fail(f"reference palette is missing [{section}]")
        required = {"Background", "Foreground", "Cursor", *(f"Color{i}" for i in range(16))}
        missing = sorted(required - sections[section].keys())
        if missing:
            fail(f"reference palette [{section}] is missing: {', '.join(missing)}")
    return sections


def check_color(value: object, where: str, allow_alpha: bool = False) -> str:
    if not isinstance(value, str):
        fail(f"{where}: expected a color string")
    if HEX6.match(value) or (allow_alpha and HEX8.match(value)):
        return value
    expected = "#rrggbb or #rrggbbaa" if allow_alpha else "#rrggbb"
    fail(f"{where}: {value!r} is not {expected}")


def validate_theme(kind: str, path: Path, palette: dict[str, str]) -> None:
    rel = path.relative_to(ROOT)
    if not path.is_file():
        fail(f"missing theme file: {rel}")
    data = load_json(path)
    if not isinstance(data, dict):
        fail(f"{rel}: top level must be an object")

    unknown_top = sorted(set(data) - TOP_LEVEL_KEYS)
    if unknown_top:
        fail(f"{rel}: unexpected top-level keys: {', '.join(unknown_top)}")
    missing_top = sorted(REQUIRED_TOP_LEVEL_KEYS - set(data))
    if missing_top:
        fail(f"{rel}: missing required keys: {', '.join(missing_top)}")

    for field in ("background", "foreground", "selection", "cursor"):
        if field in data:
            check_color(data[field], f"{rel}: {field}")

    ansi = data["ansi"]
    if not isinstance(ansi, list) or len(ansi) != 16:
        fail(f"{rel}: ansi must be an array of exactly 16 colors")
    for index, value in enumerate(ansi):
        check_color(value, f"{rel}: ansi[{index}]")

    colors = data.get("colors")
    if colors is not None:
        if not isinstance(colors, dict):
            fail(f"{rel}: colors must be an object")
        unknown_colors = sorted(set(colors) - TOKENS)
        if unknown_colors:
            fail(f"{rel}: unknown color tokens: {', '.join(unknown_colors)}")
        for token, value in colors.items():
            check_color(value, f"{rel}: colors.{token}", allow_alpha=True)

        for field in ("background", "foreground", "selection"):
            if field in colors and colors[field].lower() != str(data[field]).lower():
                fail(f"{rel}: colors.{field} differs from top-level {field}")
        if "terminal_foreground" in colors and colors["terminal_foreground"].lower() != str(data["foreground"]).lower():
            fail(f"{rel}: colors.terminal_foreground differs from top-level foreground")
        if "cursor" in colors and "cursor" in data and colors["cursor"].lower() != str(data["cursor"]).lower():
            fail(f"{rel}: colors.cursor differs from top-level cursor")

    expected: dict[str, str] = {
        "background": palette["Background"],
        "foreground": palette["Foreground"],
        "cursor": palette["Cursor"],
        "ansi": [palette[f"Color{i}"] for i in range(16)],
    }
    for field in ("background", "foreground", "cursor"):
        if field not in data:
            continue
        if str(data[field]).upper() != expected[field]:
            fail(f"{rel}: {field} {data[field]} does not match palette {expected[field]}")
    for index, value in enumerate(ansi):
        if str(value).upper() != expected["ansi"][index]:
            fail(
                f"{rel}: ansi[{index}] {value} does not match palette "
                f"{expected['ansi'][index]}"
            )

    print(f"ok  {rel} ({kind}, {len(ansi)} ANSI colors, {len(colors or {})} overrides)")


def check_installed_palette() -> None:
    try:
        extracted = subprocess.check_output(
            [
                "gresource",
                "extract",
                "/usr/bin/ptyxis",
                "/org/gnome/Ptyxis/palettes/Ubuntu.palette",
            ],
            stderr=subprocess.DEVNULL,
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        fail(f"could not extract Ubuntu.palette from installed ptyxis: {exc}")
    reference = PALETTE_PATH.read_bytes()
    if extracted != reference:
        fail("reference/Ubuntu.palette differs from the installed ptyxis palette")
    print("ok  reference/Ubuntu.palette matches installed /usr/bin/ptyxis")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check-installed",
        action="store_true",
        help="also compare reference/Ubuntu.palette with the installed ptyxis binary",
    )
    args = parser.parse_args()

    palette = parse_palette(PALETTE_PATH)
    print(f"ok  {PALETTE_PATH.relative_to(ROOT)}")
    for kind, path in THEME_PATHS.items():
        validate_theme(kind, path, palette[kind])
    if args.check_installed:
        check_installed_palette()


if __name__ == "__main__":
    main()
