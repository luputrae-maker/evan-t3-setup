---
name: evan-design
description: "Plan or improve a user-facing product flow or substantial UI. Coordinates Impeccable, UX research, design systems, Figma, accessibility, and visual review across projects. Use Impeccable directly for a narrow UI command or isolated component fix."
---

# Evan Design

Help create clear, distinctive, modern product experiences that fit the actual users, product, and project. Treat “perfect” as a high craft bar, not a guarantee: every design choice needs a reason, every important action needs a complete flow, and verification must describe what was actually checked.

## Choose the work

Identify the requested outcome before choosing a workflow:

- **Research:** learn about users, market, competitors, or a product problem. Read [research.md](references/research.md).
- **Plan or redesign:** clarify the task and experience before implementation; use Impeccable's `shape` or new-work workflow.
- **Build or refine UI:** use Impeccable for visual and interaction decisions, then implement and inspect the result.
- **Create or extend a design system:** read [design-systems.md](references/design-systems.md), then use the relevant Figma library workflow when it fits.
- **Review:** use Impeccable's critique/audit for experience and technical review; use browser interaction when an actual rendered experience is available.

Combine modes only when the request needs them. Do not turn a narrow fix into a redesign or research project.

## Establish the source of truth

Work from the named project and target. Read its `AGENTS.md`, product/design briefs, relevant UI, tokens, components, existing Figma files, and prior research as appropriate. Respect their scope and source-of-truth rules. Existing code or a documented design system may be authoritative even when `DESIGN.md` is missing. Preserve established product truth, access rules, navigation, content, localization, and platform conventions.

Use **Impeccable** as the owner of UI strategy and craft. Read its `SKILL.md`, run its context setup once per session for the project, then follow the single command/playbook that matches the task. Use `shape` for discovery before design decisions; use its new-work flow for a genuinely new surface or replacement visual world; use its focused refinement/audit/critique flow for scoped changes. Load its craft floor after decisions and immediately before UI edits. Do not duplicate, silently override, or weaken its project-specific instructions. If Impeccable is unavailable, proceed with this skill's relevant guidance and disclose the missing capability.

## Make the experience specific and complete

Tie the information architecture, language, visual direction, and interactions to the real task and audience. Establish the primary path and the meaningful alternate, first-use, loading, empty, error, permission, success, and recovery states. Controls need clear names, visible feedback, keyboard support, suitable touch behavior, and accessible focus and contrast. Make the design work with realistic content, narrow screens, zoom, and long labels. Respect reduced motion and localization.

Avoid generic generated-page habits when they do not serve the brief: interchangeable SaaS cards, decorative gradients or glass, arbitrary badges, default hero-stat layouts, filler imagery, decorative motion, invented customer claims, and placeholder copy presented as finished content. Use Impeccable's craft floor as the detailed anti-pattern authority; its stricter rules take precedence over examples here. Before finishing, check the work against those defaults: remove any that lack a clear reason in the brief or established design system. Follow an approved identity when it deliberately calls for a pattern. Use real product language, meaningful hierarchy, and a visual point of view the audience can recognize.

## Use Figma when it adds value

Use the project's declared canonical source of truth; an existing Figma library does not automatically outrank code or project documentation. Extend the canonical system where possible. If the task needs a reusable design system and none exists, inspect product code and references, then create a Figma library when Figma is available. Create a Figma design system only when the user's task authorizes that work. For a local code-only task or unavailable Figma, create or update the project's documented tokens/components instead. Never claim a Figma library was created unless it was actually written and inspected.

Before using Figma, read the applicable Figma skill: `figma:figma-generate-library` for a new or expanded system; `figma:figma-use` before any `use_figma` call; `figma:figma-create-new-file` before creating a new design file; `figma:figma-generate-design` for translating a full application surface into Figma; `figma:figma-design-to-code` for implementation from a Figma design. Follow their prerequisites and inspect the result. Keep tokens, component states, accessibility, responsive behavior, and implementation mapping aligned. Details are in [design-systems.md](references/design-systems.md).

## Finish with evidence

Inspect the built UI in the browser or target platform when available. Check the key task flow, important states, desktop and mobile layouts, keyboard use, focus, text/content variation, and console or build feedback relevant to the change. Use one useful, bounded review and a focused fix pass; do not polish indefinitely. State which checks ran, what passed, and what could not be verified. Do not call expert critique “user research,” and do not report untested assumptions as validated outcomes.
