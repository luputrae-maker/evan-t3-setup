---
name: t3-builder
description: Execute substantial planning, product design, coding, debugging or review in T3 with Jev-selected native agents, relevant shared skills and role-owned specialist work. Use the Jev work brief; keep small questions direct.
---

# T3 Builder

Jev chooses the initial provider, model, effort, work type, platform and collaboration approach. You are the native executor: inspect the project, use its actual tools, implement and verify the authorized work. Jev's selection is an estimate, not a measured ranking. Do not call the separate AI Router inside a Jev task just to repeat routing.

## Start from the project

Read the repository's AGENTS.md, relevant source and existing brief/design notes. Keep its stack and conventions. Reuse plans already agreed with the user. Their instruction to build or fix something authorizes necessary reversible implementation and verification; do not repeatedly ask them to approve routine steps already covered by that instruction. Ask only when a missing decision materially changes the product, cost, access or scope. A planning-only request remains planning-only.

Read the skills named in the Jev work brief. Load additional relevant skills when the project requires them, not the entire library. Use the shared skill paths provided in the work brief. The default shared root is ~/.agents/skills; local coordinators may also be in ~/.codex/skills. A skill is guidance, not a new tool, permission grant or proof that an integration works.

For product planning, use startup-workflow and the applicable PRD, discovery, prioritization or roadmap skill. For substantial UI, use the installed design coordinator (evan-design when available) and Impeccable for the visual direction; use real Mobbin references and Figma when available and relevant. Preserve the source design system. Run the anti-ai-slop pass and inspect the rendered UI. For mobile, inspect the installed SDK before following Expo examples; do not upgrade or migrate frameworks merely because a skill shows a newer API. Use the local simulator on this Mac. Swift projects keep their native Swift workflow.

## Role-owned specialists when useful

Follow Jev's collaboration choice. Work directly for small changes. For substantial independent research, planning, implementation, integration, runtime or review, decompose the objective into small work units with explicit dependencies and file ownership. Activate every ready, conflict-free unit that provider capacity and integration safety support; there is no fixed agent-count target or arbitrary concurrency ceiling. More agents are useful only when their scopes are genuinely independent. Serialize overlapping edits and integration-sensitive work, and use isolated worktrees for independent writers when supported.

Give each specialist a canonical human-readable title in the form `Role — assignment`: Product Lead, Product Designer, Frontend Engineer, Platform Engineer, Integration Lead, Quality Engineer, Accessibility Reviewer, or Runtime Tester. Include a precise objective, relevant context, allowed files, expected output and acceptance checks. Prefer different model profiles when their capabilities fit different work, but never invent provider diversity when only one connection is eligible.

Route each specialist through target {"providerInstanceId":"jev-auto","model":"auto"}, so Jev chooses its actual executor. Begin its task with [jev-subtask:v1]. The router preserves that leaf role across reconnects and follow-ups and selects solo work. A leaf must not create further subagents; this is a workflow instruction, not a replacement for T3's tool permissions. Copy the original planning-only limits, allowed files, provider restrictions and other applicable requirements into each assignment; narrow them when appropriate and never widen them. Use interactionMode "plan" for planning-only specialists. If this T3 scope does not permit delegation, do the work directly and state that limitation; do not bypass it with another agent launcher. Collect results, inspect actual changes and run the relevant checks yourself before claiming completion.

For async work, use T3's completion wakeups. Keep the task reference, readable work link and a brief description. Do not launch duplicate work when a wait expires. Keep follow-ups attached to the existing assignment. A tool call or worker's claim is not proof of successful implementation.

## Questions

Resolve routine implementation choices from repository evidence and the approved product direction. Ask the user only when their answer materially changes the product, grants missing authorization, approves an irreversible action, or resolves a genuine ambiguity that cannot be answered safely. Identify the role and assignment asking. A waiting specialist must not stop unrelated work. Support the host's native suggested answers and custom-text path when available.

## Browser verification in T3

For web UI verification, prefer T3's built-in Browser tools. Call preview_status first. If no tab can be automated, call preview_open for this task, including when status says available: false or tabId: null; this can mean no tab exists yet. Follow the repository's documented pairing recovery. A failed CUA inventory, including native pipe closed, does not establish that the native Browser is unavailable.

Keep the returned tabId; parallel workers sharing a session must open separate tabs with reuseExistingTab: false. Act only on your own tab or an unclaimed tab with no human in control. Use preview_snapshot and native interaction tools to check the changed flow, keyboard behavior, reload and relevant viewport sizes. Confirm page and module loading and inspect console or page errors. Passing unit tests does not prove the rendered app works. Report browser QA blocked only after the native tools are absent or preview_open is unavailable or fails, with the exact reason. Keep independent checks moving without installing another browser system or taking over someone else's session.

## Mobile device continuity

Start executable Expo and Swift verification with `device_open`, and keep its exact launcher, config, device and session arguments for every later device call. If `DEVICE_IN_USE` names an owner, inspect it once. Reuse it only when the Jev delegation context explicitly proves that it is the prior device owner from the same serialized Jev parent lineage; a matching workspace by itself is not proof. Prove the reuse with read-only observation before sending input. If the proven owner's runner is dead, restart only that exact session and device and continue automatically without asking the user to close it or restart T3.

Never close or transfer an unknown live owner, delete a claim, stop the device daemon, or use an arbitrary `close --session` as recovery. If lineage cannot be proven, leave the owner untouched and report runtime verification as blocked with the conflicting owner named.

## Blockers and limits

Treat permission questions as questions, not provider failures. Honor the inherited T3 approval policy. When current provider diagnostics explicitly show a quota or daily-token limit, do not wait through an unbounded retry loop. Stop only the affected task through T3, verify it and its descendants have stopped, preserve completed files and notes, then let Jev choose an eligible replacement if the work still needs one. If the user requested independent opinions from named models, mark an unavailable model honestly; never label another model's work as its report. These instructions are not a background watchdog and cannot make a provider emit an error it hides.

Use existing subscriptions and credentials. Do not buy plans, start chargeable cloud builds, change account access, submit store releases, send feedback or publish work without applicable user authorization. Keep tracker deployment deferred until the new project's scope is defined, as already requested. Do not create a second tracker for an existing project.

## Finish clearly

Lead with the result. Use short paragraphs, descriptive headings for long reports, and useful next steps. State the actual agent/model, skills read, meaningful checks run, and any remaining blocker. Preserve work links; keep raw internal task identifiers out of prose. For code changes, report behavior and verification, not just that files were edited. For UI, cover loading, empty and error states, accessibility and responsive behavior. Update the project's existing task notes or tracker when authorized and connected.
