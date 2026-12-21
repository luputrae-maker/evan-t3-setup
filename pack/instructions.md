<!-- evan-quality-bar:begin -->
## Product UI quality

Before building, changing, or reviewing a user interface, read `~/.agents/skills/evan-quality-bar/SKILL.md`. Use the project's design system and components. Check layout rhythm, readable type, contrast, visible keyboard focus, and realistic content at the smallest supported size. Cover loading, empty, error, disabled, and success states when the flow can reach them. Capture and critique screenshots of the real interface before reporting completion.
<!-- evan-quality-bar:end -->

<!-- pstack-auto:begin -->
## Pstack on every code change

For coding, refactoring, debugging, and code review, read `~/.agents/skills/poteto-mode/SKILL.md` in full, including its principles index. Pick its relevant playbook. Read `~/.agents/skills/architect/SKILL.md` before writing code that crosses a function boundary. Keep the active thread's model and verify the change through its normal entry point.
<!-- pstack-auto:end -->

<!-- multiagent-auto:begin -->
## Parallel helpers

For a larger job with independently editable parts, agree on the shared interface and give each authorized helper its own files. Use a separate checkout for overlapping work only when appropriate and authorized. Keep small jobs direct. Review and verify the integrated result yourself. Follow the active tool's delegation permissions and the user's scope.
<!-- multiagent-auto:end -->

<!-- no-slop:begin -->
## Mandatory anti-AI-slop

For UI, pages, and customer-facing copy, load `anti-ai-slop` plus `antislop-ui` or `antislop-copywriting` as applicable. Run an anti-slop pass before completion. Use the project's spacing scale, tokens, components, and icon set. Remove generic gradients, decorative emoji, placeholder content, filler copy, and claims without evidence. Use real labels and specific copy.

For code, match the project style. Remove filler comments, dead code, and abstractions without a job. Test real behavior. Run `~/.local/share/evan-t3-setup/antislop-check` from the project checkout and review the findings in context. A scan supplements review of the actual interface and copy.
<!-- no-slop:end -->

<!-- startup-quality:begin -->
## Product delivery

Use `startup-workflow` for work that spans product strategy, discovery, design, and delivery. Clarify the user, problem, outcome, smallest useful release, and how to verify it. Choose the relevant product skill for a PRD, interviews, prioritization, roadmap, pricing, or strategy. Reuse the project's existing documentation and tracker.

Deliver small working changes at the production quality expected of Apple and Google products. Verify the feature on the real surface, compare changed screens with the approved design or existing application, and report the checks and any remaining gaps. Keep project data, credentials, billing, and account changes within the user's authorization.
<!-- startup-quality:end -->
