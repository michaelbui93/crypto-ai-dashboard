from __future__ import annotations

import html
import json
from pathlib import Path

import pandas as pd
import plotly.express as px


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "ai_crypto_scoreboard_v2.csv"
OUTPUT_DIR = ROOT / "site"
HTML_PATH = OUTPUT_DIR / "index.html"
JSON_PATH = OUTPUT_DIR / "dashboard-data.json"

PLOTLY_CDN = "https://cdn.plot.ly/plotly-2.35.2.min.js"

NUMERIC_COLUMNS = [
    "usage_proxy_score",
    "economic_quality_score",
    "token_necessity_score",
    "market_structure_score",
    "execution_credibility_score",
    "core_score",
]

AI_LAYER_TOOLTIP = """
<strong>Energy</strong>: power generation and access that enables AI compute.
<br><strong>Chips</strong>: semiconductors and accelerators that process AI workloads.
<br><strong>Infrastructure</strong>: compute, storage, networking, cloud, and data systems that run AI.
<br><strong>Models</strong>: the intelligence layer where models are trained, tuned, and served.
<br><strong>Applications</strong>: end-user products and workflows built on top of AI capabilities.
<br><br><em>Source: Nvidia's Five Layer Cake</em>
""".strip()

WRAPPER_TOOLTIP = """
Wrapper refers to listed market vehicles such as Exchange Traded Products (ETPs),
Exchange Traded Funds (ETFs), and Exchange Traded Notes (ETNs) that provide public exposure
to an underlying token or basket.
""".strip()


def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    for col in NUMERIC_COLUMNS:
        df[col] = pd.to_numeric(df[col])
    df["has_public_wrapper"] = df["public_fund_trust_etp_etf_inclusion"].eq("Yes")
    return df


def metric_cards(df: pd.DataFrame) -> list[dict[str, str]]:
    top_project = df.sort_values("core_score", ascending=False).iloc[0]
    top_layer = (
        df.groupby("primary_ai_layer", as_index=False)["core_score"]
        .mean()
        .sort_values("core_score", ascending=False)
        .iloc[0]
    )

    return [
        {"label": "Universe", "value": str(len(df)), "note": "Scored AI-crypto projects"},
        {
            "label": "Top Project",
            "value": f'{top_project["symbol"]} ({int(top_project["core_score"])})',
            "note": top_project["project"],
        },
        {
            "label": "Average Score",
            "value": f'{df["core_score"].mean():.1f}',
            "note": "Current dashboard average",
        },
        {
            "label": "Strongest Layer",
            "value": top_layer["primary_ai_layer"],
            "note": f'Avg score {top_layer["core_score"]:.1f}',
        },
        {
            "label": "Public Wrappers",
            "value": str(int(df["has_public_wrapper"].sum())),
            "note": "Trust / ETP / ETF inclusion",
        },
    ]


