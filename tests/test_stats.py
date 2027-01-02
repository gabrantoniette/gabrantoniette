"""The numbers under the snake, and the lettering they are drawn with."""

from __future__ import annotations

import xml.etree.ElementTree as ET

import pytest

from conftest import make_repo
from profilegen import github, lettering, stats

STATS = stats.Stats(10, 1185, 91, (("TypeScript", 0.39), ("JavaScript", 0.307), ("Python", 0.223)))


def test_every_repository_weighs_the_same_in_the_languages():
    repos = [
        make_repo("huge", languages={"JavaScript": 9_000_000}),
        make_repo("a", languages={"Python": 100}),
        make_repo("b", languages={"Python": 50, "CSS": 50}),
        make_repo("empty"),
    ]
    assert [(name, round(share, 3)) for name, share in stats.top_languages(repos)] == [
        ("Python", 0.5), ("JavaScript", 0.333), ("CSS", 0.167),
    ]


def test_only_the_top_three_languages_stay():
    repo = make_repo(languages={"A": 4, "B": 3, "C": 2, "D": 1})
    assert [name for name, _ in stats.top_languages([repo])] == ["A", "B", "C"]


def test_every_version_is_valid_svg_that_says_its_numbers():
    drawn = stats.files(STATS)
    assert len(drawn) == 4
    assert drawn == stats.files(STATS)   # same bytes twice, or the workflow commits for nothing
    for svg in drawn.values():
        label = ET.fromstring(svg).get("aria-label")
        assert "10 repositories, 1,185 commits, 91 pull requests" in label
        assert "TypeScript 39.0%" in label


def test_a_letter_the_font_lacks_fails_loudly():
    with pytest.raises(ValueError):
        lettering.width("漢", lettering.SANS, 15)


def test_a_count_that_github_gave_up_on_is_refused(monkeypatch):
    monkeypatch.setattr(github, "_get", lambda path, token: {"total_count": 3, "incomplete_results": True})
    with pytest.raises(RuntimeError):
        github.count_public("commits", "author:someone")


def test_only_public_work_is_counted(monkeypatch):
    asked = []
    monkeypatch.setattr(github, "_get", lambda path, token: asked.append(path) or {"total_count": 3, "incomplete_results": False})
    assert github.count_public("commits", "author:someone") == 3
    assert "+is:public" in asked[0]
