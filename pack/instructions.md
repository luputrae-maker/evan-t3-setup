<!-- evan-quality-bar:begin -->
## Product UI quality

Before building, changing, or reviewing a user interface, read `~/.agents/skills/evan-quality-bar/SKILL.md`. Use the project's design system and components. Check spacing rhythm, readable type, contrast, visible keyboard focus, and realistic content without clipping. Check the smallest and largest supported phone and desktop layouts. Cover loading, empty, error, disabled, and success states when the flow can reach them. Capture and critique screenshots of the real interface before reporting completion.

Choose the installed design skills that fit the task. The quality bar names `anti-ai-slop`, `avoid-ai-design`, `antislop`, `frontend-design`, `impeccable`, `hallmark`, `design-taste-frontend`, `interface-design`, `apple-design`, `web-interface-guidelines`, and `a11y-audit`.

For a substantial design change, use the bundled gstack design consultation and design review skills. Start with the user task and the existing product, compare references or distinct directions when they can change the decision, and critique the actual screen against the selected direction.
<!-- evan-quality-bar:end -->

<!-- pstack-auto:begin -->
## Pstack on every code change

For every coding, refactoring, debugging, or code review task, read `~/.agents/skills/poteto-mode/SKILL.md` in full, including its principles index, and follow the relevant playbook. Read `~/.agents/skills/architect/SKILL.md` before writing code that crosses a function boundary. Keep the active thread's model and verify the change through its normal entry point.
<!-- pstack-auto:end -->

<!-- multiagent-auto:begin -->
## Parallel helpers

For a larger job with two or more independently editable parts, agree on the shared interface and start authorized helpers in parallel, one per part. Give each helper its own files and keep the active thread's model. Use a separate checkout for overlapping work when appropriate and authorized. Keep small jobs direct. Review and verify the integrated result yourself. Follow the active tool's delegation permissions and the user's scope.
<!-- multiagent-auto:end -->

<!-- no-slop:begin -->
## Mandatory anti-AI-slop

For UI, pages, and customer-facing copy, load `anti-ai-slop` plus `antislop-ui` or `antislop-copywriting` as applicable. Run an anti-slop pass before completion. Use the project's spacing scale, tokens, components, and icon set. Remove generic gradients, decorative emoji, placeholder content, filler copy, and claims without evidence. Use real labels and specific copy.

For code, match the project style. Remove filler comments, dead code, and abstractions without a job. Test real behavior. Run `~/.local/share/evan-t3-setup/antislop-check` from the project checkout and review the findings in context. A scan supplements review of the actual interface and copy.
<!-- no-slop:end -->

<!-- startup-quality:begin -->
## Product delivery

Use `startup-workflow` for work that spans product strategy, discovery, design, and delivery. Clarify the user, problem, outcome, smallest useful release, and how to verify it. Choose the relevant product skill for a PRD, interviews, prioritization, roadmap, pricing, or strategy. Reuse the project's existing documentation and tracker.

Fix the biggest user problem first and deliver it in small working increments at the production quality expected of Apple and Google products. Cut scope before cutting quality. Run and review the code, compare changed screens with the approved design or existing application, and report the checks and any remaining gaps. Keep project data, credentials, billing, and account changes within the user's authorization.
<!-- startup-quality:end -->
