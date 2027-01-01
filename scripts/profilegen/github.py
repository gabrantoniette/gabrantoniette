"""Read the owner's public repositories and the languages in each one."""

from __future__ import annotations

import base64
import json
import os
import urllib.error
import urllib.request
from dataclasses import dataclass, field

API = "https://api.github.com"
TIMEOUT = 45


@dataclass(frozen=True)
class Repo:
    name: str
    languages: dict[str, int] = field(default_factory=dict)   # bytes of code in each


def _get(path: str, token: str | None) -> object:
    headers = {
        "User-Agent": "profile-readme-updater",
        "Accept": "application/vnd.github+json",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(f"{API}{path}", headers=headers)
    with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
        return json.loads(response.read().decode("utf-8"))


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
    """A repository a visitor can open, other than the profile itself."""
    return (
        not raw.get("private")
        and not raw.get("fork")
        and not raw.get("archived")
        and raw["name"].lower() != user.lower()
    )


def fetch_repos(user: str, token: str | None = None) -> list[Repo]:
    """Every eligible public repository, by name."""
    token = token or os.environ.get("GITHUB_TOKEN") or None
    listing = _get(f"/users/{user}/repos?type=owner&per_page=100&sort=full_name", token)

    repos: list[Repo] = []
    for raw in listing:
        if not eligible(raw, user):
            continue
        try:
            repos.append(Repo(raw["name"], _get(f"/repos/{user}/{raw['name']}/languages", token)))
        except urllib.error.HTTPError as exc:
            # 409 is GitHub's "Git Repository is empty": a repository created
            # on the site before its first push. Failing here would stop every
            # other repository's refresh.
            if exc.code != 409:
                raise
    return repos
