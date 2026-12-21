---
name: ui-ux-audit
description: "Screen-by-screen design and UX review for web and desktop apps, plus a report-only UX QA pass. Adds four checks our design skills lack: the trunk test (orientation), the goodwill meter (friction across a flow), corner-radius hierarchy (pills vs soft corners), and a weighted A-F grade with Quick Wins. Use after a design pass to judge whether a screen actually feels good, or for a QA report that changes nothing. Pairs with Impeccable and Taste; never replaces them."
license: MIT (adapted from gstack, see LICENSE-gstack.txt)
---

# UI/UX audit (review checklist)

Adapted from gstack's `design-review` and `qa` skills (github.com/garrytan/gstack, MIT, © 2026 Garry Tan,
commit f921135, Dec 7 2026). gstack's own design catalogue borrows from Impeccable. This copy keeps only the
review method. It drops everything that needs gstack's tools: its browser driver, the Aside browser,
telemetry, learnings, auto-commits, pushes and PRs.

## Ground rules
- **Report first.** This skill does not edit code, commit, push or open PRs. Fix only when the task asks for
  fixes, and then only on the task's branch.
- **Functionality stays the same.** Judge look, feel and flow. Don't redesign behaviour.
- **Judge the rendered screen, not the source.** Use screenshots at the sizes the product ships (for a
  desktop app, the real window sizes; for web, 1440, 1024, 768, 390).
- **Every finding has a screenshot** and a specific fix: "change X to Y because Z", never "spacing feels off".
- **Depth over breadth:** 5-10 well-evidenced findings beat 20 vague ones.
- **House rules win.** When this checklist conflicts with Impeccable, Taste, or the product's own DESIGN.md
  or tokens, those win. Example: gstack calls system fonts a slop signal on marketing pages. For an
  Apple-style app UI, the system font is fine when the design system says so.

## Step 1: First impression (before analysing anything)
Write it in the first person, as a user seeing the screen for the first time:
- "The screen communicates **[what]**."
- "I notice **[specific observation]**."
- "The first 3 things my eye goes to are **[1]**, **[2]**, **[3]**." If the designer didn't intend these
  three, the hierarchy is lying.
- "In one word: **[word]**."
- **Page Area Test:** name the purpose of each area. Areas you can't name in 2 seconds are poorly defined.

## Step 2: Trunk test (orientation), on every screen
Dropped here with no context, can you tell at once: (1) what app is this, (2) what screen am I on, (3) what
are the major sections, (4) what can I do here, (5) where am I (selected nav item, breadcrumb), (6) how do I
search?
PASS = all 6, PARTIAL = 4-5, FAIL = 3 or fewer. A FAIL is High impact however polished the screen looks.

## Step 3: Visual checklist
Rate each finding High / Medium / Polish.

**Hierarchy & composition:** one clear focal point and one primary action per view; nothing competing for
attention; density suits the content; nothing overlaps by accident; white space is intentional.

**Typography:** 3 fonts or fewer; a consistent scale; line-height about 1.5x for body and 1.15-1.25x for
headings; no skipped heading levels; at least 2 weights for hierarchy; body 16px or larger, captions 12px or
larger; `tabular-nums` on number columns; proper ellipsis (…) and curly quotes.

**Color & contrast:** a coherent palette; WCAG AA (4.5:1 body, 3:1 large text and UI parts); semantic colors
consistent; never color alone to carry meaning; in dark mode, off-white text and elevation rather than plain
inversion; neutrals consistently warm or cool.

**Spacing, layout and shape:**
- One spacing scale (4 or 8px base), consistent alignment, related items closer than separate sections.
- **Corner-radius hierarchy, not one radius on everything.** Give each role of control its own radius and
  apply it the same way everywhere. For example: pills for primary actions, filter chips and tabs; softer
  8-10px corners for small buttons in forms, toolbars and settings; modest radii on cards and panels.
  "Uniform bubbly radius on every element" is also a slop tell. Check that nested radii follow
  inner = outer - gap.
