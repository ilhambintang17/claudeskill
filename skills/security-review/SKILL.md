---
name: security-review
description: Defensive security review of pending changes or a module the user owns. Use whenever the user asks "aman ga", "cek keamanan", security review, or a change touches auth, input handling, file paths, queries, secrets or payments.
---

# Security review

Scope is the user's own code. This is a defensive review: find weaknesses and fix them.

1. List entry points that take untrusted input in the changed code.
2. Trace each to where it is used: queries, shell commands, file paths, templates, redirects, deserialization.
3. Check authentication and authorization on every route that reads or writes data, including ownership checks.
4. Search for hardcoded secrets, secrets in logs, weak randomness, and overly broad CORS or permissions.
5. Report each finding with `file:line`, how it could be abused in one sentence, severity and the fix. Separate confirmed from suspected.
6. Never print secret values you find. Name the file and variable only.
