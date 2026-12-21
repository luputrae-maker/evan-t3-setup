---
name: evan-quality-bar
description: Evan's product quality bar for any UI work. Use before building, changing or reviewing any screen, component, page or design file, and before saying UI work is done. Sets the no-AI-slop bar, tokens, states, window sizes, accessibility and the screenshot self-critique.
---

# Evan's product quality bar

Customer products must look made by a careful design team, never generated. This bar applies to every model and every UI change. Project rules (AGENTS.md, DESIGN.md, the design system) win where they are more specific.

## Look and content
- No generic gradients, no purple-blue "AI" look, no neon glow, no decorative glass everywhere. Depth comes from the project's own materials.
- No emoji used as icons. Use the project's icon set, one style, one size per context.
- No Lorem ipsum, "John Doe", "Acme", "Feature one" or placeholder copy in anything shown. Use realistic content in the product's languages.
- Plain, specific copy. No hype words ("seamless", "unlock", "supercharge"), no filler subtitles under every heading.

## Layout and system
- Real spacing rhythm on a grid: use the spacing scale (4/8 pt), align edges, keep equal gaps for equal things. No random values like 13px or 22px.
- Use the project's design system tokens and components, never hardcoded colors, radii or shadows.
- Build from existing components; do not redraw a component that already exists.
- Respect minimum window and screen widths: set and test the app's min width, and check phone, tablet and desktop sizes. Nothing overlaps or wraps badly at the smallest size.
- No text clipping, cut-off labels, overflow hidden on real content, or truncation without a tooltip or full view. Check long names and each supported language.

## States and accessibility
- Every view has proper empty, loading, error, disabled and success states, designed with the same care as the happy path.
- Accessible contrast (WCAG AA: 4.5:1 body text, 3:1 large text and UI parts), visible keyboard focus on every control, accessible names on icon buttons, reduced-motion respected.

## Before saying done
1. Run the app and take screenshots of each changed screen at the relevant sizes, including the smallest window.
2. Self-critique each screenshot against every point above, and compare side by side with the existing app or approved design.
3. Fix what fails, re-shoot, and repeat until it passes.
4. Report what was checked with the screenshot paths. Never call UI work done from code alone or from a passing build.

## Helpful installed skills
`anti-ai-slop`, `avoid-ai-design`, `antislop` (+ `antislop-ui`, `antislop-copywriting`), `frontend-design`, `impeccable`, `interface-design`, `apple-design`, `emil-design-eng`, `web-interface-guidelines`, `a11y-audit`, `ui-ux-audit`.
