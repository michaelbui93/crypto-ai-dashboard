# Portfolio Website Integration

## Best Structure

The cleanest setup is:

1. `CSV` as the source of truth
2. `Jupyter notebook` as the analysis and chart-generation layer
3. `Portfolio website` as the presentation layer

That keeps the project easy to maintain. You update one CSV, rerun one notebook, and refresh the website visuals.

## Recommended Build Path

### Option 1: Static Portfolio Site

Best for a first public project.

- Build a simple personal site in `Next.js`, `Astro`, or even a static Notion/Super page
- Export notebook charts as HTML or PNG
- Create one page called `Crypto AI Dashboard`
- Include:
  - a short thesis
  - 3-4 headline charts
  - a filtered project table
  - links to the methodology and memo

Why this is best:

- easy to share in applications
- mobile-friendly
- looks more polished than a raw notebook
- lets you keep the research artifact and the public-facing page separate

### Option 2: Publish The Notebook Directly

Fastest but less polished.

- Export the notebook to HTML with `jupyter nbconvert`
- Host that HTML on GitHub Pages or link it from your portfolio

Why this helps:

- shows analytical workflow
- no frontend build required

Why it is weaker:

- notebook UX is less portfolio-friendly
- less control over layout and narrative

## Recommended Portfolio UX

Your portfolio page should feel like a mini research product, not just a code demo.

Suggested page sections:

- `Hero`
  - one-line thesis on AI-crypto market structure
- `Why This Exists`
  - explain the problem: too much narrative, not enough disciplined scoring
- `Dashboard`
  - top-ranked projects
  - factor heatmap
  - AI layer map
  - backing overlay chart
- `Key Insights`
  - 3 short bullet takeaways
- `Methodology`
  - link to full methodology note
- `Research Notes`
  - link to memo and backtesting appendix

## Practical Integration Pattern

The easiest technical workflow is:

1. keep updating [data/ai_crypto_scoreboard_v2.csv](../data/ai_crypto_scoreboard_v2.csv)
2. rerun [notebooks/ai_crypto_dashboard.ipynb](../notebooks/ai_crypto_dashboard.ipynb)
3. run `python3 scripts/export_dashboard.py`
4. publish [site/index.html](../site/index.html) directly or embed its charts into your website

That export step also writes [site/dashboard-data.json](../site/dashboard-data.json), which makes it easier to migrate later to a custom portfolio frontend.

## What To Build Next

If you want this to become a strong portfolio project, the best next implementation step is now:

- keep the notebook as the research workspace
- use the exporter as the publishing layer
- either host `site/index.html` directly or port `site/dashboard-data.json` into a personal website later

That gives you both a serious analyst artifact and a polished portfolio presentation layer.
