"""Draw each repository's language bar as plain SVG, one file per theme.

It copies the Languages tab on a repository page, and goes in each
project's own README.

Coordinates are rounded to two places so an unchanged repository draws a
byte-identical file, and the workflow has nothing to commit.
"""

from __future__ import annotations

from html import escape

from .languages import color_of, percent

FONT_BAR = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"

BAR_THEMES = {
    "light": {"text": "#1f2328", "muted": "#59636e"},
    "dark": {"text": "#f0f6fc", "muted": "#9198a1"},
}

BAR_W, BAR_H, GAP = 800, 8, 2
ITEM_GAP, ROW_H = 20, 24


def _summary(title: str, shares: list[tuple[str, float]]) -> str:
    return escape(f"{title}: " + ", ".join(f"{name} {percent(share)}" for name, share in shares))


def _item_width(name: str, share: float) -> float:
    """A slightly generous guess at a legend item's width, measured against
    14px Segoe UI. Guessing wide only adds air; ITEM_GAP absorbs a font
    that runs a little wider than this one."""
    return 14 + len(name) * 7.6 + 6 + len(percent(share)) * 7.8


def language_bar(repo_name: str, shares: list[tuple[str, float]], colors: dict[str, str], theme: str) -> str:
    """The Languages tab of a repository page, drawn to sit in its README.

    The background is transparent, so the 2px gaps between segments show the
    page itself, whichever theme the reader uses.
    """
    palette = BAR_THEMES[theme]

    usable = BAR_W - GAP * max(len(shares) - 1, 0)
    segments, x = [], 0.0
    for name, share in shares:
        width = max(share * usable, 1.0)
        segments.append(
            f'<rect x="{x:.2f}" y="0" width="{width:.2f}" height="{BAR_H}" fill="{color_of(name, colors)}"/>'
        )
        x += width + GAP

    items, x, row = [], 0.0, 0
    for name, share in shares:
        width = _item_width(name, share)
        if x and x + width > BAR_W:
            x, row = 0.0, row + 1
        y = BAR_H + 26 + row * ROW_H
        items.append(
            f'<circle cx="{x + 4:.2f}" cy="{y - 5}" r="4" fill="{color_of(name, colors)}"/>'
            f'<text x="{x + 14:.2f}" y="{y}" style="font-size: 14px;">'
            f'<tspan style="font-weight: 600; fill: {palette["text"]};">{escape(name)}</tspan>'
            f'<tspan dx="6" style="fill: {palette["muted"]};">{escape(percent(share))}</tspan></text>'
        )
        x += width + ITEM_GAP

    height = BAR_H + 26 + row * ROW_H + 8
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{BAR_W}" height="{height}" '
        f'viewBox="0 0 {BAR_W} {height}" role="img" aria-labelledby="title">'
        f'<title id="title">{_summary(f"Languages in {repo_name}", shares)}</title>'
        f"<style>* {{ font-family: {FONT_BAR}; }}</style>"
        f'<clipPath id="bar"><rect width="{BAR_W}" height="{BAR_H}" rx="{BAR_H / 2:g}"/></clipPath>'
        f'<g clip-path="url(#bar)">{"".join(segments)}</g>'
        + "".join(items)
        + "</svg>\n"
    )
