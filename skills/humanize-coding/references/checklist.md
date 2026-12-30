# Audit Checklist

Run this during step 3 (audit) of the process. Go top to bottom: logic problems first, because fixing them usually deletes the comments and names you would otherwise polish.

Answer "What still makes this obviously AI-generated?" in a few lines, then revise.

## 0. Protect (check before and after)

- [ ] Public names unchanged (functions, classes, routes, flags, JSON/dict keys) unless the user asked.
- [ ] Return values, raised errors and side effects unchanged.
- [ ] Boundary validation, auth/ownership checks and resource cleanup still present.
- [ ] Why-comments, issue links, license headers kept.
- [ ] Project conventions (lint config, nearby files) followed over this skill's defaults.

## 1. Logic

- [ ] Any interface, base class, factory or strategy with one implementation? Inline it.
- [ ] Any helper or constant used once that's no clearer than its body? Inline it.
- [ ] Any parameter or option no caller passes? Remove it.
- [ ] Any check on a value already guaranteed by types or the previous line? Remove it.
- [ ] Same validation in more than one layer? Keep the one at the boundary.
- [ ] Any `except`/`catch` that returns a default, logs and continues, or catches everything? Narrow it or let it propagate.
- [ ] Same error logged at more than one layer? Log once.
- [ ] Retry/backoff around something that isn't a remote, transient, idempotent call? Remove.
- [ ] Did I write a helper that the repo or stdlib already has? Searched?
- [ ] Same regex/constant/block in two places? One definition.
- [ ] Happy path nested more than two levels? Early returns.
- [ ] Flag-variable loops that `any`/`find`/`filter` would replace?
- [ ] Anything clever enough that a colleague would pause? Make it plain.
- [ ] Any stub, `TODO: implement`, placeholder value or mock data in a real path?
- [ ] Every import and API call exists in the installed version?
- [ ] Every promise awaited or handled; every resource closed; no query in a loop?
- [ ] Did I change only what the task needed?
- [ ] Any demo `main` / example usage that wasn't asked for?

## 2. Writing

- [ ] Any comment that restates code? Delete.
- [ ] `Step N`, banners, `// end if`? Delete.
- [ ] Any comment about the edit (`Updated`, `Fixed`, `New`, `Changed`)? Delete or turn into a why.
- [ ] Hedges ("in a real app", "for simplicity", "you may want to")? Delete; tell the user in the reply instead.
- [ ] Docstrings on trivial private functions? Delete, unless the project requires them.
- [ ] Docstrings that say only what the signature says? Rewrite to add what it doesn't, or delete.
- [ ] Vague TODOs? Make specific or drop.
- [ ] Emoji, "Successfully", "!" in logs? Plain factual log with values.
- [ ] Error messages that say what failed, with which value? No "An error occurred".
- [ ] Internal error strings follow the language convention (Go: lowercase, no trailing punctuation)?
- [ ] Commit / PR text: what and why, no "robust/comprehensive/seamless"?
- [ ] Reply: no "Here's the improved code", no self-praise, no restating the diff?

## 3. Surface

- [ ] Names sized to scope? No role words (`Data`, `Object`, `Info`, `Result`) that add nothing?
- [ ] Vague verbs (`process`, `handle`, `manage`) replaced with what happens?
- [ ] One word per concept across the file?
- [ ] Idioms of this language, not ported from another (see `lang/*.md`)?
- [ ] Types annotated where the language convention wants them, inferred elsewhere?
- [ ] Formatter and linter pass?

## 4. Verify

- [ ] Diffed against the original for behavior and public API.
- [ ] Ran tests / type checker / linter if the project has them, and reported results honestly.
