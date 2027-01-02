"""The numbers under the snake: repositories, commits, pull requests, languages.

Public work only, so a visitor can check every number on GitHub.
"""

from __future__ import annotations

from dataclasses import dataclass

from . import embeds
from .languages import percent
from .lettering import BOLD, SANS, THEMES, TITLE, Drawing, width

WIDE, NARROW = 880, 358
TOP = 3


@dataclass(frozen=True)
class Stats:
    repositories: int
    commits: int
    pull_requests: int
    languages: tuple[tuple[str, float], ...]   # the top ones, as a share of the whole


def top_languages(repos) -> tuple[tuple[str, float], ...]:
    """Average each language's share over the repositories.

    Counting bytes instead would let the one repository with the most
    generated code decide the ranking alone.
    """
    shares = [repo.language_shares() for repo in repos if repo.languages]
    if not shares:
        return ()
    names = {name for each in shares for name in each}
    average = {name: sum(each.get(name, 0) for each in shares) / len(shares) for name in names}
    return tuple(sorted(average.items(), key=lambda item: (-item[1], item[0]))[:TOP])


def path(theme: str, narrow: bool) -> str:
    return f"{embeds.GENERATED}/stats{'-narrow' if narrow else ''}{'-light' if theme == 'light' else ''}.svg"


def draw(stats: Stats, theme_name: str, narrow: bool) -> str:
    theme = THEMES[theme_name]
    total, pad = (NARROW, 16) if narrow else (WIDE, 28)
    counts = ((stats.repositories, "repositories"), (stats.commits, "commits"), (stats.pull_requests, "pull requests"))
    spoken = ", ".join(f"{count:,} {name}" for count, name in counts)
    spoken += ". Top languages: " + ", ".join(f"{name} {percent(share)}" for name, share in stats.languages)
    art = Drawing(total - pad * 2, spoken, theme)

    column = art.width / 3
    for number, (count, name) in enumerate(counts):
        art.text(number * column, 34, f"{count:,}", TITLE, 34 if narrow else 38, theme["ink"])
        art.text(number * column, 60, name, SANS, 15, theme["muted"])

    art.text(0, 104, "Top 3 languages", SANS, 15, theme["muted"])
    colors = (theme["cells"][4], theme["cells"][3], theme["cells"][2])
    art.rect(0, 118, art.width, 14, theme["cells"][0], 4)
    x = 0.0
    for (_, share), color in zip(stats.languages, colors):
        art.rect(x, 118, max(share * art.width - 3, 1), 14, color, 2)
        x += share * art.width

    x, y = 0.0, 158
    for (name, share), color in zip(stats.languages, colors):
        needed = 20 + width(name, BOLD, 15) + 6 + width(percent(share), SANS, 15)
        if x and x + needed > art.width:
            x, y = 0.0, y + 27
        art.rect(x, y - 11, 12, 12, color, 3)
        end = art.text(x + 20, y, name, BOLD, 15, theme["ink"])
        x = art.text(end + 6, y, percent(share), SANS, 15, theme["ink"]) + 24

    note = "Public repositories only. Languages show the average share per repository."
    last = art.paragraph(0, y + 36, note, SANS, 13, theme["muted"], art.width, 20)
    return art.panel(last + 4, pad, total)


def files(stats: Stats) -> dict[str, str]:
    return {path(theme, narrow): draw(stats, theme, narrow) for theme in THEMES for narrow in (False, True)}
