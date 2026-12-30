# Sources

Research gathered 2026-12-21. "Primary" means the rule's own publisher; "secondary" means a summary, mirror or derivative that I could reach when the primary text wasn't in search results. Check primary pages before quoting exact wording.

## Studies on AI-generated code

- **OX Security, "Army of Juniors: The AI Code Security Crisis"** (Oct 2025). 10 anti-patterns, including Comments Everywhere (90-100%), By-the-Book Fixation, Avoidance of Refactors, Over-Specification, Bugs Déjà-Vu (80-90%). Sample described as 300 open-source projects, 50 wholly or partly AI-generated. Primary PDF: https://www.ox.security/wp-content/uploads/2025/10/Army-of-Juniors-The-AI-Code-Security-Crisis.pdf. Secondary write-ups: https://www.infoq.com/news/2025/11/ai-code-technical-debt, https://devops.com/analysis-identifies-10-ai-coding-tool-behaviors-that-ignore-best-software-engineering-practices/. *Caveat: vendor report; full list of ten not verified from the PDF itself.*
- **CodeRabbit, "State of AI vs Human Code Generation"** (Dec 2025). 470 PRs; AI PRs averaged ~1.7x more issues, ~3x readability issues, ~2x error-handling gaps, ~2x naming inconsistencies, up to 2.74x security issues, ~8x excessive I/O; AI PRs were *more* likely to check errors. https://www.coderabbit.ai/blog/state-of-ai-vs-human-code-generation-report; coverage: https://www.theregister.com/2025/12/17/ai_code_bugs/; sponsored follow-up: https://stackoverflow.blog/2026/01/28/are-bugs-and-incidents-inevitable-with-ai-coding-agents/. *Caveat: vendor of an AI review tool; authorship inferred from PR signals, not verified.*
- **GitClear, AI code quality reports** (2024, 2025). Copy/pasted lines rose from 8.3% to 12.3% of changed lines 2021-2024 while moved (refactored) lines fell from 25% to under 10%; churn projected to rise. Coverage: https://leaddev.com/software-quality/how-ai-generated-code-accelerates-technical-debt, https://www.devclass.com/ai-ml/2025/02/20/ai-is-eroding-code-quality-states-new-in-depth-report/1626250, critique: https://dev.to/tl77/copy-paste-code-is-back-since-ai-arrived-167j. *Caveat: GitClear sells code analytics; the widely quoted "8x duplication" figure is disputed.*
- **Package hallucination / slopsquatting** (Spracklen et al., 2025). ~19.7% of 2.2M package references across 16 models were nonexistent; open models 21.7%, commercial at least 5.2%; 43% of hallucinations repeated across 10 reruns. https://www.theregister.com/2025/04/12/ai_code_suggestions_sabotage_supply_chain/, https://socket.dev/blog/slopsquatting-how-ai-hallucinations-are-fueling-a-new-class-of-supply-chain-attacks. *Caveat: many prompts asked directly for packages; not a per-line rate in everyday code.*

## Practitioner write-ups on AI code tells

- Anaconda, "Deslopping AI, Part 1: Code": narrating comments, single-use constants, guards that hide failures, reinvented helpers, duplicated knowledge, fixing symptoms. https://www.anaconda.com/blog/deslopping-ai-code
- "14 patterns AI code generators get wrong": fake error handling, hallucinated imports, stubs, silent async failures, missing auth checks, `as` casts, N+1, missing states. https://dev.to/radpdx/14-patterns-ai-code-generators-get-wrong-and-how-to-catch-them-45l9
- "Why AI-generated code feels weird". https://dev.to/unknown_destroyer_f353870/why-ai-generated-code-feels-weird-1bd2
- "7 signs to spot LLM-generated Python". https://dev.to/dev_tips/was-this-python-written-by-a-human-or-an-ai-7-signs-to-spot-llm-generated-code-3370

These are anecdotal; useful as review prompts.

## Language style guides

- **Google documentation best practices** (comments explain why): https://google.github.io/styleguide/docguide/best_practices — primary.
- **Google Python Style Guide**: https://google.github.io/styleguide/pyguide.html — primary. The docstring exemption ("not externally visible, very short, and obvious") was confirmed via a secondary reproduction: https://drlilianblot.gitbook.io/introduction-to-programming-with-python/code-documentation/documenting-code-via-python-docstring
- **Google Java Style Guide** §7.3.1 "self-explanatory methods": https://google.github.io/styleguide/javaguide.html — primary (section title confirmed; body text via secondary https://ddc-java.github.io/style-guide/java/javadoc.html). AOSP code style on trivial getters: https://source.android.com/source/code-style
- **C++ Core Guidelines** (NR.2 single return, NL.1-NL.3 comments): https://github.com/isocpp/CppCoreGuidelines — primary repo; wording checked via mirror https://cpp-core-guidelines-docs.vercel.app/not (secondary).
- **Google C++ Style Guide**: https://google.github.io/styleguide/cppguide.html
- **Go Code Review Comments**: https://go.dev/wiki/CodeReviewComments — primary (error strings, handle errors, short variable names, indent error flow).
- **Effective Go**: https://go.dev/doc/effective_go
- **Rust**: Rust by Example error handling https://doc.rust-lang.org/rust-by-example/error.html; BurntSushi, "Using unwrap() in Rust is Okay" https://burntsushi.net/unwrap/ and "Error Handling in Rust" https://burntsushi.net/rust-error-handling/; Microsoft Rust training on thiserror vs anyhow https://microsoft.github.io/RustTraining/c-cpp-book/ch09-1-error-handling-best-practices.html (project convention, secondary). Rust API Guidelines https://rust-lang.github.io/api-guidelines/ (not fetched).
- **C#**: Microsoft C# coding conventions https://learn.microsoft.com/dotnet/csharp/fundamentals/coding-style/coding-conventions — primary (`var` when type is obvious; Async suffix from TAP).
- **TypeScript**: Handbook Do's and Don'ts https://www.typescriptlang.org/docs/handbook/declaration-files/do-s-and-don-ts; typescript-eslint `no-explicit-any` https://typescript-eslint.io/rules/no-explicit-any/ and `explicit-function-return-type` https://typescript-eslint.io/rules/explicit-function-return-type/ — primary.
- **PHP**: PSR-12 https://php-fig.org/psr/psr-12, PER Coding Style 3.0 https://php-fig.org/per/coding-style — primary.

## Method

The process (protect, voice sample, draft → audit → final, pattern catalog with before/after, "what to return" table) is adapted from the `humanizer` skill v5.0.0 (`/home/atomic/Documents/skill/humanizer-5.0.0/skills/humanizer/SKILL.md`, MIT) and the local `stop-slop` skill.
