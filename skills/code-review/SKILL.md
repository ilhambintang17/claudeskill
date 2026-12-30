---
name: code-review
description: Review a diff, commit, branch or PR for real bugs before it lands. Use whenever the user asks to review code, "cek diff", "review perubahan", or before claiming a change is safe.
---

# Code review

1. Find the change: `git diff`, `git diff --staged`, or the range the user named. State which one you reviewed.
2. For each changed hunk, read the callers and the data it touches. A diff alone hides most bugs.
3. Look for, in this order: wrong results, crashes, data loss, security holes, race conditions, broken contracts with callers, missing tests for risky paths.
4. Report only what you can tie to a concrete input or state. For each finding give `file:line`, the failure scenario and the fix. Mark unverified suspicions as such.
5. Order by severity. If nothing survives checking, say so. Do not pad with style remarks.
6. Do not edit files unless the user asked for fixes.
