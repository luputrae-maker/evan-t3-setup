---
name: accessibility-audit
description: "Audit a web UI for WCAG 2.2 A/AA gaps using real-browser axe scans plus keyboard, focus, screen-reader and visual checks. Use for accessibility audits or fixing a11y findings; reports gaps and never certifies conformance."
license: MIT
---

# accessibility-audit

Use this guide for accessibility-focused review; complement web-design-guidelines and webapp-testing, not a regex scanner.

1. Agree scope: pages, complete flows, states, browser/AT versions, target WCAG version/level and exclusions. Source review alone is preliminary. No legal certification.
2. Use an already-installed project-local axe/Playwright integration or browser axe DevTools, on authorized local targets. Read references/browser-axe.md. Test initial and expanded/error/loading/modal states. Save violations AND incomplete/manual-review results; a crash or zero matched nodes is not a pass. No CDN injection, uploads, package or browser installation without permission.
3. Keyboard: Tab/Shift+Tab in logical order, Enter/Space on native controls, arrows within composite widgets, Escape/close behavior, focus visible and not fully obscured, focus entry/containment/return for modal dialogs, skip link and no inescapable traps. An intentional modal trap must have an accessible exit.
4. Real screen reader: VoiceOver+Safari or an agreed NVDA/browser combination. Verify names, roles, states, headings, landmarks, form errors, live status and reading order. A screenshot or accessibility tree is not equivalent to hearing announcements. Ask the parent/user to perform unavailable checks.
5. Visual: text contrast 4.5:1, large text 3:1; applicable non-text UI/graphics 3:1 (respect exceptions). Check 200% text resizing, 320 CSS-pixel reflow/400% equivalent with allowed two-dimensional content exceptions, text spacing, forced colors, reduced motion and use beyond color.
6. WCAG 2.2 additions: 2.4.11 Focus Not Obscured (Minimum) AA; 2.5.7 Dragging Movements AA; 2.5.8 Target Size (Minimum) AA (24x24 CSS px or exceptions); 3.2.6 Consistent Help A; 3.3.7 Redundant Entry A; 3.3.8 Accessible Authentication (Minimum) AA. 2.4.13 Focus Appearance is AAA; 4.1.1 Parsing was removed in 2.2. Check exact normative text and exceptions at https://www.w3.org/TR/WCAG22/ .
7. Report each finding: confirmed or suspected, impact/severity, URL/state and selector or file:line, reproduction, expected/actual, criterion and level, minimal fix and retest. Use Pass/Fail/Not tested/Not applicable with evidence; never turn missing evidence into a pass. Automated scans and keyboard checks alone cannot establish full conformance.

Bundled upstream references are WCAG 2.1 summaries, not normative text or complete 2.2 coverage. Use the additions above. Correct these simplifications: harmless redundant ARIA is not automatically a WCAG failure; native dialog/details semantics may remove a need for explicit roles; focusable and selected tab states can differ in manual-activation tabs; aria-disabled does not itself create focusability or suppress activation; aria-hidden alone never prevents keyboard access. Do not add redundant aria-live to role=status/alert. Criterion requirements have exceptions; no blanket one-h1, no-horizontal-scroll or numeric scanner-coverage claims. APG patterns: https://www.w3.org/WAI/ARIA/apg/ . Deliver findings in chat unless a report file is authorized. No tools were installed or audits run by installing this skill.

## Machine-local runtime (this Mac only, validated 2026-10-17)

- Dedicated interpreter with Playwright 1.64.0: `~/.pi/agent/skill-tests/.venv/bin/python` (use the absolute path; no activation needed). Local axe tooling (axe-core and @axe-core/playwright 4.14.0) lives in `~/.pi/agent/skill-tests/tooling/node_modules`. Setup and reproduction: `~/.pi/agent/skill-tests/README.md`; repair evidence: `~/.pi/agent/skill-tests/RUNTIME-REPAIRS.md`. Do not install or upgrade anything to use them.
- Launch browsers through the helpers, not bare `p.chromium.launch(headless=True)`: on this host that targets a cached headless shell that still crashes (ICU); it was bypassed, not repaired. Helpers read `~/.pi/agent/skill-tests/browser-launch.json` (`headless: true, channel: "chromium"` = full Chromium in headless mode).
  - Python: add `~/.pi/agent/skill-tests` to `sys.path`, then `from browser_runtime import launch_browser`; `browser = launch_browser(p)` inside `sync_playwright()`.
  - Node: `const {launchBrowser} = require('~/.pi/agent/skill-tests/browser-runtime.cjs')`.
- These helpers were validated only against safe localhost fixtures; reuse on a real app still needs your own authorization and checks. If the paths are missing (other machine), fall back to the project's own tooling and say so.
- Axe example scripts: `~/.pi/agent/skill-tests/axe-check.cjs` (works on the fixtures; adapt URL/state for the real target). Tags used there: wcag2a, wcag2aa, wcag21a, wcag21aa, wcag22aa. Zero violations is not conformance.
