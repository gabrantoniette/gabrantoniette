"""The light page is a copy of the README that shows the light images."""

from __future__ import annotations

import re

import pytest

from conftest import ROOT
from profilegen import light

README = (ROOT / "README.md").read_text(encoding="utf-8")


def test_the_copy_swaps_every_image_and_links_back():
    page = light.light_readme(README)
    images = re.findall(r'"([^"]+\.svg)"', page)
    assert images
    assert [image for image in images if not image.endswith("-light.svg")] == []
    assert light.TO_DARK in page and light.TO_LIGHT not in page


def test_every_image_on_both_pages_exists():
    for page in (README, light.light_readme(README)):
        assert [image for image in re.findall(r'"(assets/[^"]+)"', page) if not (ROOT / image).exists()] == []


def test_a_readme_without_the_link_is_refused():
    with pytest.raises(ValueError):
        light.light_readme("# Nothing here")
