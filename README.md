# world-today-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/bintangputra777/world-today-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/bintangputra777/world-today-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A one-page newspaper that sums up the world's news of Sunday, 29 November 2026 in a single image: Taiwan's local elections and nuclear referendum, Ukraine's overnight strikes on Russian oil and chemical plants, Myanmar airstrikes on a wedding and a market, Amazon workers striking in 20+ countries, and two killed in Gaza as the ceasefire strains.

Built for make.fun's ["Sum up 29 November's world news in one image"](https://make.fun/bounty/news-image-20261129) bounty ($100 in USDC).

Try make.fun yourself: https://make.fun/?ref=gr3weejb&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129

## How it runs

The image is pre-rendered by `scripts/render.py` (Python + Pillow) and shipped as `assets/entry.png`. The entrypoint `main.ts` (Node 22, no network) copies that image to the output directory and verifies the copy's SHA-256 matches the original, so both grader runs write identical bytes.

```sh
python3 scripts/render.py   # re-render assets/entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Files

- `main.ts` — entrypoint: copies `assets/entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`) and verifies its SHA-256.
- `assets/entry.png` — the rendered front page, 1024×1024 PNG.
- `scripts/render.py` — draws the newspaper page (masthead, five stories, footer).
- `DOSSIER.md` — the five stories and their sources.
- `LICENSE` — MIT.

## The five stories

1. **Taiwan** — DPP doubles local wins; voters back nuclear power's return.
2. **Ukraine** — Overnight drones hit Russian oil and chemical plants.
3. **Myanmar** — Airstrikes kill at least 30 at a wedding venue and a market.
4. **Labour** — Amazon workers strike in 20+ countries on the Black Friday weekend.
5. **Gaza** — Two killed as ceasefire violations continue.

See `DOSSIER.md` for the full summaries and sources.
