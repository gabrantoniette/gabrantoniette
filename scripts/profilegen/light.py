"""README-light.md: the same page, for visitors who prefer light.

A README cannot run a switch, so the choice is a link between two pages. This
one is always written from README.md and never edited by hand.
"""

from __future__ import annotations

import re

# The link that switches pages, as each page shows it.
TO_LIGHT = "[View in light mode](https://github.com/gabrantoniette/gabrantoniette/blob/main/README-light.md)"
TO_DARK = "[View in dark mode](https://github.com/gabrantoniette/gabrantoniette/blob/main/README.md)"


def light_readme(dark: str) -> str:
    """README.md with every image, and the link between the two pages, in light."""
    light = re.sub(r'"(assets/[^"]+)\.svg"', r'"\1-light.svg"', dark).replace("snake-dark.svg", "snake-light.svg")
    if light.count(TO_LIGHT) != 1:
        raise ValueError("README.md lost its link to the light version")
    return light.replace(TO_LIGHT, TO_DARK)
