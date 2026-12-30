# AI Code Tells: Catalog

One page, all levels. Details and before/after for each are in `logic-patterns.md`, `writing-patterns.md`, `naming.md` and `lang/*.md`.

No single item proves code is AI-written. Several together, especially from different levels, almost always do. Treat these as review prompts, not a detector.

## Strength of evidence

| Strength | Meaning |
|---|---|
| **Measured** | Reported in a dataset study (OX Security, CodeRabbit, GitClear, slopsquatting paper). See `sources.md` for caveats. |
| **Consensus** | Repeated across style guides and practitioner write-ups. |
| **Heuristic** | Common reviewer intuition; weak alone. |

## Logic

| Tell | Evidence |
|---|---|
| Interface / factory / strategy with one implementation | Consensus; OX "By-the-Book Fixation" |
| Single-use helper or constant | Consensus (Anaconda) |
| Options and parameters nobody passes | Heuristic |
| Null/type checks on values already guaranteed | Consensus |
| Same validation repeated per layer; edge cases that can't occur | Measured (OX "Over-Specification") |
| Returning `None` / `[]` / default on failure | Consensus (Anaconda, dev.to 14 patterns) |
| `catch` logs and returns success; over-broad catch | Measured (CodeRabbit error-handling gaps ~2x) |
| Log-and-rethrow at every layer | Consensus (Go wiki review practice) |
| Reinvented helper that exists in repo or stdlib | Measured (GitClear copy/paste up, moved code down) |
| Same block pasted with small edits, same bug repeated | Measured (OX "Bugs Déjà-Vu", GitClear duplication) |
| Deep nesting instead of early return | Consensus (C++ Core Guidelines NR.2, Go "indent error flow") |
| Stub with correct signature and fake body | Consensus (dev.to 14 patterns) |
| Imports or APIs that don't exist | Measured (slopsquatting study: ~20% of suggested packages nonexistent) |
| Unawaited promises, missing cleanup, N+1 queries | Measured (CodeRabbit excessive I/O ~8x) |
| Internals over-checked, boundaries (auth, input) under-checked | Measured (CodeRabbit security up to 2.74x) |
| Fix applied at the symptom; test expectation edited | Consensus (Anaconda) |
| Demo `__main__` block, example usage in library module | Heuristic |

## Writing

| Tell | Evidence |
|---|---|
| Comment restates the next line | Measured (OX "Comments Everywhere", 90-100%) |
| `# Step 1:` / banner separators | Consensus |
| `# Updated to...`, `# Fixed:`, `# New:` | Heuristic, strong |
| "In a real app you would...", "For simplicity..." | Heuristic, strong |
| Full `Args/Returns` docstring on trivial private function | Consensus (Google Python/Java guides exempt these) |
| Emoji and "Successfully" in logs | Heuristic |
| "An error occurred" / capitalized, punctuated error strings | Consensus (Go Code Review Comments) |
| Commit or PR text with "robust", "comprehensive", "seamless" | Heuristic |
| Chat wrapper: "Here's the improved code..." | Heuristic, strong |

## Surface

| Tell | Evidence |
|---|---|
| Long role-word names (`userDataObject`) | Consensus |
| Vague verbs (`processData`, `handleInput`) | Consensus |
| Naming inconsistent within a file | Measured (CodeRabbit ~2x) |
| Non-idiomatic constructs ported from another language | Consensus (language guides) |
| Over-annotation of inferred types | Consensus (typescript-eslint docs, C# `var` guidance) |
| Readability issues overall | Measured (CodeRabbit ~3x) |

## Not tells

Don't "fix" these; they are normal in human code too:

- Consistent formatting. Humans use formatters.
- Error checks in general. CodeRabbit found AI PRs check errors more often; the problem is *how*.
- Docstrings on public API.
- Long descriptive names where the language expects them (Java, C#, Objective-C).
- Type annotations on public function signatures.
