---
name: polymarket-deep-research
description: Deep research workflow for Polymarket, Pollymarket, prediction-market, and prediction-market strategy topics. Use this whenever the user asks to research a Polymarket market, event, source, API, GitHub repo, social-media narrative, competitor, trading angle, project-success risk, or "deep research" topic connected to the user's question. Always gather current evidence from trusted sources, social media, and GitHub before giving conclusions.
---

<!-- codex(2026-05-27): create reusable Polymarket deep research skill for Claude Desktop and project use. -->

# Polymarket Deep Research

Use this skill to produce evidence-grounded research for the user's research decision. Treat "pollymarket" as a likely typo or alias for Polymarket unless the user says otherwise.

## Core Rules

- Browse live sources before making claims. If web access is unavailable, say the research cannot be completed reliably and provide only a preparation checklist.
- Use exact dates and source timestamps. Do not rely on stale memory for platform rules, API details, market state, or public figures.
- Separate evidence from inference. Label social-media observations as sentiment or narrative evidence, not truth.
- Prefer primary and authoritative sources: Polymarket docs/blog/help/API, market pages, official project or regulator pages, court/government/event source material, reputable news, and maintained GitHub repositories.
- Include direct links for important claims. Cite the source that proves the claim, not a page that merely repeats it.
- Do not approve, place, or imply approval for real-money trades. Research can recommend investigations or dry-run tests, but real-money action requires explicit user approval.

## Workflow

1. Clarify the target.
   - If the topic is broad, research the market's decision-relevant implications by default.
   - Ask one concise clarifying question only when the user request is too ambiguous to identify the market, event, repo, or decision.

2. Build a source map.
   - Trusted sources: official Polymarket pages/docs, event-resolution source material, regulators, primary data providers, reputable news, and official org announcements.
   - Social sources: X/Twitter, Reddit, Discord/Telegram only if public, creator newsletters, podcasts, and community posts. Record handle/account, date, reach if visible, and why it matters.
   - GitHub/software sources: official Polymarket repositories, SDKs, API clients, third-party integrations, issues, releases, commit recency, package versions, and license/security signals.

3. Triangulate.
   - Do not accept a claim until it is supported by a primary source or multiple independent sources.
   - If sources conflict, show the conflict with dates and explain which source is more authoritative.
   - For markets, verify title, slug/link, resolution criteria, close date, liquidity/volume if available, and the canonical resolution source.

4. Evaluate research and implementation implications.
   - Market fit: clarity, tradability, resolution reliability, liquidity, spread, fee/slippage exposure, and event timing.
   - Signal value: whether social attention, source velocity, or GitHub/API activity can improve discovery, pricing, routing, or risk checks.
   - Implementation risk: API stability, SDK maintenance, rate limits, auth requirements, data latency, schema changes, and repo health.
   - Operational risk: compliance, account access, VPS/service impact, data isolation, and whether a finding belongs in dry-run only.

5. Produce a decision-ready report.
   - Use concise bullets and links.
   - Give confidence levels with reasons.
   - End with concrete next actions for the project, separating "research next", "code/test next", "dry-run next", and "do not use for live money yet".

## Supporting References

- Read `references/research-playbook.md` for the detailed source checklist, search patterns, GitHub checks, and verification ladder.
- Read `references/report-template.md` when the user asks for a written report or when findings will be handed to Claude, Codex, or the user for follow-up.
