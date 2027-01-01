"""The report tells the truth about every bar. The GitHub API is faked."""

from __future__ import annotations

import base64
import importlib.util
import sys

import pytest

from conftest import ROOT
from profilegen import github, languages


@pytest.fixture
def run(monkeypatch, tmp_path):
    """Run the script with --write on a folder that already holds a stale bar."""
    spec = importlib.util.spec_from_file_location("update_profile", ROOT / "scripts" / "update-profile.py")
    script = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(script)

    bars = tmp_path / "assets" / "generated" / "languages"
    bars.mkdir(parents=True)
    (bars / "deleted-light.svg").write_text("<svg/>", encoding="utf-8")
    monkeypatch.setattr(script, "ROOT", tmp_path)
    monkeypatch.setattr(script, "BARS", bars)

    def fake_get(path, token):
        if path.startswith("/users/"):
            return [{"name": "code", "html_url": ""}, {"name": "docs-only", "html_url": ""}]
        if path.endswith("/languages"):
            return {"Python": 10} if "/code/" in path else {}
        if path.endswith("/readme"):
            return {"content": base64.b64encode(b"# No bar here").decode()}
        return {"commit": {"committer": {"date": ""}}}

    monkeypatch.setattr(github, "_get", fake_get)
    if hasattr(github, "_commits_by"):
        monkeypatch.setattr(github, "_commits_by", lambda *args: 0)
    monkeypatch.setattr(languages, "fetch_colors", lambda: {"Python": "#3572A5"})

    def call() -> str:
        report = tmp_path / "report.md"
        monkeypatch.setattr(sys, "argv", ["update-profile.py", "--write", "--report", str(report)])
        assert script.main() == 0
        return report.read_text(encoding="utf-8")

    call.bars = bars
    return call


def test_a_repository_without_languages_is_not_asked_for_a_bar(run):
    """No bar is drawn for it, so the snippet would paste a broken image."""
    report = run()
    assert "code-light.svg" in report
    assert "docs-only" not in report


def test_a_deleted_bar_is_reported_as_removed(run):
    report = run()
    assert not (run.bars / "deleted-light.svg").exists()
    redrawn, removed = report.split("**Redrawn**")[1].split("**Removed**")
    assert "deleted" not in redrawn
    assert "assets/generated/languages/deleted-light.svg" in removed
