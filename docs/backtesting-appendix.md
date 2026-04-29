# Backtesting Appendix

## Goal

This framework is a `research product`, not a trading model. The point of backtesting is to check whether the scoreboard behaves sensibly, not to manufacture false precision.

The right standard is:

- do higher-ranked projects show better `forward quality and resilience`?
- does the model avoid obvious false positives?
- does the `backing overlay` help explain outcomes without contaminating the core rank?

## Monthly Backtesting Process

For each refresh, save the dated scoreboard and run the following checks:

1. `Snapshot ranking test`
   Score the universe on date `T0`, then compare the top quartile, middle cohort, and bottom cohort after `30 / 90 / 180 days`.
2. `Resilience test`
   Check which names suffered the worst impairments after the score date:
   severe relative drawdowns, major exploit fallout, product inactivity, or clear liquidity deterioration.
3. `Follow-through test`
   Check whether higher-ranked names were more likely to ship meaningful product updates, expand integrations, or show improved usage surfaces.
4. `Narrative-vs-reality test`
   Check whether heavily funded or wrapped names with lower core scores closed the gap later, or whether the market simply packaged them faster than fundamentals improved.
5. `False-positive review`
   Revisit the top-ranked names and identify misses honestly.

## Starter Historical Sanity Checks

These are not full systematic backtests yet. They are `historical case checks` that test whether the framework’s logic makes sense against real market events.

### Snapshot A: Wrapper Launch Does Not Equal Resilience

**Date anchor:** `September 16, 2025`

This is the inception date shown on the 21Shares `AFET` page for the Artificial Superintelligence Alliance ETP.

**What happened next**

As of `April 14, 2026`, the same AFET page showed the product still down materially since inception.

**Why it matters**

This is exactly why `fund wrapper exposure` is kept out of the core score. A public ETP is a meaningful validation signal, but it is not enough on its own to demonstrate resilient product traction or superior investment quality.

**Framework takeaway**

- wrapper presence should improve the `context` around a name
- wrapper presence should not automatically improve the `rank`

**Sources**

- [21Shares AFET](https://www.21shares.com/product/afet)

### Snapshot B: Funding With Product Follow-Through

**Date anchor:** `March 5, 2024`

That is the publicly reported Series A financing date for `io.net`.

**What happened next**

By 2026, io.net was not just a funding story. Its docs showed:

- public cluster pages
- daily compute-hour visibility
- productized decentralized GPU deployment
- confidential inference features

This is the kind of follow-through the scoreboard is meant to reward over time.

**Framework takeaway**

`Funding matters more when it clearly turns into public product surfaces and observable usage infrastructure.`

**Sources**

- [io.net getting started docs](https://io.net/docs/guides/getting-started)
- [io.net explorer clusters page](https://io.net/docs/guides/explorer/clusters-page)
- [io.net confidential inference](https://io.net/docs/guides/confidential-inference/overview)
- [io.net Series A coverage](https://www.chaincatcher.com/en/article/2116158)

### Snapshot C: Strategic Capital Converting Into Distribution

**Date anchor:** `September 27, 2022`

That is the public strategic funding announcement date for `Space and Time`, led by Microsoft M12.

**What happened next**

By `January 8, 2026`, Grayscale was publicly listing a `Grayscale Space and Time Trust`, giving the asset a clearer institutional distribution path than many AI-crypto peers.

This does not prove top-tier traction by itself, but it does show a credible path from:

- strategic funding
- product development
- institutional packaging

**Framework takeaway**

The model should treat this as a positive `distribution and credibility` signal, while still requiring stronger current usage proof before pushing the name into the top tier.

**Sources**

- [TechCrunch on Space and Time funding](https://techcrunch.com/2022/09/27/microsofts-m12-led-20m-investment-in-web3-platform-space-and-time/)
- [Space and Time official site](https://www.spaceandtime.io/)
- [Grayscale Space and Time Trust](https://www.grayscale.com/funds/grayscale-space-and-time-trust)

### Snapshot D: Mindshare And Ecosystem Importance Are Not Enough

**Date anchor:** `April 2026`

By April 2026, both [cookie.fun](https://agents.cookie.fun/) and CoinGecko’s [AI Agents category](https://www.coingecko.com/en/categories/ai-agents) still placed `Virtuals` among the most important live AI-agent market names.

**What happened next**

That made `Virtuals` too important to leave out of the universe, but it did not justify ranking it like the strongest infra names. Secondary coverage highlighted a sharp revenue drop from the late-2025 peak, which is exactly the kind of tension the model is supposed to surface.

**Why it matters**

This is the cleanest example of why `market relevance` should help define the universe while `core score` should still discipline the ranking.

**Framework takeaway**

- attention and ecosystem centrality can justify inclusion
- attention alone should not overpower weaker economic quality

**Sources**

- [cookie.fun](https://agents.cookie.fun/)
- [CoinGecko AI Agents category](https://www.coingecko.com/en/categories/ai-agents)
- [Panoptic Protocol research on Virtuals](https://panopticprotocol.com/research-virtuals-protocol-2026.html)

## Optional Price Appendix

Price should remain secondary, but a simple appendix is still useful:

- build an equal-weight basket of the `top quartile`
- build an equal-weight basket of the `bottom cohort`
- compare `30 / 90 / 180 day` forward performance
- keep language descriptive, not statistical

The most important thing is not to overclaim. With a small universe and a theme-driven market, the price appendix is best used as `supporting evidence`, not as the primary proof that the framework works.

## Acceptance Criteria For Future Refreshes

The framework is behaving as intended if, over multiple refreshes:

- higher-ranked names generally show better product follow-through
- the model avoids obvious narrative traps
- heavily backed names do not automatically dominate the table
- score changes are explainable by real public information, not arbitrary analyst mood

## Current Bottom Line

The early evidence already supports the core design choice:

`capital and wrappers are useful signals, but they are not strong enough to replace a traction-first ranking framework.`
