# Crypto AI Dashboard

This repo packages a publishable first version of the `AI-Crypto Traction Scoreboard v2`:

- a current-score snapshot for a focused AI-crypto universe
- a methodology note that explains scoring, backing overlays, and market screening
- a flagship memo with the main takeaways
- a backtesting appendix with research-grade sanity checks
- an AI stack mapping note that places projects into `Energy`, `Chips`, `Infrastructure`, `Models`, and `Applications`

## File Map

- [data/ai_crypto_scoreboard_v2.csv](data/ai_crypto_scoreboard_v2.csv)
- [notebooks/ai_crypto_dashboard.ipynb](notebooks/ai_crypto_dashboard.ipynb)
- [scripts/export_dashboard.py](scripts/export_dashboard.py)
- [site/index.html](site/index.html)
- [docs/methodology.md](docs/methodology.md)
- [docs/flagship-memo.md](docs/flagship-memo.md)
- [docs/backtesting-appendix.md](docs/backtesting-appendix.md)
- [docs/ai-stack-mapping.md](docs/ai-stack-mapping.md)
- [docs/portfolio-website-plan.md](docs/portfolio-website-plan.md)

## Snapshot

This version reflects a `research snapshot dated April 21, 2026`.

The universe intentionally stays narrow, but it now cross-references the scored list against public market screens such as [cookie.fun](https://agents.cookie.fun/) and CoinGecko’s [AI Agents category](https://www.coingecko.com/en/categories/ai-agents). That change pulls `Virtuals` and `Venice` into the main table because they are too central to current AI-crypto market structure to remain outside the scored universe.

## Quick Take

The strongest current blend of traction and investability is concentrated in infrastructure-heavy names:

- `TAO`
- `RENDER`
- `GRT`
- `AKT`

The most important current pattern is that `institutional wrappers, venture backing, and social mindshare help with validation, but they do not reliably signal resilient performance on their own`. That is why the model keeps the backing overlay separate from the core score and treats market-screening sources as an inclusion aid rather than a ranking input.

## How To Use

Use the CSV as the base table for a Notion page, Google Sheet, or Substack chart. Use the memo as the long-form research piece, the AI-stack note to explain the layer thesis, and the backtesting appendix to show that the framework is falsifiable rather than just narrative-driven.

To publish a web-ready version, run `python3 scripts/export_dashboard.py`. That will generate a self-contained HTML page at [site/index.html](site/index.html) and a reusable JSON export at [site/dashboard-data.json](site/dashboard-data.json).
