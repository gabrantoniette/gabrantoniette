#!/usr/bin/env python3
"""Redraw each public repository's language bar.

Usage:
    python scripts/update-profile.py            # dry run, prints the report
    python scripts/update-profile.py --write    # apply it

It owns assets/generated/: one language bar per public repository, which
that repository's own README embeds. The profile README is written by hand
and this script never touches it.

It writes only what changed, so a run with nothing new leaves the workflow
with nothing to commit.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from profilegen import charts, embeds, github, languages  # noqa: E402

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


def stale_bars(files: dict[Path, str]) -> list[Path]:
    """Bars for repositories that went private, were archived or deleted."""
    if not BARS.exists():
        return []
    return sorted(path for path in BARS.glob("*.svg") if path not in files)


def differs(path: Path, text: str) -> bool:
    return not path.exists() or path.read_text(encoding="utf-8") != text


def report_for(redrawn: list[Path], stale: list[Path], missing: list[str]) -> str:
    lines: list[str] = []

    if missing:
        lines += [missing_report(missing), ""]

    for title, paths in (("Redrawn", redrawn), ("Removed", stale)):
        if paths:
            lines += [f"**{title}**", *(f"- `{path.relative_to(ROOT).as_posix()}`" for path in paths), ""]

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
    parser.add_argument("--report", type=Path, help="also write the report to this file")
    args = parser.parse_args()

    colors = languages.fetch_colors()
    repos = github.fetch_repos(USER)
    # An empty listing would otherwise delete every bar.
    if not repos:
        print("no eligible repositories", file=sys.stderr)
        return 1

    files = assets_for(repos, colors)
    redrawn = [path for path, svg in files.items() if differs(path, svg)]
    stale = stale_bars(files)
    changed = bool(redrawn) or bool(stale)

    # A repository with no detected language has no bar to point at.
    missing = [
        repo.name
        for repo in repos
        if repo.languages and not embeds.has_language_bar(github.fetch_readme(USER, repo.name), repo.name)
    ]

    report = report_for(redrawn, stale, missing)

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
        print(f"\nwritten: {len(redrawn)} bars drawn, {len(stale)} removed")

    return 0


if __name__ == "__main__":
    sys.exit(main())
