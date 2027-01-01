"""Which repositories get a bar. The GitHub API is faked."""

from __future__ import annotations

import urllib.error

import pytest

from profilegen import github


def serve(monkeypatch, listing, languages):
    def fake_get(path, token):
        if path.startswith("/users/"):
            return listing
        answer = languages[path.split("/")[3]]
        if isinstance(answer, int):
            raise urllib.error.HTTPError(path, answer, "", {}, None)
        return answer

    monkeypatch.setattr(github, "_get", fake_get)


def test_only_public_work_of_the_owner_counts(monkeypatch):
    listing = [
        {"name": "work"},
        {"name": "secret", "private": True},
        {"name": "borrowed", "fork": True},
        {"name": "retired", "archived": True},
        {"name": "Me"},
    ]
    serve(monkeypatch, listing, {"work": {"Python": 100}})
    assert github.fetch_repos("me") == [github.Repo("work", {"Python": 100})]


def test_an_empty_repository_is_skipped_instead_of_failing_the_run(monkeypatch):
    serve(monkeypatch, [{"name": "empty"}, {"name": "full"}], {"empty": 409, "full": {"Python": 100}})
    assert [repo.name for repo in github.fetch_repos("me")] == ["full"]


def test_any_other_error_stops_the_run(monkeypatch):
    """Going on would delete the bar of a repository that only failed to answer."""
    serve(monkeypatch, [{"name": "down"}], {"down": 502})
    with pytest.raises(urllib.error.HTTPError):
        github.fetch_repos("me")
