#!/usr/bin/env python3
"""Draw the profile's header, section titles and illustrations as SVG.

Usage:
    pip install fonttools brotli uharfbuzz
    python scripts/draw-profile.py

Every image comes in light and dark. The ones that carry small text also come
in a narrow version for phones, where the wide one would shrink until nobody
could read it. Run this by hand after changing a text below; no workflow needs
it. The numbers under the snake are not here: `update-profile.py --stats`
draws those.
"""

from __future__ import annotations

import random
from pathlib import Path

from profilegen.lettering import ITALIC, MONO, SANS, THEMES, TITLE, Drawing, width, wrap

ROOT = Path(__file__).resolve().parent.parent
HEADINGS = ROOT / "assets" / "headings"
DRAWINGS = ROOT / "assets" / "drawings"

WIDE, NARROW = 830, 358

SECTIONS = (
    ("About", ""),
    ("Selected work", "the coolest part of all"),
    ("Toolbox", ""),
    ("Contributions", ""),
)

FACTS = (
    ("4+", "years in cloud pipelines, data transformation and data quality"),
    ("50+", "Azure Data Factory pipelines supported in an Intel supply chain project"),
    ("10+", "reports built for end users: executives, business teams, the People team and my own team"),
    (("SAP", "Azure"), "I helped migrate a system from HANA to Azure: building and validating metrics "
                       "across the layers, and monitoring pipelines and master data"),
)


def scattered(art: Drawing, theme: dict, left: float, top: float, w: float, h: float, cols: int, rows: int) -> None:
    """Squares that start out of place and settle into a grid, like data in a pipeline."""
    dice = random.Random(7)
    pitch = w / cols
    side = pitch * 0.72
    settled = 0.62   # share of the columns where the mess ends
    for col in range(cols):
        mess = max(0.0, 1 - col / (cols * settled))
        for row in range(rows):
            if dice.random() < mess * 0.55:
                continue
            x = col * pitch + (dice.random() - 0.5) * pitch * 1.5 * mess + (pitch - side) / 2
            y = (h - rows * pitch) / 2 + row * pitch + (dice.random() - 0.5) * pitch * 2.2 * mess + (pitch - side) / 2
            turn = (dice.random() - 0.5) * 80 * mess
            if mess:
                shade = dice.choices((1, 2, 3, 4), (5, 4, 3, 1))[0]
            else:
                shade = 1 + min(3, int((col / cols - settled) / (1 - settled) * 4))
            art.rect(left + min(max(x, 2), w - side - 2), top + min(max(y, 3), h - side - 3), side, side,
                     theme["cells"][shade], 2.5, turn=turn)


def header(theme: dict, narrow: bool) -> str:
    art = Drawing(NARROW if narrow else WIDE, "From Brazil. Gabriel Antoniette, Data & AI Engineer")
    name, role = (56, 24) if narrow else (76, 28)
    art.text(0, 14, "FROM BRAZIL", MONO, 13 if narrow else 14, theme["accent"], 1.6)
    first = 70 if narrow else 86
    art.text(-2, first, "Gabriel", TITLE, name, theme["ink"], -name * 0.02)
    art.text(-1, first + name, "Antoniette", TITLE, name, theme["ink"], -name * 0.02)
    last = first + name + (38 if narrow else 46)
    art.text(0, last, "Data & AI Engineer", ITALIC, role, theme["muted"])
    if narrow:
        scattered(art, theme, 0, last + 22, 358, 92, 20, 5)
        return art.svg(last + 22 + 92)
    scattered(art, theme, 430, 4, 400, 210, 20, 10)
    return art.svg(last + 12)


