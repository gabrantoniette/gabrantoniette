"""Write words into an SVG as shapes, so they look the same on every machine.

GitHub will not load a web font inside an image, so every letter is converted
to a path. Each glyph is stored once per file and reused, which keeps a
paragraph of text small.

Needs `fonttools`, `brotli` and `uharfbuzz`. The fonts in assets/fonts are
under the SIL Open Font License.
"""

from __future__ import annotations

import io
from functools import cache
from html import escape
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

FONTS = Path(__file__).resolve().parent.parent.parent / "assets" / "fonts"

TITLE = "fraunces-latin-500-normal.woff2"
ITALIC = "fraunces-latin-400-italic.woff2"
MONO = "jetbrains-mono-latin-500-normal.woff2"
SANS = "inter-latin-400-normal.woff2"
BOLD = "inter-latin-600-normal.woff2"
PREFIX = {TITLE: "t", ITALIC: "i", MONO: "m", SANS: "s", BOLD: "b"}

# Dark is the profile's look for every visitor, and light is the page they can
# choose instead. GitHub decides the page's own background, so each image brings
# `panel` behind it and reads well on either one.
# `cells` runs from the faintest square to the strongest, like the snake's graph.
THEMES = {
    "dark": {
        "ink": "#f3eee6", "muted": "#9198a1", "accent": "#e8935f", "line": "#3d444d",
        "page": "#0d1117", "panel": "#151b23", "card": "#0d1117",
        "cells": ("#262d36", "#5a3423", "#9a5735", "#e8935f", "#f3eee6"),
    },
    "light": {
        "ink": "#14213d", "muted": "#59636e", "accent": "#b4552d", "line": "#d1d9e0",
        "page": "#ffffff", "panel": "#f6f4f0", "card": "#ffffff",
        "cells": ("#e6e1d8", "#f0cbb8", "#dd9a7b", "#b4552d", "#14213d"),
    },
}


@cache
def _load(name: str) -> tuple[TTFont, hb.Font]:
    font = TTFont(FONTS / name)
    font.flavor = None
    raw = io.BytesIO()
    font.save(raw)
    return font, hb.Font(hb.Face(raw.getvalue()))


@cache
def _shape(text: str, name: str) -> tuple[tuple[int, int, int], ...]:
    """(glyph, x offset, advance) for each letter, in font units."""
    buffer = hb.Buffer()
    buffer.add_str(text)
    buffer.guess_segment_properties()
    hb.shape(_load(name)[1], buffer)
    shaped = tuple(
        (info.codepoint, position.x_offset, position.x_advance)
        for info, position in zip(buffer.glyph_infos, buffer.glyph_positions)
    )
    if any(glyph == 0 for glyph, _, _ in shaped):
        raise ValueError(f"{name} has no glyph for a character in {text!r}")
    return shaped


def _scale(name: str, size: float) -> float:
    return size / _load(name)[0]["head"].unitsPerEm


def width(text: str, name: str, size: float, tracking: float = 0) -> float:
    shaped = _shape(text, name)
    return sum(advance for _, _, advance in shaped) * _scale(name, size) + tracking * (len(shaped) - 1)


def wrap(text: str, name: str, size: float, limit: float) -> list[str]:
    lines = [""]
    for word in text.split():
        longer = f"{lines[-1]} {word}".strip()
        if lines[-1] and width(longer, name, size) > limit:
            lines.append(word)
        else:
            lines[-1] = longer
    return lines


class Drawing:
    """An SVG being drawn. Coordinates are in pixels and y is the baseline."""

    def __init__(self, width: float, label: str, theme: dict):
        self.width, self.label, self.theme = width, label, theme
        self.body: list[str] = []
        self.glyphs: dict[str, str] = {}

    def add(self, markup: str) -> None:
        self.body.append(markup)

    def text(self, x: float, y: float, text: str, font: str, size: float, color: str,
             tracking: float = 0, anchor: str = "start") -> float:
        """Draw the text and return the x where it ends."""
        length = width(text, font, size, tracking)
        x -= {"start": 0, "middle": length / 2, "end": length}[anchor]
        scale, pen_x, uses = _scale(font, size), 0.0, []
        source = _load(font)[0]
        outlines, order = source.getGlyphSet(), source.getGlyphOrder()
        for glyph, offset, advance in _shape(text, font):
            key = f"{PREFIX[font]}{glyph}"
            if key not in self.glyphs:
                pen = SVGPathPen(outlines)
                outlines[order[glyph]].draw(pen)
                self.glyphs[key] = pen.getCommands()
            if self.glyphs[key]:
                uses.append(f'<use href="#{key}" x="{pen_x + offset:.0f}"/>')
            pen_x += advance + tracking / scale
        self.add(
            f'<g fill="{color}" transform="translate({x:.2f} {y:.2f}) scale({scale:.5f} {-scale:.5f})">{"".join(uses)}</g>'
        )
        return x + length

    def paragraph(self, x: float, y: float, text: str, font: str, size: float, color: str,
                  limit: float, leading: float) -> float:
        """Draw wrapped text and return the baseline of its last line."""
        lines = wrap(text, font, size, limit)
        for number, line in enumerate(lines):
            self.text(x, y + number * leading, line, font, size, color)
        return y + (len(lines) - 1) * leading

    def rect(self, x: float, y: float, w: float, h: float, fill: str = "none", radius: float = 0,
             stroke: str = "", dashed: bool = False, turn: float = 0) -> None:
        if stroke:   # keep the 1px line inside the box
            x, y, w, h = x + 0.5, y + 0.5, w - 1, h - 1
        extra = f' stroke="{stroke}"' if stroke else ""
        extra += ' stroke-dasharray="3 3"' if dashed else ""
        extra += f' transform="rotate({turn:.0f} {x + w / 2:.1f} {y + h / 2:.1f})"' if turn else ""
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{radius:g}" fill="{fill}"{extra}/>')

    def arrow(self, x: float, y: float, color: str, down: bool = False) -> None:
        """An 18px arrow centred on the point."""
        turn = " rotate(90)" if down else ""
        self.add(
            f'<path transform="translate({x:.1f} {y:.1f}){turn}" d="M-9 0H9M3 -6L9 0L3 6" fill="none" '
            f'stroke="{color}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"/>'
        )

    def panel(self, height: float, pad: float, total: float) -> str:
        """The finished drawing, `height` tall, set inside a panel `total` wide."""
        inside = Drawing(total, self.label, self.theme)
        inside.glyphs = self.glyphs
        inside.rect(0, 0, total, height + pad * 2, self.theme["panel"], 12)
        inside.add(f'<g transform="translate({pad:g} {pad:g})">' + "\n".join(self.body) + "</g>")
        return inside.svg(height + pad * 2)

    def svg(self, height: float) -> str:
        label = escape(self.label)
        defs = "".join(f'<path id="{key}" d="{path}"/>' for key, path in self.glyphs.items() if path)
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width:.0f}" height="{height:.0f}" '
            f'viewBox="0 0 {self.width:.0f} {height:.0f}" role="img" aria-label="{label}">\n'
            f"<title>{label}</title>\n<defs>{defs}</defs>\n" + "\n".join(self.body) + "\n</svg>\n"
        )
