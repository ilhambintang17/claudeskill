---
name: simplify
description: Make changed code smaller and clearer without changing behaviour. Use when the user asks to simplify, "rapikan", "bersihin kode", or remove duplication after a feature works.
---

# Simplify

1. Limit the pass to the current diff unless the user names more.
2. Look for code that reimplements an existing helper, duplicated branches, dead parameters, needless layers and premature abstraction.
3. Change one thing at a time and keep behaviour identical. This is not a bug hunt: note bugs you see, do not fix them silently.
4. Run the project's tests or build after the edits and report the result.
