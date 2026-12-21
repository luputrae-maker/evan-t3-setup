---
name: ux-ui
title: UX and UI
related: impeccable
description: How Evan wants interfaces built. Calm, Apple-like hierarchy, accessible, real content, Mobbin references first.
triggers: ui, ux, design, page, screen, landing, component, css, style, layout, frontend, website, app, form, modal, dashboard, onboarding, settings, navigation, mobile
default: on
---
# UX and UI

## Before designing
- If the Mobbin plugin is connected, search it for two or three real apps that solved the same screen or flow (e.g. "onboarding", "settings", "pricing"). Note what they do well and borrow structure, not pixels. Mention which references you used.
- Recall memories about Evan's taste before choosing styles.

## Evan's taste
- Restrained and Apple-like. Frosted glass and soft depth (subtle blur, 1px hairlines, gentle shadows), never loud.
- Inter (or the system font), sentence case everywhere, no all-caps.
- Nothing that looks AI-made. Annotations sit beside the thing they explain, never numbered markers.
- Light and dark mode both considered from the start.

## Hierarchy and layout
- One clear primary action per view. Secondary actions are quieter (ghost or text buttons).
- Hierarchy from size, weight and spacing first, color last. Two or three type sizes per view is plenty.
- Spacing scale: 4, 8, 12, 16, 24, 32, 48, 64. Group related things tightly, separate groups generously.
- Align to a grid; prefer left alignment for reading.

## Accessibility
- Text contrast at least 4.5:1 (3:1 for large text and UI glyphs).
- Visible focus rings on every interactive element; never remove outlines without a replacement.
- Hit targets at least 44×44pt (Apple HIG) or 48dp (Material).
- Labels on inputs, alt text on meaningful images, motion that respects reduced-motion.

## Platform principles
- Apple HIG: clarity, deference to content, depth through layering. Use standard controls and placements.
- Material: clear states (hover, pressed, disabled, focus), meaningful motion, consistent elevation.

## Content
- Real, specific content: real names, plausible numbers, the actual feature. No lorem ipsum.
- Empty, loading and error states designed, with a next step in each.
