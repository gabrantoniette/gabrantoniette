# What updates itself, and what you write

`README.md` is written by hand. No script or workflow edits it.

| What | Holds | Owner |
|---|---|---|
| `assets/headings/` | the header, buttons and section titles | `scripts/draw-profile.py`, run by hand |
| `assets/drawings/` | the facts in About and one illustration per project | `scripts/draw-profile.py`, run by hand |
| `assets/generated/stats*.svg` | repositories, commits, pull requests and top 3 languages | `.github/workflows/update-profile.yml`, once a day |
| `assets/generated/languages/<repo>-*.svg` | one language bar per public repository | `.github/workflows/update-profile.yml` |
| `snake-*.svg` on the `output` branch | the snake on the contribution graph | `.github/workflows/snake.yml` |

## Changing a title or an illustration

GitHub does not load web fonts, so this text is made of images with the
letters drawn as paths. Edit it in `scripts/draw-profile.py`, then run:

```bash
pip install fonttools brotli uharfbuzz
python scripts/draw-profile.py
```

The page is dark for everyone. Each image brings its own background, because a
README cannot choose the visitor's GitHub theme; the text and tables between
the images follow that theme. Visitors who prefer light have a link to
`README-light.md`. The hourly workflow copies every edit of
`README.md` to that page, so never edit the light page by hand.

Files ending in `-narrow` are for phones: the README picks them on screens up
to 600px wide. When you change a text, change its `alt` in `README.md` too.

The fonts are Fraunces, JetBrains Mono and Inter, under the SIL Open Font
License (see `assets/fonts/`).

## The numbers under the snake

They count public work only, so anyone can check them: repositories, commits
and pull requests come from GitHub's search, and each language is its average
share over the public repositories. The workflow recounts them once a day, on
a manual run, and on a push to `main` that touches `scripts/`.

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
python scripts/update-profile.py --stats    # the numbers too, needs the packages above
python -m pytest tests/ -q                  # no network
python scripts/check-readme-links.py        # every image still responds
```
