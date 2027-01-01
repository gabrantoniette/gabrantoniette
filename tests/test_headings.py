"""The titles are valid images. Skipped where the font tools are not installed."""

from __future__ import annotations

import importlib.util
import xml.etree.ElementTree as ET

import pytest

from conftest import ROOT

pytest.importorskip("fontTools")
pytest.importorskip("uharfbuzz")

spec = importlib.util.spec_from_file_location("draw_headings", ROOT / "scripts" / "draw-headings.py")
draw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(draw)

LIGHT = draw.THEMES["light"]


def test_an_ampersand_in_a_title_is_still_valid_svg():
    title = ET.fromstring(draw.section(1, "Tools & data", LIGHT)).find("{http://www.w3.org/2000/svg}title")
    assert title.text == "Tools & data"


def test_a_character_the_font_lacks_stops_the_script():
    """Drawn anyway, it would be an empty box in the middle of the title."""
    with pytest.raises(ValueError, match="→"):
        draw.section(1, "From → to", LIGHT)
