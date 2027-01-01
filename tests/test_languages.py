"""Every language counts, by its share, and no single repository decides the chart."""

from __future__ import annotations

import pytest

from conftest import make_repo
from profilegen import github, languages

LINGUIST = '''---
1C Enterprise:
  type: programming
  color: "#814CCC"
JavaScript:
  type: programming
  color: "#f1e05a"
  aliases:
  - js
Jinja:
  type: markup
  color: "#a52a22"
Text:
  type: prose
Python:
  type: programming
  color: "#3572A5"
  extensions:
  - ".py"
'''


def test_colours_are_read_from_linguist():
    colors = languages.parse_colors(LINGUIST)
    assert colors == {
        "1C Enterprise": "#814CCC",
        "JavaScript": "#f1e05a",
        "Jinja": "#a52a22",
        "Python": "#3572A5",
    }


def test_a_language_linguist_gives_no_colour_still_gets_one():
    assert languages.color_of("Text", languages.parse_colors(LINGUIST)) == languages.FALLBACK_COLOR


def test_shares_match_the_languages_tab():
    repo = make_repo(languages={"Python": 8000, "JavaScript": 2000})
    assert repo.language_shares() == {"Python": 0.8, "JavaScript": 0.2}


def test_percent_reads_like_the_languages_tab():
    assert languages.percent(0.8) == "80.0%"
    assert languages.percent(0.0041) == "0.4%"
    assert languages.percent(0.0003) == "<0.1%"


def test_commit_count_comes_from_the_last_page_link():
    """One commit per page, so the number of the last page is the count."""
    link = (
        '<https://api.github.com/repositories/1/commits?author=x&per_page=1&page=2>; rel="next", '
        '<https://api.github.com/repositories/1/commits?author=x&per_page=1&page=187>; rel="last"'
    )
    assert github.count_from([{}], link) == 187


def test_commit_count_without_a_link_is_the_page_itself():
    assert github.count_from([{}], "") == 1
    assert github.count_from([], "") == 0


def test_an_empty_repository_is_skipped_instead_of_failing_the_run(monkeypatch):
    """GitHub answers 409 for the commits of a repository with no push yet."""
    listing = [
        {"name": name, "html_url": f"https://github.com/me/{name}", "default_branch": "main"}
        for name in ("empty", "full")
    ]
    commit = {"commit": {"committer": {"date": "2026-10-16T12:00:00Z"}}}

    def fake_request(path, token):
        if path.startswith("/users/"):
            return listing, {}
        if path.startswith("/repos/me/empty/"):
            raise github.urllib.error.HTTPError(path, 409, "Git Repository is empty.", {}, None)
        if path.endswith("/languages"):
            return {"Python": 100}, {}
        if "per_page=1" in path:
            return [{}], {}
        return commit, {}

    monkeypatch.setattr(github, "_request", fake_request)
    assert [repo.name for repo in github.fetch_repos("me")] == ["full"]
