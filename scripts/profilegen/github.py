"""Read the public repositories that count as the newest work.

Ranking uses `created_at`: the three newest repositories are the three that
most recently arrived on the profile. GitHub keeps no "made public on" date,
so the creation date is the closest honest proxy. Ranking by last commit made
the cards churn with every push and kept an old project on the page for as
long as it was being maintained.
"""

from __future__ import annotations

import json
import base64
import os
import re
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from email.message import Message

API ="https://api.github.com"
TIMEOUT = 45
LAST_PAGE = re.compile(r'[?&]page=(\d+)>; rel="last"')


@dataclass(frozen=True)
class Repo:
    name: str
    url: str
    description: str
    topics: tuple[str, ...]
    default_branch: str
    last_commit: str
    languages: dict[str, int] = field(default_factory=dict)
    commits: int = 0   # by the owner, on the default branch
    created_at: str = ""   # ISO timestamp the repository was created

    def language_shares(self) -> dict[str, float]:
        """Each language's share of the repository's bytes, as the Languages tab shows it."""
        total = sum(self.languages.values())
        if not total:
            return {}
        return {name: count / total for name, count in self.languages.items()}

    def significant_languages(self, threshold: float) -> list[str]:
        """Languages holding at least `threshold` of the repository's bytes.

        Below the line sit Alembic's Mako templates, the CSS a Next.js
        starter emits and the 491-byte JavaScript file that rides along with
        a Python project. None of those are stack.
        """
        total = sum(self.languages.values())
        if not total:
            return []
        return [name for name, count in self.languages.items() if count / total >= threshold]


def _request(path: str, token: str | None) -> tuple[object, Message]:
    """The decoded body, and headers that look up without regard to case."""
    headers = {
        "User-Agent": "profile-readme-updater",
        "Accept": "application/vnd.github+json",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(f"{API}{path}", headers=headers)
    with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
        return json.loads(response.read().decode("utf-8")), response.headers


def _get(path: str, token: str | None) -> object:
    return _request(path, token)[0]


def count_from(body: list, link: str) -> int:
    """How many items a one-per-page listing holds.

    With `per_page=1`, the page number of the `rel="last"` link is the
    count, so one request answers what paginating would take hundreds for.
    No Link header means everything fit on the one page.
    """
    last = LAST_PAGE.search(link or "")
    return int(last.group(1)) if last else len(body)


def _commits_by(user: str, name: str, branch: str, token: str | None) -> int:
    body, headers = _request(f"/repos/{user}/{name}/commits?sha={branch}&author={user}&per_page=1", token)
    return count_from(body, headers.get("Link", ""))


def count_public(kind: str, query: str, token: str | None = None) -> int:
    """How many public results a search has, such as every commit by one author."""
    token = token or os.environ.get("GITHUB_TOKEN") or None
    body = _get(f"/search/{kind}?q={query}+is:public&per_page=1", token)
    # A search that timed out still answers, with a total that is too low.
    if body["incomplete_results"]:
        raise RuntimeError(f"GitHub gave up on counting {kind}")
    return body["total_count"]


def fetch_readme(user: str, name: str, token: str | None = None) -> str:
    """The repository's README as text, or an empty string when it has none."""
    token = token or os.environ.get("GITHUB_TOKEN") or None
    try:
        payload = _get(f"/repos/{user}/{name}/readme", token)
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return ""
        raise
    return base64.b64decode(payload["content"]).decode("utf-8", "replace")


def eligible(raw: dict, user: str) -> bool:
    """A repository a visitor can actually open and that is not this page.

    Excluding the profile repository is load-bearing, not tidiness: the
    workflow commits to it, which would otherwise hold it at first place
    forever.
    """
    return (
        not raw.get("private")
        and not raw.get("fork")
        and not raw.get("archived")
        and raw["name"].lower() != user.lower()
    )


def fetch_repos(user: str, token: str | None = None) -> list[Repo]:
    """Every eligible public repository, newest first."""
    token = token or os.environ.get("GITHUB_TOKEN") or None
    listing = _get(f"/users/{user}/repos?type=owner&per_page=100&sort=pushed", token)

    repos: list[Repo] = []
    for raw in listing:
        if not eligible(raw, user):
            continue
        name = raw["name"]
        branch = raw.get("default_branch") or "main"
        try:
            head = _get(f"/repos/{user}/{name}/commits/{branch}", token)
        except urllib.error.HTTPError as exc:
            # 409 is GitHub's "Git Repository is empty": a repository created
            # on the site before its first push. It has no work to show yet,
            # and failing here would stop every other repository's refresh.
            if exc.code == 409:
                continue
            raise
        repos.append(
            Repo(
                name=name,
                url=raw["html_url"],
                description=(raw.get("description") or "").strip(),
                topics=tuple(raw.get("topics") or ()),
                default_branch=branch,
                last_commit=head["commit"]["committer"]["date"],
                languages=_get(f"/repos/{user}/{name}/languages", token),
                commits=_commits_by(user, name, branch, token),
                created_at=raw.get("created_at") or "",
            )
        )

    return rank(repos)


def rank(repos: list[Repo]) -> list[Repo]:
    """Newest repository first, name as the tie-breaker so runs agree."""
    return sorted(repos, key=lambda repo: (repo.created_at, repo.name), reverse=True)
