# Design systems and Figma

Read when establishing, extending, or documenting shared design decisions.

## Find the current authority

Inspect the project's product/design documents, source tokens, shared components and recipes, visual references, accessibility rules, and connected Figma libraries. Follow the authority explicitly named by the project. A Figma library's existence alone does not make it canonical; code or documented product rules may be authoritative. A token inventory, Figma page, or screenshot alone may be incomplete. Ask which system wins only when the project's own documentation leaves a real conflict unresolved.

## Establish the foundation

Define only decisions supported by product needs and real interface examples:

- semantic color roles, contrast and theme behavior;
- typography roles, readable scales, locale behavior, and content density;
- spacing, sizing, shape, borders, elevation, and material rules;
- focus, selection, validation, success, warning, disabled and loading states;
- motion purpose, duration/easing conventions, reduced-motion behavior;
- responsive rules and component behavior across platforms;
- component variants, composition rules, content limits, and accessibility expectations.

Prefer semantic names that explain purpose over names tied only to appearance. Keep a traceable mapping between design variables and code tokens. Include examples and edge states, not just a polished default screen. Record decisions and rationale in the project's actual source of truth. Do not create duplicate token systems or edit generated artifacts directly.

## Figma path

When the task calls for a shared Figma system, load and obey its skills before tool calls. The user authorized this skill to create a missing system in Figma as part of requested design work; this authorization is limited to that system and its necessary design artifacts:

1. For a new component library or material system, read `figma:figma-generate-library` and `figma:figma-use`.
2. If a new Figma file is actually required, read `figma:figma-create-new-file` before calling the file-creation tool.
3. Inspect connected existing files, libraries, variables, components, and styles before adding anything. Reuse existing components and variables where they fit.
4. Build foundations before component families; bind variables rather than copying values. Add useful variants and real interaction states, with names aligned to code.
5. For page/screen composition, use `figma:figma-generate-design`; for implementation of a supplied design, use `figma:figma-design-to-code` (and the relevant platform skill such as SwiftUI when applicable).
6. Capture and inspect the result. Report the Figma file/page, created or reused foundations, and any parts left as placeholders. Do not claim that Figma and code are synchronized until both sides have been checked.

If Figma tools or access are unavailable, keep working in the authorized code workspace and produce a documented, implementation-ready system there. State the limitation plainly; do not simulate a Figma write.

## Keep the system useful

Start with the smallest complete foundation that the target product can use. Add a component only when it has a real use case. Keep exceptions explicit and rare. Verify token usage, contrast, component states, localization, responsive behavior, and a representative screen against the system. Propose a durable system change when evidence justifies it; leave one-off layout decisions local to their surface.
