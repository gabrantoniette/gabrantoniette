# What updates itself, and what you write

`README.md` is written by hand. No script or workflow edits it.

| What | Holds | Owner |
|---|---|---|
| `assets/headings/` | the header and section titles | `scripts/draw-headings.py`, run by hand |
| `assets/generated/languages/<repo>-*.svg` | one language bar per public repository | `.github/workflows/update-profile.yml` |
| `snake-*.svg` on the `output` branch | the snake on the contribution graph | `.github/workflows/snake.yml` |

## Changing a title

GitHub does not load web fonts, so titles are images with the letters drawn as
paths. Edit the text in `scripts/draw-headings.py`, then run:

```bash
pip install fonttools brotli uharfbuzz
python scripts/draw-headings.py
```

The fonts are Fraunces and JetBrains Mono, under the SIL Open Font License
(see `assets/fonts/`).

In the README, a section title carries its text twice:

```html
<h2><picture>…<img src="assets/headings/about-light.svg" alt="About"></picture><rp>About</rp></h2>
```

`alt` is what a screen reader says. `<rp>` is what GitHub builds the section's
link from, such as `github.com/gabrantoniette#about`; browsers never show it.
Without it the link is empty, because GitHub ignores the text of an image.

## The language bar in each project's README

Each public repository gets a bar drawn like its *Languages* tab, in light and
dark. The project's README embeds it from the raw URL on this repository's
`main`:

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/gabrantoniette/gabrantoniette/main/assets/generated/languages/REPO-dark.svg">
  <img src="https://raw.githubusercontent.com/gabrantoniette/gabrantoniette/main/assets/generated/languages/REPO-light.svg" alt="Languages in REPO, by share of code">
</picture>
```

The workflow runs every hour, on demand, and on a push to `main` that touches
`scripts/` or the workflow. It opens a pull request only when a bar changed,
merges it itself, and its description lists any project whose README lacks the
bar.

## Running it yourself

```bash
python scripts/update-profile.py            # dry run, prints the report
python scripts/update-profile.py --write    # apply it
python -m pytest tests/ -q                  # no network
python scripts/check-readme-links.py        # every image still responds
```