- Cards only when the card *is* the interaction; no stacked-card mosaics in app UI.

**Interaction states:** hover, `focus-visible` ring (never `outline: none` without a replacement),
pressed, disabled, loading (skeletons shaped like the real content), empty (friendly message + a next
action), error (says what happened and what to do), success. Targets 44px or larger. Pointer cursor on
clickable things. **Mindless-choice check:** every button, tab or menu choice should be an obvious click; one
that makes the user wonder "is this the right one?" is High.

**Motion:** respect reduced motion; one authored motion moment, not an entrance on every section; UI
transitions 100-250ms, ease-out; nothing moves on actions used constantly.

**Content & microcopy:** specific button labels ("Save changes", not "Submit"); no placeholder text; active
voice; cut happy talk; if an instruction is longer than one sentence, the interaction it explains is the
problem.

**AI-slop tells:** purple or blue gradients, the 3-column icon-in-circle feature grid, everything centered,
decorative blobs, emoji as design, colored left borders on cards, generic "unlock the power" copy, gradient
CTA buttons, the same card shape for content of unequal weight, frosted glass as the default surface, fake
metrics or sparklines filling space, only the happy path designed.

## Step 4: Flow review and the goodwill meter
Walk 2-3 key flows step by step, narrating in the first person ("I click Messages… the list jumps…").
Check response feel, transition quality, whether the action visibly succeeded, and validation timing.

Keep a goodwill meter starting at 70:
- **Drains:** hidden information the user wants -15; interstitials or forced tours -15; format punishment
  (rejecting a valid phone or date format) -10; asking for information you don't need -10; sloppy appearance
  -10; each ambiguous choice -5.
- **Fills:** top tasks obvious +10; graceful error recovery with a specific fix +10; upfront about limits +5;
  each saved step (smart defaults, autofill, direct links) +5.
Report one line per step. Below 30 = critical UX debt, 30-60 = needs work, above 60 = healthy.

## Step 5: Cross-screen consistency
Same navigation and top bar everywhere; one button and tab style reused, never restyled per screen; one
tone; one spacing and radius rhythm across screens.

## Step 6: Grade and report
- Each category starts at A. Each High finding drops one letter, each Medium half a letter; Polish is noted
  only. Floor F.
- Weights: hierarchy, typography, spacing/shape 15% each; color/contrast, interaction states, responsive,
  content 10% each; AI slop, motion, performance feel 5% each.
- Two headline grades: **Design grade** and **AI-slop grade** (A-F).

Report layout:
```
# UI/UX audit: <product>, <branch/date>
First impression: ...
Trunk test: PASS/PARTIAL/FAIL per screen
Design grade: B   AI-slop grade: A-
Findings (High → Medium → Polish):
  FINDING-001 [High][shape] <screen>: <what is wrong> → <exact fix> (screenshot: ...)
Goodwill: 70 → ... per flow
Cross-screen consistency: ...
Quick Wins: the 3-5 highest-impact fixes under 30 minutes each
Weak spots still open: ...
```

## UX QA pass (report-only)
For functional QA of flows, without fixing:
1. **Charter per behaviour:** what should happen, the risk, where it starts, how to leave it clean.
2. **Prove the happy path first**, then probe one broken rule at a time.
3. **Confirm by exact replay** from the same starting state before reporting a bug.
4. **Severity:** Critical = data loss, privacy exposure, or core app unusable; High = a main task blocked
   with no workaround; Medium = impaired but a workaround exists; Low = cosmetic or friction only.
5. **Health score (optional):** start at 100 per category; -25 Critical, -15 High, -8 Medium, -3 Low.
   Weights: Functional 20%, UX 15%, Accessibility 15%, Console 15%, Visual 10%, Links 10%, Performance 10%,
   Content 5%.
6. Report: Top 3 things to fix, findings with screenshots and repro steps, what was not tested.
Use whatever browser or screenshot tool the environment already has (Playwright, T3's browser). Don't
install gstack's browser.
