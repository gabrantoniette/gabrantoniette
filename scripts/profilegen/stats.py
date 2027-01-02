"""The numbers under the snake: repositories, commits, pull requests, languages.

Public work only, so a visitor can check every number on GitHub.
"""

from __future__ import annotations

from dataclasses import dataclass

from . import embeds
from .languages import percent
from .lettering import BOLD, SANS, THEME, TITLE, Drawing, width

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


def path(narrow: bool) -> str:
    return f"{embeds.GENERATED}/stats{'-narrow' if narrow else ''}.svg"


def draw(stats: Stats, narrow: bool) -> str:
    total, pad = (NARROW, 16) if narrow else (WIDE, 28)
    counts = ((stats.repositories, "repositories"), (stats.commits, "commits"), (stats.pull_requests, "pull requests"))
    spoken = ", ".join(f"{count:,} {name}" for count, name in counts)
    spoken += ". Top languages: " + ", ".join(f"{name} {percent(share)}" for name, share in stats.languages)
    art = Drawing(total - pad * 2, spoken)

    column = art.width / 3
    for number, (count, name) in enumerate(counts):
        art.text(number * column, 34, f"{count:,}", TITLE, 34 if narrow else 38, THEME["ink"])
        art.text(number * column, 60, name, SANS, 15, THEME["muted"])

    art.text(0, 104, "Top 3 languages", SANS, 15, THEME["muted"])
    colors = (THEME["cells"][4], THEME["cells"][3], THEME["cells"][2])
    art.rect(0, 118, art.width, 14, THEME["cells"][0], 4)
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
        end = art.text(x + 20, y, name, BOLD, 15, THEME["ink"])
        x = art.text(end + 6, y, percent(share), SANS, 15, THEME["ink"]) + 24

    note = "Public repositories only. Languages show the average share per repository."
    last = art.paragraph(0, y + 36, note, SANS, 13, THEME["muted"], art.width, 20)
    return art.panel(last + 4, pad, total)


def files(stats: Stats) -> dict[str, str]:
    return {path(narrow): draw(stats, narrow) for narrow in (False, True)}
