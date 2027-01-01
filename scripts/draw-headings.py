#!/usr/bin/env python3
"""Draw the profile's header and section titles as SVG, in light and dark.

Usage:
    pip install fonttools brotli uharfbuzz
    python scripts/draw-headings.py

GitHub will not load a web font, so every letter is converted to a path. The
images then look the same on every machine. The fonts in assets/fonts are
under the SIL Open Font License. Run this by hand after changing a title; no
workflow needs it.

Every image is cut to the width of its text, and each line of the header is
an image of its own. GitHub shrinks an image that is wider than the screen:
when the header was a single wide one, a phone showed the name smaller than
the section titles and the other lines too small to read.
"""

from __future__ import annotations

import io
from functools import cache
from html import escape
from math import ceil
from pathlib import Path
from typing import NamedTuple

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



class Line(NamedTuple):
    text: str
    font: str
    size: float
    color: str
    above: int   # pixels from the top of the image to the baseline
    below: int   # and from the baseline to the bottom
    tracking: float = 0


HEADER = {
    "kicker": Line("FROM BRAZIL", MONO, 12, "accent", 14, 4, tracking=3.4),
    "name": Line("Gabriel Antoniette", TITLE, 58, "ink", 55, 13, tracking=-0.6),
    "role": Line("Data & AI Engineer", ITALIC, 24, "muted", 20, 8),
}

SECTIONS = ("About", "Selected work", "Toolbox", "Contributions")

# GitHub leaves the same space above a section as above a project inside it.
# This much extra, drawn into the title, sets the sections apart.
SECTION_AIR = 20

# The mark beside "Open to". Green on both themes, so one file is enough.
DOT = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="10" height="10" viewBox="0 0 10 10">'
    '<circle cx="5" cy="5" r="4" fill="#2da44e"/></svg>\n'
)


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
    """The drawing with a pixel of margin on each side, as some letters lean out."""
    label, width = escape(label), ceil(width) + 2
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="-1 0 {width} {height}" role="img" aria-label="{label}">\n'
        f"<title>{label}</title>\n{body}\n</svg>\n"
    )


def header_line(line: Line, theme: dict) -> str:
    paths, width = run(line.text, line.font, line.size, theme[line.color], line.tracking)
    return svg(width, line.above + line.below, line.text, f'<g transform="translate(0 {line.above})">{paths}</g>')


def section(number: int, title: str, theme: dict) -> str:
    index, index_width = run(f"{number:02d}", MONO, 12, theme["accent"])
    name, name_width = run(title, TITLE, 28, theme["ink"])
    left, baseline = index_width + 14, SECTION_AIR + 26
    body = f'<g transform="translate(0 {baseline})">{index}</g>\n<g transform="translate({left:.2f} {baseline})">{name}</g>'
    return svg(left + name_width, baseline + 8, title, body)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    files = {"dot": DOT}
    for theme, colors in THEMES.items():
        for name, line in HEADER.items():
            files[f"{name}-{theme}"] = header_line(line, colors)
        for number, title in enumerate(SECTIONS, 1):
            files[f"{title.lower().replace(' ', '-')}-{theme}"] = section(number, title, colors)
    for name, text in files.items():
        (OUT / f"{name}.svg").write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {len(files)} files to {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
