<!-- codex(2026-05-27): add detailed source and verification playbook for the Polymarket research skill. -->

# Research Playbook

## Source Ladder

Use the strongest available source first:

1. Primary: Polymarket market page, official docs/help/blog/API pages, official event source, regulator/court/government records, official company/project announcements.
2. Maintainer evidence: official GitHub orgs/repos, release notes, package registries, changelogs, issue tracker responses by maintainers.
3. Reputable secondary: established financial, political, sports, weather, crypto, or technology news sources with dates and named authors.
4. Public social signal: X/Twitter, Reddit, public Discord/Telegram excerpts, newsletters, podcasts, influential community posts.
5. Aggregators and snippets: use only for discovery unless the underlying source can be opened and verified.

Do not use social posts as the sole proof for a factual claim unless the claim is specifically about social sentiment.

## Search Patterns

Start broad, then verify with primary sources:

- `site:polymarket.com <topic>`
- `site:docs.polymarket.com <api or market term>`
- `site:help.polymarket.com <rule or policy>`
- `Polymarket <topic> resolution criteria`
- `Polymarket <topic> official source`
- `github polymarket <api client or repo term>`
- `site:github.com polymarket clob gamma api sdk`
- `"<market title>" Polymarket`
- `"<topic>" Polymarket Twitter OR X`
- `"<topic>" Polymarket Reddit`

When researching a specific market, capture:

- Market URL and slug
- Full question/title
- Outcomes
- Close/end date and current status
- Resolution criteria
- Canonical resolution source
- Volume/liquidity/spread if visible
- Any ambiguity, edge cases, or dispute risk

## Social-Media Review

For every meaningful social signal, record:

- Platform, account/community, and public URL
- Timestamp or publication date
- Stated claim or narrative
- Apparent reach if available
- Whether it is firsthand, expert commentary, rumor, coordination, or reaction
- How it could affect market discovery, latency, or pricing

Prefer public pages that do not require login. If a platform blocks access, say so and avoid pretending to have reviewed it.

## GitHub And Software Review

Inspect GitHub and package sources for:

- Official vs third-party ownership
- Latest commit and latest release dates
- Open issues/PRs related to API breakage, auth, rate limits, order placement, market data, or websockets
- README setup accuracy and examples
- License, security notices, dependency health, and archived/deprecated status
- Whether the authorized project already uses the API or package

For implementation impact in the authorized project, also search the repo with `rg` for relevant terms such as `polymarket`, `gamma`, `clob`, `slug`, `market`, `resolution`, and API endpoint names before proposing code changes.

## Verification And Confidence

Use confidence labels:

- High: primary source directly supports the claim and timing is current.
- Medium: reliable secondary source plus supporting evidence, or primary source is current but leaves one material ambiguity.
- Low: social/secondary evidence only, old source, inaccessible primary source, or unresolved conflict.

When evidence is incomplete, state what would change the conclusion.

## Safety Boundary

Do not:

- Place orders, change live services, restart VPS services, or deploy as part of research.
- Present a social trend as a trading edge without backtest or dry-run evidence.
- Recommend live-money action from research alone.
- Bypass login walls, scrape private communities, or use non-public information.
