#!/usr/bin/env python3
"""Redraw each public repository's language bar, and the profile's numbers.

Usage:
    python scripts/update-profile.py            # dry run, prints the report
    python scripts/update-profile.py --write    # apply it
    python scripts/update-profile.py --stats    # the numbers too

It owns assets/generated/: one language bar per public repository, which
that repository's own README embeds, and the numbers under the snake on the
profile. It also copies README.md to README-light.md, so the two never drift
apart. README.md itself is written by hand and this script never touches it.

The numbers need `--stats` because they move with every commit: the workflow
asks for them once a day, not on every hourly run. Only they need the packages
that draw-profile.py installs.

It writes only what changed, so a run with nothing new leaves the workflow
with nothing to commit.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from profilegen import charts, embeds, github, languages, light  # noqa: E402

USER = "gabrantoniette"

ROOT = Path(__file__).resolve().parent.parent
BARS = ROOT / embeds.GENERATED / "languages"


def assets_for(repos, colors: dict[str, str]) -> dict[Path, str]:
    """Every generated file, keyed by where it goes."""
    return {
        ROOT / embeds.bar_path(repo.name, theme): charts.language_bar(
            repo.name, languages.ranked(repo.languages), colors, theme
        )
        for theme in charts.BAR_THEMES
        for repo in repos
        if repo.languages
    }


def stats_files(repos) -> dict[Path, str]:
    """The numbers under the snake, counted now."""
    from profilegen import stats

    counted = stats.Stats(
        repositories=github.count_public("repositories", f"user:{USER}"),
        commits=github.count_public("commits", f"author:{USER}"),
        pull_requests=github.count_public("issues", f"author:{USER}+type:pr"),
        languages=stats.top_languages(repos),
    )
    return {ROOT / path: svg for path, svg in stats.files(counted).items()}


def stale_bars(files: dict[Path, str]) -> list[Path]:
    """Bars for repositories that went private, were archived or deleted."""
    if not BARS.exists():
        return []
    return sorted(path for path in BARS.glob("*.svg") if path not in files)


def differs(path: Path, text: str) -> bool:
    return not path.exists() or path.read_text(encoding="utf-8") != text


def report_for(redrawn, missing) -> str:
    lines: list[str] = []

    if missing:
        lines.append(missing_report(missing))
        lines.append("")

    if redrawn:
        lines.append("**Redrawn**")
        lines.extend(f"- `{name}`" for name in redrawn)

    return "\n".join(lines).strip() or "Nothing moved."


def missing_report(names: list[str]) -> str:
    """Ask for the bar in each project README that lacks it, snippet included.

    A project that just went public always lands here, because its bar is
    drawn for the first time in the same run, so the pull request that
    announces it also carries what to paste.
    """
    lines = [
        "**READMEs without a language bar**",
        "",
        "The bar is already drawn and kept current here; each README only needs to "
        "point at it, once. Paste under the title:",
        "",
    ]
    for name in names:
        lines += [
            "<details>",
            f'<summary><a href="https://github.com/{USER}/{name}">{name}</a></summary>',
            "",
            "```html",
            embeds.language_bar(name, USER, absolute=True),
            "```",
            "",
            "</details>",
        ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="apply the changes")
    parser.add_argument("--stats", action="store_true", help="also recount the profile's numbers")
    parser.add_argument("--report", type=Path, help="also write the report to this file")
    args = parser.parse_args()

    colors = languages.fetch_colors()
    repos = github.fetch_repos(USER)
    # An empty listing would otherwise delete every bar.
    if not repos:
        print("no eligible repositories", file=sys.stderr)
        return 1

    files = assets_for(repos, colors)
    if args.stats:
        files |= stats_files(repos)
    files[ROOT / "README-light.md"] = light.light_readme((ROOT / "README.md").read_text(encoding="utf-8"))
    redrawn = [path for path, svg in files.items() if differs(path, svg)]
    stale = stale_bars(files)
    changed = bool(redrawn) or bool(stale)

    missing = [repo.name for repo in repos if not embeds.has_language_bar(github.fetch_readme(USER, repo.name), repo.name)]

    report = report_for([path.relative_to(ROOT).as_posix() for path in redrawn + stale], missing)

    print(f"readmes without a language bar: {', '.join(missing) or 'none'}")
    print(f"changed: {changed}")
    print()
    print(report)

    if args.report:
        args.report.write_text(report + "\n", encoding="utf-8", newline="\n")

    output = os.environ.get("GITHUB_OUTPUT")
    if output:
        with open(output, "a", encoding="utf-8") as handle:
            handle.write(f"changed={'true' if changed else 'false'}\n")

    if changed and args.write:
        for path in redrawn:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(files[path], encoding="utf-8", newline="\n")
        for path in stale:
            path.unlink()
        print(f"\nwritten: {len(redrawn)} files written, {len(stale)} removed")

    return 0


if __name__ == "__main__":
    sys.exit(main())
