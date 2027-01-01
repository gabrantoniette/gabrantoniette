"""Fixtures for the profile generator tests.

Everything here is local. The tests never reach the network and never need a
token, because every renderer takes plain data and returns a string.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from profilegen import github  # noqa: E402



def make_repo(
    name: str = "demo",
    description: str = "",
    topics: tuple[str, ...] = (),
    languages: dict[str, int] | None = None,
    last_commit: str = "2026-09-22T00:00:00Z",
    commits: int = 0,
    created_at: str = "2026-09-22T00:00:00Z",
) -> github.Repo:
    return github.Repo(
        name=name,
        url=f"https://github.com/gabrantoniette/{name}",
        description=description,
        topics=topics,
        default_branch="main",
        last_commit=last_commit,
        languages=languages or {},
        commits=commits,
        created_at=created_at,
    )
