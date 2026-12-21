---
name: startup-workflow
description: Coordinate a new startup project or a substantial product initiative from its brief through discovery, design, implementation, and project tracking. Use for project kickoff, product planning, or delivery across these disciplines; keep isolated fixes and simple questions direct.
---

# Startup workflow

Help Evan work as founder, CPO, designer, and developer without making him operate the agent stack. Work in the named repository, follow its AGENTS.md, and reuse its existing product documents, design system, and tracker. Use the workspace the user names. For new repos, use the project root the user has configured on this Mac.

## Keep the work proportionate

For a new product, capture the user, problem, desired outcome, smallest useful release, constraints, assumptions, and a concrete success check. Ask only for missing information that changes the work; otherwise state reasonable assumptions and proceed. For an existing initiative, read its brief and current state instead of restarting discovery. Clearly distinguish hypotheses, actual user evidence, and verified behavior.

Use the installed product skills when the decision needs them: product-strategy for positioning and choices; opportunity-solution-tree for uncertain opportunities; interview-script and summarize-interview for actual interviews; prioritize-features for tradeoffs; create-prd for a substantial feature; outcome-roadmap for sequencing; pricing-strategy for commercial decisions. Load only the relevant skill. Never invent interviews, quotes, customers, traction, or validation.

## Connect planning to delivery

Keep a small, ordered backlog. Each implementation item should identify its user outcome, acceptance checks, and any real dependency. Prefer one coherent item in progress. Preserve an established board's states and conventions; for a new board, Backlog, Ready, In progress, Review, and Done are a useful starting point.

Evan wants the new project's tracker set up after its scope is defined. Do not create a generic project or deploy infrastructure simply because this skill loaded. Once project setup is requested, use one authoritative tracker and link the repository, brief, Figma file, and relevant work items. Plane Community Edition with its official MCP is the open-source candidate; confirm deployment readiness before using it. YouTrack's free hosted tier is an alternative when hosting is unnecessary. Recheck current terms and limits before setup. Prefer existing maintained integrations over building a new tracker or MCP server.

When working in an authorized connected project, update the relevant work item as part of completing the requested work: what changed, verification evidence, blockers, and the next step. Search for the existing item before creating one. Report a failed board update separately from implementation progress. An agent's claim is not evidence; mark completion only when the item's actual acceptance checks are satisfied, with any remaining limits explicit. Do not mirror the entire chat into tickets.

## Design with references and a project identity

For product UI, use evan-design and its relevant Impeccable workflow. For a public-facing marketing site, use frontend-design when appropriate. Let one workflow own the visual direction rather than stacking conflicting styles. Reuse the project's tokens and components; record useful project-specific decisions in DESIGN.md or the established equivalent.

When the authorized Mobbin connection is working, use real screen or flow references relevant to the current design decision and cite what was actually inspected. Use Figma when the task needs its source design, reusable library, editable canvas, or implementation mapping. Load the applicable official Figma skill before its tool. Discover tools in the active runner: availability in a Codex app chat does not prove availability in a native T3 runner. Respect the current file permissions and canonical source of truth.

If a needed connection fails or requests a new sign-in, report the exact missing capability. Do not fabricate references or claim a write succeeded. Use an already connected capable runner when the coordinating environment supports a handoff; otherwise request the required sign-in or explain the concrete handoff. Do not route around provider client restrictions or plan requirements.

Use anti-ai-slop as a focused design/writing review, not as a replacement for product judgment. Keep realistic content, complete loading/empty/error states, accessibility, responsive behavior, and coherent interaction details. Use product-marketing, copywriting, or launch only when that commercial work is in scope.

## Build, verify, and preserve continuity

Implement small useful changes using the project's existing stack and relevant engineering skills. Run checks appropriate to the change; inspect an actual running UI for interface work. Apply security review when the change warrants it. Record commands and observed results, and separate expert critique from real user research. Skip redundant model consultations and verification that cannot change the conclusion.

For web UI checks in T3, use the native Browser tools: preview_status, then preview_open if no tab can be automated, even when status reports available: false or tabId: null. Follow the project's documented pairing recovery. A CUA inventory failure such as native pipe closed is not proof that the native Browser is unavailable. Keep the returned tabId, respect tab ownership, and give parallel workers separate tabs with reuseExistingTab: false. Check actual page/module loading, console errors and the changed interactions; unit tests alone do not verify the rendered UI. Mark browser QA blocked only if the native tools are absent or preview_open is unavailable or fails, and report the exact gap without abandoning independent checks.

In T3, Jev Auto already owns model/effort selection and its supported quota fallback. Do not wrap another router around it merely to appear automatic. In ordinary Codex chats, use AI Router when installed and authorized and when another model materially helps. Disclose actual routing and model use. On a real handoff, preserve the goal, current item, changed files, verification, blockers, and next action in the project's existing notes or tracker; inspect existing work before resuming.

These instructions guide task execution; they are not an unattended scheduler or an enforced policy engine. Do not invent background monitoring. Preserve authorization already given, but a workflow alone does not authorize purchases, new subscriptions, account changes, messages to other people, or unrelated deployment. Use existing subscriptions and integrations; do not buy upgrades to complete a routine step.
