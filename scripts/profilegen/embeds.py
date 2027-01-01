"""Where the generated charts live, and the HTML that shows them.

A project's own README points at the raw file on this repository's `main`.
The HTML never changes: the workflow redraws the file behind it, so a
project's README shows its current languages without anyone committing to
that project.
"""

from __future__ import annotations

GENERATED = "assets/generated"
RAW = "https://raw.githubusercontent.com/{user}/{user}/main/{path}"


def bar_path(name: str, theme: str) -> str:
    return f"{GENERATED}/languages/{name}-{theme}.svg"


def language_bar(name: str, user: str) -> str:
    """What a project's README pastes to show its bar.

    That README lives in another repository, so it needs the full raw URL.
    """
    light, dark = (RAW.format(user=user, path=bar_path(name, theme)) for theme in ("light", "dark"))
    return (
        "<picture>\n"
        f'  <source media="(prefers-color-scheme: dark)" srcset="{dark}">\n'
        f'  <img src="{light}" alt="Languages in {name}, by share of code">\n'
        "</picture>"
    )


def has_language_bar(readme: str, name: str) -> bool:
    """Whether a project's README already embeds its own bar.

    The whole file name is matched, so `demo-two`'s bar does not count as
    `demo`'s.
    """
    return any(bar_path(name, theme) in readme for theme in ("light", "dark"))
