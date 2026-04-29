# Methodology

## Objective

This framework ranks `AI-crypto` projects on `current traction and investability`, then layers on separate views for:

- `capital and distribution`
- `AI stack location`
- `moat quality`

The key design choice is simple:

- `core score` measures what the project appears to be doing now
- `backing overlay` measures who has funded, packaged, or distributed it
- `AI layer + moat` explains where the project sits in the stack and why it might persist

That separation matters because the current market still over-rewards `narrative validation` relative to `observable usage quality`.

## Universe Design

This version covers `15` names across four operating buckets:

- `Decentralized compute`: TAO, AKT, RENDER, FIL, IO, ATH
- `AI and data infrastructure`: GRT, SXT, MASA, VVV
- `Agent economy and applications`: OLAS, ASI, VIRTUAL
- `AI-linked protocol and app layer`: NEAR, IP

Names were preferred when they met at least two of the following:

- public product documentation
- a credible AI-related use case beyond a ticker-label narrative
- some public capital or wrapper evidence
- enough public material to explain the score in an interview or public memo

## Market Cross-Reference Screen

The scored universe is not built from fundamentals alone. It is also screened against `where the market is actually paying attention`.

This version explicitly cross-references the research universe against:

- [cookie.fun](https://agents.cookie.fun/)
- CoinGecko’s [AI Agents category](https://www.coingecko.com/en/categories/ai-agents)

That screen changes the output in two ways:

- `Virtuals` moves into the scored universe because it remains one of the clearest application-layer centers of gravity in the current agent market.
- `Venice` moves into the scored universe because it is one of the more legible tokenized inference products linking AI API usage to onchain economics.

Important constraint:

High mindshare is an `inclusion signal`, not a `scoring advantage`.

## Core Score

The weighted score is unchanged from the original plan:

- `Usage proxy` 25%
- `Economic quality` 25%
- `Token necessity` 20%
- `Market structure` 15%
- `Execution credibility` 15%

Each factor is scored from `1` to `5`.

Formula:

```text
core_score =
((usage * 25) +
 (economic * 25) +
 (token_necessity * 20) +
 (market_structure * 15) +
 (execution * 15)) / 5
```

That creates a `0-100` score.

## Factor Rubric

### Usage proxy

- `1`: mostly theme-driven, weak public evidence of live usage
- `3`: clear product, some credible public usage surfaces, but incomplete transparency
- `5`: repeated public evidence of live demand, activity, or workload usage

### Economic quality

- `1`: monetization path is unclear or mostly hypothetical
- `3`: monetization exists but is early, volatile, or hard to normalize
- `5`: recurring, credible economic capture is visible and strategically relevant

### Token necessity

- `1`: token looks mostly promotional or replaceable
- `3`: token has a role, but the product could likely function without it
- `5`: token is central to gas, staking, security, access, or network coordination

### Market structure

- `1`: fragile liquidity, heavy overhang, or structurally weak packaging
- `3`: mixed setup with visible strengths and visible risks
- `5`: relatively cleaner liquidity, distribution, and investability

### Execution credibility

- `1`: weak shipping cadence or mostly narrative-level communication
- `3`: active and improving, but not clearly best-in-class
- `5`: strong public shipping cadence, serious docs, credible distribution, and sustained product focus

## Capital And Distribution Overlay

The overlay is `not scored`.

It is shown separately with these fields:

- `last known round type`
- `named investors or strategic backers`
- `date of latest disclosed round`
- `public fund / trust / ETP / ETF inclusion`
- `example wrapper`
- `backing confidence`

### Backing Confidence Labels

- `confirmed`: public confirmation from an issuer page, project announcement, or clearly attributable source
- `partially confirmed`: credible but incomplete confirmation, often because the cleanest record is a database or secondary source
- `not independently confirmed`: discovery signal exists, but a clean confirmation was not used in this version

## AI Stack Mapping

This version uses Jensen Huang’s simple stack framing:

- `Energy`
- `Chips`
- `Infrastructure`
- `Models`
- `Applications`

Most crypto-native projects in this universe do `not` directly own the `Energy` or `Chips` layers. They are better understood as:

- indirect beneficiaries of AI compute scarcity
- coordination, marketplace, or financing layers built on top of off-chain hardware

So the scored universe clusters mainly in:

- `Infrastructure`
- `Models`
- `Applications`

Examples:

- `AKT`, `RENDER`, `IO`, `ATH`, `GRT`, `SXT`, and `FIL` are primarily `Infrastructure`
- `TAO`, `VVV`, and parts of `ASI` fit best in `Models`
- `VIRTUAL`, `OLAS`, and `IP` are closer to `Applications`

Each row therefore includes:

- `primary_ai_layer`
- `layer_fit_note`
- `moat_summary`

## Source Hierarchy

Funding discovery was guided by:

- [CryptoRank funding rounds](https://cryptorank.io/funding-rounds)
- [CRYPTO fundraising](https://crypto-fundraising.info/)

Market relevance discovery was guided by:

- [cookie.fun](https://agents.cookie.fun/)
- CoinGecko [AI Agents category](https://www.coingecko.com/en/categories/ai-agents)

Important capital claims were then anchored to:

- official project pages
- official issuer pages for trusts / ETPs / funds
- project or investor announcements
- strong secondary coverage when public primary evidence was less convenient to surface quickly

The scoreboard favors `linkable public evidence` over hidden or paid data. If a cleaner source was not easily reproducible, the row uses a lower backing-confidence label instead of pretending the data is cleaner than it is.

## Interpretation Rules

The scoreboard should be read in this order:

1. `core score`
2. `top strength / top concern`
3. `AI layer + moat`
4. `backing overlay`

The correct questions are:

- `Which projects appear to be building durable AI-crypto infrastructure, model access, or applications?`
- `Which ones have capital support that is actually being translated into product and distribution?`
- `Which ones are mainly benefiting from packaging, wrappers, or social mindshare?`

## Current Read Of The Market

This version reflects a market where:

- capital and wrappers are becoming more visible in AI-crypto
- compute and data infrastructure still look more defensible than broad agent narratives
- application-layer winners like `Virtuals` matter too much to ignore
- inference-access products like `Venice` are important because they tie token design more directly to actual AI API consumption

That is why the model still favors `compute`, `data`, and `infrastructure with visible shipping`, while widening the universe to include the most relevant application and model-access names currently shaping the market conversation.