def section(number: int, title: str, subtitle: str, theme: dict, narrow: bool = False) -> str:
    index, gap = f"{number:02d}", 14
    left = width(index, MONO, 12) + gap
    end = left + width(title, TITLE, 28)
    after = width(subtitle, ITALIC, 20) if subtitle else 0
    total = max(end, left + after) if narrow or not subtitle else end + gap + after
    art = Drawing(total + 2, f"{title}, {subtitle}" if subtitle else title)
    art.text(0, 28, index, MONO, 12, theme["accent"])
    art.text(left, 28, title, TITLE, 28, theme["ink"])
    if subtitle and narrow:
        art.text(left, 60, subtitle, ITALIC, 20, theme["muted"])
        return art.svg(70)
    if subtitle:
        art.text(end + gap, 28, subtitle, ITALIC, 20, theme["muted"])
    return art.svg(38)


def button(text: str, filled: bool, theme: dict) -> str:
    w = width(text, MONO, 15) + 40
    art = Drawing(w, text)
    if filled:
        art.rect(0, 0, round(w), 44, theme["ink"], 8)
    else:
        art.rect(0, 0, round(w), 44, "none", 8, stroke=theme["muted"])
    art.text(w / 2, 27, text, MONO, 15, theme["page"] if filled else theme["ink"], anchor="middle")
    return art.svg(44)


def facts(theme: dict, narrow: bool) -> str:
    spoken = "; ".join(f"{' to '.join(big) if isinstance(big, tuple) else big}: {text}" for big, text in FACTS)
    art = Drawing(NARROW if narrow else WIDE, spoken)
    cols = 1 if narrow else 2
    gap, size = 40, 36 if narrow else 38
    w = (art.width - gap * (cols - 1)) / cols
    top = 0.0
    for start in range(0, len(FACTS), cols):
        bottom = top
        for col, (big, text) in enumerate(FACTS[start:start + cols]):
            x = col * (w + gap)
            art.rect(x, top, w, 2, theme["ink"])
            if isinstance(big, tuple):
                end = art.text(x, top + 50, big[0], TITLE, size, theme["ink"], -0.4)
                art.arrow(end + 23, top + 38, theme["accent"])
                art.text(end + 46, top + 50, big[1], TITLE, size, theme["ink"], -0.4)
            else:
                art.text(x, top + 50, big, TITLE, size, theme["ink"], -0.4)
            bottom = max(bottom, art.paragraph(x, top + 80, text, SANS, 15, theme["muted"], w, 22))
        top = bottom + 34
    return art.svg(top - 34 + 8)


# Each illustration is a row of three steps, or a column of them on a phone.

def steps(theme: dict, narrow: bool, label: str, names: tuple[str, str, str], heights: tuple[int, int, int], draw) -> str:
    """Lay out three named steps. `draw(art, step, x, y, w, h)` fills each one in."""
    art = Drawing(NARROW if narrow else WIDE, label)
    if narrow:
        pad, column, lane = 16, 100, 36
        total = pad * 2 + sum(heights) + lane * 2
        art.rect(0, 0, art.width, total, theme["panel"], 12)
        x, w, y = pad + column, art.width - pad * 2 - column, pad
        for step, (name, h) in enumerate(zip(names, heights)):
            lines = name.split(" ") if width(name, MONO, 13) > column - 12 else [name]
            if len(lines) > 2:
                lines = [" ".join(lines[:-1]), lines[-1]]
            for number, line in enumerate(lines):
                art.text(pad, y + h / 2 + 5 + (number - (len(lines) - 1) / 2) * 17, line, MONO, 13, theme["muted"])
            draw(art, step, x, y, w, h)
            y += h
            if step < 2:
                art.arrow(x + w / 2, y + lane / 2, theme["accent"], down=True)
                y += lane
        return art.svg(total)

    pad, lane, h = 28, 60, max(heights)
    w = (art.width - pad * 2 - lane * 2) / 3
    total = pad * 2 + 24 + h
    art.rect(0, 0, art.width, total, theme["panel"], 12)
    for step, name in enumerate(names):
        x, y = pad + step * (w + lane), pad + 24
        art.text(x, pad + 10, name, MONO, 13, theme["muted"])
        draw(art, step, x, y, w, h)
        if step < 2:
            art.arrow(x + w + lane / 2, y + h / 2, theme["accent"])
    return art.svg(total)


