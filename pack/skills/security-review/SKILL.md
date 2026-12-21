---
name: security-review
description: Use when reviewing code changes, pull requests or a feature for security problems before merging or shipping, or when the task touches authentication, sessions, secrets, user input, file uploads, SQL or shell commands, permissions, payments, or third-party integrations.
license: MIT (Superbuilder original)
triggers: security, secure, auth, authentication, login, password, token, secret, vulnerability, xss, csrf, injection, upload, permission, audit
---
# Security review

Review like an attacker with the diff in front of you. Report only real, exploitable problems with evidence; skip theoretical noise.

## Process
1. **Scope.** List what changed (`git diff --stat` against the base branch) and which trust boundaries it touches: requests from users, webhooks, files, env and secrets, other services.
2. **Trace input to sink.** For each untrusted input, follow it to where it is used. Flag it when it reaches a dangerous sink without validation or encoding:
   - SQL or NoSQL queries built with string concatenation (injection)
   - Shell commands, `eval`, `child_process`, template engines (command and code injection)
   - HTML rendering without escaping, `dangerouslySetInnerHTML`, markdown with raw HTML (XSS)
   - File paths from input (path traversal), archive extraction (zip slip)
   - Outbound requests to user-supplied URLs (SSRF)
   - Deserialisation of untrusted data, prototype pollution (`Object.assign` or deep merge from input)
3. **AuthN and AuthZ.** Every new route or action checks who is calling *and* whether they may touch that specific object (no IDOR). Server actions and API routes can't trust client-side checks.
4. **Secrets.** No keys, tokens or passwords in code, logs, error messages, client bundles (`NEXT_PUBLIC_*`) or fixtures. Secret files have owner-only permissions.
5. **Sessions and crypto.** Cookies are `HttpOnly`, `Secure`, `SameSite`. Tokens are compared in constant time. No home-made crypto, no MD5 or SHA-1 for passwords, no `Math.random()` for secrets.
6. **Dependencies.** Run the package manager's audit (`npm audit --omit=dev`, `pip-audit`) on changed lockfiles and note only reachable, high-severity issues.
7. **Abuse.** Rate limits on login, signup, password reset and expensive endpoints. Upload size and type limits. Pagination caps.

## Report
For each finding: **severity** (critical, high, medium, low), **where** (file:line), **how it's exploited** (one concrete request or input), **fix** (the smallest correct change). End with what you checked and found clean, so the review can be trusted. If nothing is exploitable, say so plainly.

## Don't
- Don't run exploits against systems you don't own, or anything outside the local project.
- Don't print secrets you find. Mention the file and line and recommend rotation.
