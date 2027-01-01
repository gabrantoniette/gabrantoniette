"""Shares and colours match the Languages tab."""

from __future__ import annotations

from profilegen import languages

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
    assert languages.ranked({"JavaScript": 2000, "Python": 8000}) == [("Python", 0.8), ("JavaScript", 0.2)]
    assert languages.ranked({}) == []


def test_percent_reads_like_the_languages_tab():
    assert languages.percent(0.8) == "80.0%"
    assert languages.percent(0.0041) == "0.4%"
    assert languages.percent(0.0003) == "<0.1%"