def card(art: Drawing, theme: dict, x: float, y: float, w: float, h: float) -> None:
    art.rect(x, y, w, h, theme["card"], 8, stroke=theme["line"])


def quote(art: Drawing, theme: dict, text: str, x: float, y: float, w: float, h: float, size: int) -> None:
    card(art, theme, x, y, w, h)
    lines = len(wrap(text, ITALIC, size, w - 30))
    art.paragraph(x + 16, y + h / 2 + size * 0.32 - (lines - 1) * 12.5, text, ITALIC, size, theme["ink"], w - 30, 25)


def expensebot(theme: dict, narrow: bool) -> str:
    def draw(art, step, x, y, w, h):
        if step == 0:
            quote(art, theme, "“Lunch, 32 reais, today”", x, y, w, h, 18 if narrow else 20)
        elif step == 1:
            card(art, theme, x, y, w, h)
            for row, (key, value) in enumerate((("item: ", "lunch"), ("amount: ", "32.00"), ("date: ", "today"))):
                line = y + h / 2 + 5 + (row - 1) * 24
                # the trailing space is not drawn, but it still moves the value along
                art.text(x + 16, line, key, MONO, 14, theme["ink"])
                art.text(x + 16 + width(key, MONO, 14), line, value, MONO, 14, theme["accent"])
        else:
            card(art, theme, x, y, w, h)
            row_h = (h - 16) / 3
            art.rect(x + 8, y + 8 + row_h * 2, w - 16, row_h, theme["ink"], 3)
            for row, (item, amount) in enumerate((("item", "amount"), ("bus", "4.40"), ("lunch", "32.00"))):
                color = theme["page"] if row == 2 else theme["muted"]
                line = y + 8 + row_h * (row + 0.5) + 5
                art.text(x + 18, line, item, MONO, 14, color)
                art.text(x + w - 18, line, amount, MONO, 14, color, anchor="end")

    return steps(theme, narrow,
                 "I write a sentence, the model turns it into item, amount and date, and the code writes the row",
                 ("I write", "The model understands", "The code writes"), (56, 90, 106), draw)


def gateway(theme: dict, narrow: bool) -> str:
    def draw(art, step, x, y, w, h):
        if step == 0:
            quote(art, theme, "One question", x, y, w, h, 18 if narrow else 20)
        elif step == 2:
            quote(art, theme, "The answer, and which model gave it", x, y, w, h, 18 if narrow else 20)
        else:
            row_h = (h - 12) / 3
            for row, (model, state) in enumerate((("1st model", "fails"), ("2nd model", "answers"), ("3rd model", "waits"))):
                top, chosen = y + row * (row_h + 6), row == 1
                if chosen:
                    art.rect(x, top, w, row_h, theme["ink"], 6)
                else:
                    art.rect(x, top, w, row_h, "none", 6, stroke=theme["muted"], dashed=True)
                color = theme["page"] if chosen else theme["muted"]
                art.text(x + 13, top + row_h / 2 + 5, model, MONO, 14, color)
                art.text(x + w - 13, top + row_h / 2 + 5, state, MONO, 14, color, anchor="end")

    return steps(theme, narrow,
                 "The client asks one question, the gateway tries the ranked models until one answers, "
                 "and the client gets the answer and the name of the model",
                 ("Client asks", "Gateway ranks", "Client gets"), (56, 116, 68), draw)


