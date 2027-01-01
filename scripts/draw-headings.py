#!/usr/bin/env python3
"""Draw the profile's header and section titles as SVG, in light and dark.

Usage:
    pip install fonttools brotli uharfbuzz
    python scripts/draw-headings.py

GitHub will not load a web font, so every letter is converted to a path. The
images then look the same on every machine. The fonts in assets/fonts are
under the SIL Open Font License. Run this by hand after changing a title; no
workflow needs it.
"""

from __future__ import annotations

import io
from functools import cache
from html import escape
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets" / "fonts"
OUT = ROOT / "assets" / "headings"

TITLE = "fraunces-latin-500-normal.woff2"
ITALIC = "fraunces-latin-400-italic.woff2"
MONO = "jetbrains-mono-latin-500-normal.woff2"

THEMES = {
    "light": {"ink": "#14213d", "muted": "#59636e", "accent": "#b4552d"},
    "dark": {"ink": "#f3eee6", "muted": "#9198a1", "accent": "#e8935f"},
}

SECTIONS = ("About", "Selected work", "Toolbox", "Contributions")


@cache
def load(name: str) -> tuple[TTFont, hb.Font]:
    font = TTFont(FONTS / name)
    font.flavor = None
    raw = io.BytesIO()
    font.save(raw)
    return font, hb.Font(hb.Face(raw.getvalue()))


def run(text: str, name: str, size: float, color: str, tracking: float = 0) -> tuple[str, float]:
    """The text as paths starting at x=0 on a baseline at y=0, and its width."""
    font, shaper = load(name)
    buffer = hb.Buffer()
    buffer.add_str(text)
    buffer.guess_segment_properties()
    hb.shape(shaper, buffer)
    for info in buffer.glyph_infos:
        if info.codepoint == 0:
            raise ValueError(f"{name} has no glyph for {text[info.cluster]!r}")

    glyphs, order = font.getGlyphSet(), font.getGlyphOrder()
    scale = size / font["head"].unitsPerEm
    x, paths = 0.0, []
    for info, position in zip(buffer.glyph_infos, buffer.glyph_positions):
        pen = SVGPathPen(glyphs)
        glyphs[order[info.codepoint]].draw(pen)
        commands = pen.getCommands()
        if commands:
            left = x + position.x_offset * scale
            paths.append(f'<path transform="translate({left:.2f} 0) scale({scale:.5f} {-scale:.5f})" d="{commands}"/>')
        x += position.x_advance * scale + tracking
    return f'<g fill="{color}">{"".join(paths)}</g>', x - tracking


def svg(width: float, height: int, label: str, body: str) -> str:
    label = escape(label)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:.0f}" height="{height}" '
        f'viewBox="0 0 {width:.0f} {height}" role="img" aria-label="{label}">\n'
        f"<title>{label}</title>\n{body}\n</svg>\n"
    )


def header(theme: dict) -> str:
    width = 830
    lines = (
        ("FROM BRAZIL", MONO, 12, theme["accent"], 3.4, 26),
        ("Gabriel Antoniette", TITLE, 58, theme["ink"], -0.6, 92),
        ("Data & AI Engineer", ITALIC, 24, theme["muted"], 0, 132),
    )
    body = []
    for text, font, size, color, tracking, baseline in lines:
        paths, length = run(text, font, size, color, tracking)
        body.append(f'<g transform="translate({(width - length) / 2:.2f} {baseline})">{paths}</g>')
    return svg(width, 150, "From Brazil. Gabriel Antoniette, Data & AI Engineer", "\n".join(body))


def section(number: int, title: str, theme: dict) -> str:
    index, index_width = run(f"{number:02d}", MONO, 12, theme["accent"])
    name, name_width = run(title, TITLE, 28, theme["ink"])
    gap = 14
    body = f'<g transform="translate(0 28)">{index}</g>\n<g transform="translate({index_width + gap:.2f} 28)">{name}</g>'
    return svg(index_width + gap + name_width + 2, 38, title, body)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for theme, colors in THEMES.items():
        files = {"header": header(colors)}
        for number, title in enumerate(SECTIONS, 1):
            files[title.lower().replace(" ", "-")] = section(number, title, colors)
        for name, text in files.items():
            (OUT / f"{name}-{theme}.svg").write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {len(THEMES) * (len(SECTIONS) + 1)} files to {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