def build_charts(df: pd.DataFrame) -> dict[str, str]:
    top_scores = df.sort_values("core_score", ascending=True)
    fig_scores = px.bar(
        top_scores,
        x="core_score",
        y="symbol",
        orientation="h",
        color="primary_ai_layer",
        color_discrete_sequence=["#0f766e", "#b45309", "#334155"],
        text="core_score",
        hover_name="symbol",
        title=None,
    )
    fig_scores.update_traces(textposition="outside")
    fig_scores.update_traces(
        hovertemplate="<b>%{y}</b><br>Core Score: %{x}<extra></extra>"
    )
    fig_scores.update_layout(
        height=720,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#f5efe3",
        font=dict(family="IBM Plex Sans, sans-serif", color="#1f2937"),
        margin=dict(l=10, r=20, t=60, b=30),
        legend_title_text="",
        showlegend=False,
        xaxis_title="Core Score",
        yaxis_title="",
    )

    heatmap_df = df[
        [
            "symbol",
            "usage_proxy_score",
            "economic_quality_score",
            "token_necessity_score",
            "market_structure_score",
            "execution_credibility_score",
        ]
    ].set_index("symbol")
    heatmap_df = heatmap_df.rename(
        columns={
            "usage_proxy_score": "Heatmap Score",
            "economic_quality_score": "Economic Quality",
            "token_necessity_score": "Token Necessity",
            "market_structure_score": "Market Structure",
            "execution_credibility_score": "Execution Credibility",
        }
    )
    fig_heatmap = px.imshow(
        heatmap_df,
        text_auto=True,
        aspect="auto",
        color_continuous_scale=["#fff8ef", "#ead8bc", "#c8a46b", "#8f5e25"],
        title=None,
    )
    fig_heatmap.update_traces(
        hovertemplate="<b>%{y}</b><br>%{x}: %{z}<extra></extra>"
    )
    fig_heatmap.update_layout(
        height=700,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#f5efe3",
        font=dict(family="IBM Plex Sans, sans-serif", color="#1f2937"),
        margin=dict(l=10, r=10, t=60, b=20),
        coloraxis_colorbar_title="Score",
    )

    layer_summary = (
        df.groupby("primary_ai_layer", as_index=False)
        .agg(avg_core_score=("core_score", "mean"), project_count=("project", "count"))
        .sort_values("avg_core_score", ascending=False)
    )
    fig_layers = px.scatter(
        layer_summary,
        x="project_count",
        y="avg_core_score",
        size="project_count",
        color="primary_ai_layer",
        text="primary_ai_layer",
        color_discrete_sequence=["#0f766e", "#b45309", "#334155"],
        title=None,
    )
    fig_layers.update_traces(textposition="top center")
    fig_layers.update_traces(
        hovertemplate="<b>%{text}</b><br>Projects: %{x}<br>Average Core Score: %{y:.1f}<extra></extra>"
    )
    fig_layers.update_layout(
        height=520,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#f5efe3",
        font=dict(family="IBM Plex Sans, sans-serif", color="#1f2937"),
        margin=dict(l=10, r=10, t=60, b=30),
        xaxis_title="Projects in Layer",
        yaxis_title="Average Core Score",
        showlegend=False,
    )

    fig_backing = px.scatter(
        df,
        x="market_structure_score",
        y="core_score",
        color="has_public_wrapper",
        symbol="primary_ai_layer",
        size="execution_credibility_score",
        hover_name="symbol",
        hover_data=[
            "primary_ai_layer",
        ],
        title=None,
        color_discrete_map={True: "#0f766e", False: "#d97706"},
    )
    fig_backing.update_traces(
        hovertemplate="<b>%{hovertext}</b><br>Market Structure Score: %{x}<br>Core Score: %{y}<extra></extra>"
    )
    fig_backing.update_layout(
        height=560,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#f5efe3",
        font=dict(family="IBM Plex Sans, sans-serif", color="#1f2937"),
        margin=dict(l=10, r=10, t=60, b=30),
        xaxis_title="Market Structure Score",
        yaxis_title="Core Score",
        legend_title_text="Public Wrapper",
    )

    return {
        "scores": fig_scores.to_html(
            full_html=False, include_plotlyjs=False, config={"displayModeBar": False}
        ),
        "heatmap": fig_heatmap.to_html(
            full_html=False, include_plotlyjs=False, config={"displayModeBar": False}
        ),
        "layers": fig_layers.to_html(
            full_html=False, include_plotlyjs=False, config={"displayModeBar": False}
        ),
        "backing": fig_backing.to_html(
            full_html=False, include_plotlyjs=False, config={"displayModeBar": False}
        ),
    }