def students(theme: dict, narrow: bool) -> str:
    cols, rows, valid = 14, 6, 0.6574
    counts = (("10,000", "messy rows, as they arrived", "messy rows"),
              ("6,574", "valid under the data contract", "valid rows"),
              ("Vectors", "that train a TensorFlow.js network", "for a neural network"))

    def squares(art, step, x, y, w):
        dice, pitch = random.Random(3), w / cols
        side = pitch * 0.7
        for index in range(cols * rows):
            row, col = divmod(index, cols)
            left, top, turn = col * pitch, row * pitch, 0.0
            if step == 0:
                if dice.random() < 0.1:
                    continue
                left += (dice.random() - 0.5) * pitch * 0.7
                top += (dice.random() - 0.5) * pitch * 0.7
                turn, shade = (dice.random() - 0.5) * 60, dice.choice((1, 2, 3, 4))
            elif index < cols * rows * valid:
                shade = 2 if step == 1 else 4
            elif step == 1:
                shade = 0
            else:
                continue
            left, top = min(max(left, 0), w - side), max(top, 0)
            art.rect(x + left, y + top, side, side, theme["cells"][shade], 1.5, turn=turn)

    names = ("Bronze", "Silver", "Gold")
    label = ("Bronze: 10,000 messy rows. Silver: 6,574 valid under the data contract. "
             "Gold: vectors that train a TensorFlow.js network")
    if narrow:
        art = Drawing(NARROW, label)
        pad, block, lane = 16, 62, 36
        total = pad * 2 + block * 3 + lane * 2
        art.rect(0, 0, NARROW, total, theme["panel"], 12)
        for step, (name, (count, _, short)) in enumerate(zip(names, counts)):
            y = pad + step * (block + lane)
            squares(art, step, pad, y + 3, 132)
            art.text(164, y + 11, name, MONO, 13, theme["muted"])
            art.text(164, y + 37, count, TITLE, 24, theme["ink"])
            art.text(164, y + 58, short, SANS, 14, theme["muted"])
            if step < 2:
                art.arrow(pad + 66, y + block + lane / 2 - 2, theme["accent"], down=True)
        return art.svg(total)

    def draw(art, step, x, y, w, h):
        squares(art, step, x, y, w)
        art.text(x, y + 124, counts[step][0], TITLE, 24, theme["ink"])
        art.paragraph(x, y + 148, counts[step][1], SANS, 14, theme["muted"], w + 24, 19)

    return steps(theme, narrow, label, names, (152, 152, 152), draw)


def closing(theme: dict, narrow: bool) -> str:
    text = "Need someone for your data or AI team?"
    if not narrow:
        art = Drawing(width(text, TITLE, 32) + 2, text)
        art.text(0, 32, text, TITLE, 32, theme["ink"])
        return art.svg(44)
    art = Drawing(NARROW, text)
    last = art.paragraph(0, 28, text, TITLE, 28, theme["ink"], NARROW, 34)
    return art.svg(last + 10)


def main() -> None:
    files: dict[Path, str] = {}
    for theme, colors in THEMES.items():
        for number, (title, subtitle) in enumerate(SECTIONS, 1):
            slug = title.lower().replace(" ", "-")
            files[HEADINGS / f"{slug}-{theme}.svg"] = section(number, title, subtitle, colors)
            if subtitle:
                files[HEADINGS / f"{slug}-narrow-{theme}.svg"] = section(number, title, subtitle, colors, narrow=True)
        files[HEADINGS / f"linkedin-{theme}.svg"] = button("LinkedIn", True, colors)
        files[HEADINGS / f"email-{theme}.svg"] = button("Email", False, colors)
        for suffix, narrow in (("", False), ("-narrow", True)):
            files[HEADINGS / f"header{suffix}-{theme}.svg"] = header(colors, narrow)
            files[HEADINGS / f"closing{suffix}-{theme}.svg"] = closing(colors, narrow)
            for name, draw in (("facts", facts), ("expensebot", expensebot), ("gateway", gateway), ("students", students)):
                files[DRAWINGS / f"{name}{suffix}-{theme}.svg"] = draw(colors, narrow)
    for path, text in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {len(files)} files")


if __name__ == "__main__":
    main()
