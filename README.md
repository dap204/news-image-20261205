# News Image — 5 December 2026

A make.fun bounty entry (`news-image-20261205`): one 1024×1024 image that sums up
the world news of Saturday, 5 December 2026.

## What is in the image

- Masthead naming the day: Saturday, 5 December 2026.
- Lead story: "Bitcoin sinks to $40,800", with a price chart.
- Five story cards: Kyiv strikes, the Fujian tunnel fire, Gambia's presidential
  vote, the Hasan execution, and India's rate hike.
- A dense wire of 34 one-line dated reports from every region.

Total: 40 dated items (1 lead + 5 cards + 34 wire).

## How it runs

`main.ts` copies the bundled `entry.png` to `MAKEFUN_OUTPUT_DIR` (default
`/output`). The image is drawn by `build_image.py` (Python + Pillow); story and
wire text live in the `LEAD`, `CARDS`, and `WIRE` data blocks at the top of that
script so facts can be refreshed without touching the layout code.

## Licence

MIT — see `LICENSE`.