def build_table(df: pd.DataFrame) -> str:
    ordered = df.sort_values("core_score", ascending=False).fillna("")
    rows = []
    for _, row in ordered.iterrows():
        wrapper = row["example_wrapper"] or "&mdash;"
        rows.append(
            f"""
            <tr>
              <td>{html.escape(str(row["project"]))}</td>
              <td>{html.escape(str(row["symbol"]))}</td>
              <td>{html.escape(str(row["primary_ai_layer"]))}</td>
              <td>{int(row["core_score"])}</td>
              <td>{html.escape(str(row["top_strength"]))}</td>
              <td>{html.escape(str(row["top_concern"]))}</td>
              <td>{wrapper if wrapper == "&mdash;" else html.escape(str(wrapper))}</td>
            </tr>
            """
        )

    return f"""
    <table class="dashboard-table">
      <thead>
        <tr>
          <th>Project</th>
          <th>Ticker</th>
          <th>AI Layer {tooltip_icon(AI_LAYER_TOOLTIP)}</th>
          <th>Core Score</th>
          <th>Main Strength</th>
          <th>Main Concern</th>
          <th>Wrapper {tooltip_icon(WRAPPER_TOOLTIP)}</th>
        </tr>
      </thead>
      <tbody>
        {"".join(rows)}
      </tbody>
    </table>
    """


def tooltip_icon(text: str) -> str:
    return (
        f'<span class="tooltip-wrap">'
        f'<span class="info-icon" tabindex="0">i</span>'
        f'<span class="tooltip-bubble">{text}</span>'
        f"</span>"
    )


def insight_points(df: pd.DataFrame) -> list[str]:
    top4 = ", ".join(df.sort_values("core_score", ascending=False).head(4)["symbol"].tolist())
    wrappers = df[df["has_public_wrapper"] & (df["core_score"] < df["core_score"].median())][
        "symbol"
    ].tolist()
    app_avg = df.loc[df["primary_ai_layer"] == "Applications", "core_score"].mean()
    infra_avg = df.loc[df["primary_ai_layer"] == "Infrastructure", "core_score"].mean()

    return [
        f"Highest-conviction names are still infrastructure-heavy: {top4}.",
        (
            "The dashboard keeps wrapper exposure separate from the score, and that matters: "
            + (", ".join(wrappers) if wrappers else "few wrapped names")
            + " show why packaging alone should not dominate the ranking."
        ),
        (
            f"Infrastructure still outranks applications on average "
            f"({infra_avg:.1f} vs {app_avg:.1f}), but application-layer names like VIRTUAL are now too central to exclude."
        ),
    ]


def build_html(df: pd.DataFrame) -> str:
    cards = metric_cards(df)
    charts = build_charts(df)
    table_html = build_table(df)
    insights = insight_points(df)

    cards_html = "\n".join(
        f"""
        <article class="metric-card">
          <p class="metric-label">{card["label"]}</p>
          <h3 class="metric-value">{card["value"]}</h3>
          <p class="metric-note">{card["note"]}</p>
        </article>
        """
        for card in cards
    )

    insights_html = "\n".join(f"<li>{point}</li>" for point in insights)
    score_criteria_html = """
    <ul class="criteria-list">
      <li>Usage proxy and evidence of live demand</li>
      <li>Economic quality and monetisation credibility</li>
      <li>Token necessity within the product or network</li>
      <li>Market structure and investability</li>
      <li>Execution credibility, shipping cadence, and product maturity</li>
    </ul>
    <p class="score-example">
      <strong>Example:</strong> A score of <strong>70</strong> suggests a project with credible traction and a defendable use case,
      but still with clear limitations in either monetisation, market structure, or execution depth relative to the strongest names in the universe.
    </p>
    """
    pending_note = (
        "Pending cleanup: reintroduce refined research-note links once the public-facing structure "
        "and copy are finalised."
    )
    ai_layer_legend_html = f"""
    <div class="legend-stack">
      <div class="legend-meta">AI Layer {tooltip_icon(AI_LAYER_TOOLTIP)}</div>
      <div class="legend-items">
        <span class="legend-item"><span class="legend-swatch infrastructure"></span>Infrastructure</span>
        <span class="legend-item"><span class="legend-swatch models"></span>Models</span>
        <span class="legend-item"><span class="legend-swatch applications"></span>Applications</span>
      </div>
    </div>
    """

    return f"""<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Crypto AI Dashboard</title>
    <script src="{PLOTLY_CDN}"></script>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
    <style>
      :root {{
        --bg: #ede4d4;
        --paper: rgba(250, 244, 232, 0.86);
        --paper-strong: #f8f0e0;
        --ink: #1f2937;
        --muted: #5b6470;
        --line: rgba(57, 68, 82, 0.14);
        --teal: #0f766e;
        --amber: #b45309;
        --slate: #334155;
        --shadow: 0 24px 60px rgba(90, 64, 27, 0.14);
      }}

      * {{
        box-sizing: border-box;
      }}

      body {{
        margin: 0;
        color: var(--ink);
        background:
          radial-gradient(circle at top left, rgba(15, 118, 110, 0.12), transparent 30%),
          radial-gradient(circle at top right, rgba(180, 83, 9, 0.12), transparent 28%),
          linear-gradient(180deg, #efe6d7 0%, #e8decd 100%);
        font-family: "IBM Plex Sans", sans-serif;
      }}

      .grain {{
        position: fixed;
        inset: 0;
        pointer-events: none;
        opacity: 0.08;
        background-image:
          linear-gradient(rgba(0, 0, 0, 0.03) 1px, transparent 1px),
          linear-gradient(90deg, rgba(0, 0, 0, 0.03) 1px, transparent 1px);
        background-size: 4px 4px, 4px 4px;
        mix-blend-mode: multiply;
      }}

      .page {{
        max-width: 1280px;
        margin: 0 auto;
        padding: 32px 18px 72px;
      }}

      .hero {{
        position: relative;
        overflow: hidden;
        background: linear-gradient(135deg, rgba(248, 240, 224, 0.96), rgba(242, 232, 214, 0.82));
        border: 1px solid var(--line);
        border-radius: 30px;
        box-shadow: var(--shadow);
        padding: 34px 26px 28px;
      }}

      .hero::after {{
        content: "";
        position: absolute;
        inset: auto -120px -120px auto;
        width: 280px;
        height: 280px;
        border-radius: 50%;
        background: radial-gradient(circle, rgba(15, 118, 110, 0.18), transparent 65%);
      }}

      .eyebrow {{
        margin: 0 0 10px;
        color: var(--teal);
        text-transform: uppercase;
        letter-spacing: 0.12em;
        font-size: 12px;
        font-weight: 600;
      }}

      h1, h2 {{
        font-family: "Cormorant Garamond", serif;
        letter-spacing: -0.02em;
      }}

      h1 {{
        margin: 0;
        font-size: clamp(46px, 8vw, 84px);
        line-height: 0.95;
        max-width: 780px;
      }}

      .hero-grid {{
        display: grid;
        grid-template-columns: 1.5fr 0.9fr;
        gap: 24px;
        align-items: end;
        margin-top: 18px;
      }}

      .hero p {{
        margin: 0;
        color: var(--muted);
        max-width: 760px;
        font-size: 17px;
        line-height: 1.7;
      }}

      .hero-note {{
        border-left: 3px solid var(--amber);
        padding-left: 18px;
      }}

      .metrics {{
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
        gap: 14px;
        margin: 26px 0 36px;
      }}

      .metric-card, .section, .chart-card {{
        background: var(--paper);
        border: 1px solid var(--line);
        box-shadow: var(--shadow);
        backdrop-filter: blur(14px);
      }}

      .metric-card {{
        border-radius: 20px;
        padding: 18px;
      }}

      .metric-label {{
        margin: 0 0 6px;
        font-size: 12px;
        font-weight: 600;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        color: var(--muted);
      }}

      .metric-value {{
        margin: 0;
        font-size: 30px;
        font-family: "Cormorant Garamond", serif;
      }}

      .metric-note {{
        margin: 8px 0 0;
        color: var(--muted);
        font-size: 13px;
      }}

      .story-grid {{
        display: grid;
        grid-template-columns: 1.15fr 0.85fr;
        gap: 18px;
        margin-bottom: 22px;
      }}

      .section {{
        border-radius: 24px;
        padding: 24px;
      }}

      .section h2 {{
        margin: 0 0 12px;
        font-size: 42px;
      }}

      .section p, .section li {{
        color: var(--muted);
        font-size: 15px;
        line-height: 1.7;
      }}

      .section ul {{
        margin: 0;
        padding-left: 18px;
      }}

      .criteria-list {{
        margin: 16px 0 0;
        padding-left: 18px;
      }}

      .criteria-list li {{
        margin-bottom: 4px;
      }}

      .score-example {{
        margin-top: 16px !important;
        padding-top: 14px;
        border-top: 1px solid var(--line);
      }}

      .charts {{
        display: grid;
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 18px;
        margin: 18px 0 22px;
      }}

      .chart-card {{
        border-radius: 24px;
        padding: 16px;
      }}

      .chart-title {{
        margin: 4px 0 14px;
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        gap: 10px;
      }}

      .legend-meta {{
        margin: 0 0 8px;
        display: inline-flex;
        align-items: center;
        gap: 8px;
        color: var(--muted);
        font-size: 12px;
        font-weight: 600;
        letter-spacing: 0.08em;
        text-transform: uppercase;
      }}

      .legend-stack {{
        margin: 0 0 14px;
      }}

      .legend-items {{
        display: flex;
        flex-direction: column;
        gap: 10px;
      }}

      .legend-item {{
        display: inline-flex;
        align-items: center;
        gap: 12px;
        color: var(--ink);
        font-size: 16px;
      }}

      .legend-swatch {{
        width: 18px;
        height: 18px;
        display: inline-block;
        border-radius: 0;
      }}

      .legend-swatch.infrastructure {{
        background: #0f766e;
      }}

      .legend-swatch.models {{
        background: #b45309;
      }}

      .legend-swatch.applications {{
        background: #334155;
      }}

      .chart-title h3 {{
        margin: 0;
        font-size: 22px;
        font-family: "Cormorant Garamond", serif;
      }}

      .subhead-inline {{
        display: inline-flex;
        align-items: center;
        gap: 6px;
        font-size: 12px;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        color: var(--muted);
      }}

      .tooltip-wrap {{
        position: relative;
        display: inline-flex;
        align-items: center;
      }}

      .info-icon {{
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 16px;
        height: 16px;
        border-radius: 999px;
        border: 1px solid rgba(31, 41, 55, 0.25);
        font-size: 10px;
        line-height: 1;
        color: var(--muted);
        background: rgba(255, 255, 255, 0.75);
        cursor: help;
      }}

      .tooltip-bubble {{
        position: absolute;
        left: 50%;
        bottom: calc(100% + 10px);
        transform: translateX(-50%);
        width: min(320px, 70vw);
        padding: 12px 14px;
        border-radius: 14px;
        background: #1f2937;
        color: #f8f0e0;
        font-size: 12px;
        line-height: 1.55;
        box-shadow: 0 16px 40px rgba(15, 23, 42, 0.28);
        opacity: 0;
        visibility: hidden;
        transition: opacity 0.16s ease;
        text-transform: none;
        letter-spacing: normal;
        z-index: 10;
      }}

      .dashboard-table .tooltip-bubble {{
        left: 0;
        top: calc(100% + 10px);
        bottom: auto;
        transform: none;
        width: min(320px, 55vw);
        z-index: 30;
      }}

      .tooltip-wrap:hover .tooltip-bubble,
      .tooltip-wrap:focus-within .tooltip-bubble {{
        opacity: 1;
        visibility: visible;
      }}

      .table-wrap {{
        position: relative;
        overflow-x: auto;
        overflow-y: visible;
      }}

      table.dashboard-table {{
        width: 100%;
        border-collapse: collapse;
      }}

      .dashboard-table th {{
        text-align: left;
        font-size: 12px;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        color: var(--muted);
        padding: 12px 10px;
        border-bottom: 1px solid var(--line);
      }}

      .dashboard-table td {{
        padding: 14px 10px;
        border-bottom: 1px solid rgba(57, 68, 82, 0.08);
        vertical-align: top;
        font-size: 14px;
        color: var(--ink);
      }}

      .pending-note {{
        margin-top: 14px;
        color: var(--muted);
        font-size: 13px;
      }}

      @media (max-width: 980px) {{
        .hero-grid,
        .story-grid,
        .charts {{
          grid-template-columns: 1fr;
        }}

        h1 {{
          font-size: clamp(42px, 14vw, 72px);
        }}
      }}
    </style>
  </head>
  <body>
    <div class="grain"></div>
    <main class="page">
      <section class="hero">
        <p class="eyebrow">Portfolio Research Artifact</p>
        <h1>Crypto AI Dashboard</h1>
        <div class="hero-grid">
          <p>
            A traction-first view of the AI-crypto market, built to separate durable product quality
            from wrapper exposure, venture backing, and narrative heat. This page is exported directly
            from the same dataset that powers the research notebook and scoring model.
          </p>
          <p class="hero-note">
            Snapshot date: April 21, 2026. Universe: 15 scored projects across Infrastructure, Models,
            and Applications.
          </p>
        </div>
      </section>

      <section class="metrics">
        {cards_html}
      </section>

      <section class="story-grid">
        <article class="section">
          <p class="eyebrow">Objective</p>
          <p>
            AI-crypto is one of the noisiest narrative zones in digital assets. This framework applies a
            disciplined, research-led lens to the AI-crypto market by scoring visible traction first and
            then assessing capital backing, wrapper exposure, and market relevance as secondary overlays.
          </p>
          {score_criteria_html}
        </article>

        <article class="section">
          <p class="eyebrow">Current Read</p>
          <h2>Key Insights</h2>
          <ul>
            {insights_html}
          </ul>
        </article>
      </section>

      <section class="charts">
        <article class="chart-card">
          <div class="chart-title">
            <h3>Core Score by Project</h3>
          </div>
          {ai_layer_legend_html}
          {charts["scores"]}
        </article>
        <article class="chart-card">
          <div class="chart-title"><h3>Factor Score Heatmap</h3></div>
          {charts["heatmap"]}
        </article>
        <article class="chart-card">
          <div class="chart-title"><h3>AI Layer Coverage vs Average Score</h3></div>
          {charts["layers"]}
        </article>
        <article class="chart-card">
          <div class="chart-title"><h3>Backing Overlay: Structure vs Score</h3></div>
          {charts["backing"]}
        </article>
      </section>

      <section class="section">
        <p class="eyebrow">Scored Universe</p>
        <h2>Crypto AI</h2>
        <div class="table-wrap">
          {table_html}
        </div>
        <p class="pending-note">{pending_note}</p>
      </section>
    </main>
  </body>
</html>
"""


def export_json(df: pd.DataFrame) -> None:
    clean_df = df.sort_values("core_score", ascending=False).astype(object)
    clean_df = clean_df.where(pd.notna(clean_df), None)
    records = clean_df.to_dict(orient="records")
    payload = {
        "snapshot_date": "2026-04-21",
        "project_count": len(records),
        "projects": records,
    }
    JSON_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    df = load_data()
    html = build_html(df)
    HTML_PATH.write_text(html, encoding="utf-8")
    export_json(df)
    print(f"Exported dashboard HTML to {HTML_PATH}")
    print(f"Exported dashboard JSON to {JSON_PATH}")


if __name__ == "__main__":
    main()
