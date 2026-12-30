---
name: gstack
description: "GStack: pre-ship review, QA, security audit, product and engineering plan reviews, retro."
---

# gstack

This is an index. Pick the one skill that matches the task, read its SKILL.md at the path shown, and follow it. Relative paths inside that file start from its folder.

The user's limits still apply: no commit, push, publish, payment, message, hook install or settings change without a request.

Where a file says `~/.claude/skills/gstack`, use `/home/atomic/Documents/claudeskills/library/gstack`. Skip `!` preamble lines, telemetry and self-update. Never run `./setup`. Do not ship or deploy unless asked.

## Skills

- autoplan: One plan, one approval, before coding a feature: CEO, design, eng and DX in one pass, then one read by another model. Use for: aut | /home/atomic/Documents/claudeskills/library/gstack/autoplan/SKILL.md
- benchmark-models: Cross-model benchmark for gstack skills. Use for: cross model benchmark, compare claude gpt gemini. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/benchmark-models/SKILL.md
- benchmark: Web performance regression detection. Use for: web performance benchmark, check page speed. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/benchmark/SKILL.md
- browse: Drive a real browser via Aside: open pages, click flows, take screenshots, check console. Use for: browse a page, open this url, t | /home/atomic/Documents/claudeskills/library/gstack/browse/SKILL.md
- build-check: Use when coding: run the checks and tests /gstack-ship picks until green. Use for: run the checks, make the tests pass, make it gr | /home/atomic/Documents/claudeskills/library/gstack/build-check/SKILL.md
- canary: Post-deploy canary monitoring. Use for: monitor after deploy, canary check. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/canary/SKILL.md
- captain: Run a crew of coding agents (/crew): one Captain starts workers under a daily spending limit, and each worker lands its own change | /home/atomic/Documents/claudeskills/library/gstack/captain/SKILL.md
- careful: Safety guardrails for destructive commands (not for general coding cautions). Use for: careful mode, warn before destructive, safe | /home/atomic/Documents/claudeskills/library/gstack/careful/SKILL.md
- ci-audit: Audit GitHub Actions speed, critical path, runner spend, cache, concurrency, and VM defaults. Use for: ci audit, ci speed, why is  | /home/atomic/Documents/claudeskills/library/gstack/ci-audit/SKILL.md
- codex: OpenAI Codex CLI wrapper: three modes. Use for: codex review, second opinion, outside voice challenge. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/codex/SKILL.md
- complexity-killer: Rank safe simplifications across CI, hooks, rules, and docs: cost, harm, safe cut, and rollback. Read-only. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/complexity-killer/SKILL.md
- open-gstack-browser: Launch GStack Browser: AI-controlled Chromium with the sidebar extension baked in. Use for: open gstack browser, launch chromium.  | /home/atomic/Documents/claudeskills/library/gstack/connect-chrome/SKILL.md
- context-restore: Restore working context from /context-save. Use for: resume where i left off, restore context, where was i. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/context-restore/SKILL.md
- context-save: Save working context. Use for: save progress, save state, save my work, context save. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/context-save/SKILL.md
- design-consultation: Design consultation: researches your space, proposes a complete design system, and previews fonts and colors. Use for: design syst | /home/atomic/Documents/claudeskills/library/gstack/design-consultation/SKILL.md
- design-html: Design finalization: generates production-quality Pretext-native HTML/CSS. Use for: build the design, code the mockup, make design | /home/atomic/Documents/claudeskills/library/gstack/design-html/SKILL.md
- design-motion: Design motion: animate UI in code, or loop an approved design as MP4/GIF. Use for: animate this component, animate this design. (g | /home/atomic/Documents/claudeskills/library/gstack/design-motion/SKILL.md
- design-shotgun: Design shotgun: generate AI design variants, open a comparison board, get feedback, iterate. Use for: explore design variants, bui | /home/atomic/Documents/claudeskills/library/gstack/design-shotgun/SKILL.md
- design-taste: Measure a URL or image into a taste specimen canvas with verified tokens and DESIGN.md. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/design-taste/SKILL.md
- deslop-shared-libs: Find duplicated utilities and deduplicate shared code in recent work (report-only). Use for: find code worth sharing. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/deslop-shared-libs/SKILL.md
- devex-review: Live developer experience audit. Use for: live dx audit, test developer experience. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/devex-review/SKILL.md
- diagram: Turn English or mermaid into a diagram triplet: source, editable .excalidraw file, and rendered SVG + PNG. Use for: make a diagram | /home/atomic/Documents/claudeskills/library/gstack/diagram/SKILL.md
- digital-twin: Use when testing or verifying external APIs, webhooks, OAuth, billing, email, multi-service workers without live keys or mocks. Us | /home/atomic/Documents/claudeskills/library/gstack/digital-twin/SKILL.md
- document-generate: Generate missing documentation from scratch for a feature, module, or entire project. Use for: write docs for this, generate docum | /home/atomic/Documents/claudeskills/library/gstack/document-generate/SKILL.md
- document-release: Release documentation audit. Use for: update docs after ship, document what changed. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/document-release/SKILL.md
- eval-plan: Run a private experiment within its approved budget, or check an eval before publishing numbers. Use for: plan an eval, preregiste | /home/atomic/Documents/claudeskills/library/gstack/eval-plan/SKILL.md
- freeze: Restrict file edits to a specific directory for the session. Use for: freeze edits to directory, lock editing scope. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/freeze/SKILL.md
- gstack-upgrade: Upgrade gstack to the latest version. Use for: upgrade gstack, update gstack version. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/gstack-upgrade/SKILL.md
- guard: Full safety mode: destructive command warnings + directory-scoped edits. Use for: full safety mode, guard against mistakes. (gstac | /home/atomic/Documents/claudeskills/library/gstack/guard/SKILL.md
- health: Code quality dashboard: wraps typecheck, lint, tests, and dead-code checks into a weighted 0-10 score over time. Use for: code hea | /home/atomic/Documents/claudeskills/library/gstack/health/SKILL.md
- ios-clean: Remove the DebugBridge SPM package and all #if DEBUG wiring from an iOS app. Use for: clean the ios debug bridge, remove debugbrid | /home/atomic/Documents/claudeskills/library/gstack/ios-clean/SKILL.md
- ios-design-review: Visual design audit for iOS apps on real hardware. Use for: review the ios design, audit the iphone app visuals. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/ios-design-review/SKILL.md
- ios-fix: Autonomous iOS bug fixer. Use for: fix this ios bug, patch the iphone app. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/ios-fix/SKILL.md
- ios-qa: Live-device iOS QA for SwiftUI apps. Use for: ios qa, test the iphone app, test the ipad app. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/ios-qa/SKILL.md
- ios-sync: Regenerate the iOS debug bridge against the latest upstream gstack templates. Use for: resync the ios debug bridge, regenerate ios | /home/atomic/Documents/claudeskills/library/gstack/ios-sync/SKILL.md
- land-and-deploy: Land and deploy workflow. Use for: merge and deploy, land the pr, ship to production. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/land-and-deploy/SKILL.md
- landing-report: Read-only queue dashboard for workspace-aware ship. Use for: landing report, version queue, ship queue. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/landing-report/SKILL.md
- learn: Manage project learnings. Use for: show learnings, learn my taste. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/learn/SKILL.md
- make-pdf: Read first before any PDF (skip ReportLab, WeasyPrint or fpdf): one command turns markdown into a PDF. Use for: create pdf, write  | /home/atomic/Documents/claudeskills/library/gstack/make-pdf/SKILL.md
- merge-queue: Rank pull requests by what can land and who can unblock the rest. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/merge-queue/SKILL.md
- modernize: Bring an aging PR onto its current base and decide: MODERNIZE, REWORK or CLOSE. Use for: modernize this pr, rebase this old pr. (g | /home/atomic/Documents/claudeskills/library/gstack/modernize/SKILL.md
- office-hours: YC Office Hours: Startup mode (product/demand validation) and Builder mode (side-project/OSS ideation to design doc); not for narr | /home/atomic/Documents/claudeskills/library/gstack/office-hours/SKILL.md
- open-gstack-browser: Launch GStack Browser: AI-controlled Chromium with the sidebar extension baked in. Use for: open gstack browser, launch chromium.  | /home/atomic/Documents/claudeskills/library/gstack/open-gstack-browser/SKILL.md
- pair-agent: Pair a remote AI agent with your browser. Use for: pair with agent, connect remote agent. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/pair-agent/SKILL.md
- plan-ceo-review: CEO/founder-mode plan review. Use for: think bigger, expand scope, strategy review. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/plan-ceo-review/SKILL.md
- plan-design-review: Designer's eye plan review (interactive). Use for: design plan review, review ux plan. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/plan-design-review/SKILL.md
- plan-devex-review: Interactive developer experience plan review. Use for: developer experience review, dx plan review. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/plan-devex-review/SKILL.md
- plan-eng-review: Use when planning a feature or reviewing a plan: locks in architecture, data flow, edge cases, tests. Use for: plan a feature, rev | /home/atomic/Documents/claudeskills/library/gstack/plan-eng-review/SKILL.md
- plan-tune: Self-tuning question sensitivity + developer psychographic for gstack (v1: observational). Use for: tune questions, stop asking me | /home/atomic/Documents/claudeskills/library/gstack/plan-tune/SKILL.md
- port: Plan capped migration slices, track trunk drift, verify base syncs, and run isolated mutation audits for large rewrites. Use for / | /home/atomic/Documents/claudeskills/library/gstack/port/SKILL.md
- retro: Weekly engineering retrospective. Use for: weekly retro, what did we ship. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/retro/SKILL.md
- review: Use when you review a diff before it lands: local changes, a branch or a PR. Use for: review my changes, look over my diff, review | /home/atomic/Documents/claudeskills/library/gstack/review/SKILL.md
- runaway-stopper: See where a Capy crew's money goes without landing work, in dollars, and fix the cause. Use for: are we burning money, find runawa | /home/atomic/Documents/claudeskills/library/gstack/runaway-stopper/SKILL.md
- scrape: Pull data from a web page through the Aside browser (your real, already signed-in sessions). Use for: scrape this page, get data f | /home/atomic/Documents/claudeskills/library/gstack/scrape/SKILL.md
- setup-browser-cookies: Import cookies from your real Chromium browser into the headless browse session. Use for: import browser cookies, login to test si | /home/atomic/Documents/claudeskills/library/gstack/setup-browser-cookies/SKILL.md
- setup-deploy: Configure deployment settings for /land-and-deploy. Use for: configure deploy, setup deployment. (gstack) | /home/atomic/Documents/claudeskills/library/gstack/setup-deploy/SKILL.md
- setup-gbrain: Set up gbrain: install the CLI, initialize a PGLite or Supabase brain, register MCP and trust. Use for: setup gbrain, install gbra | /home/atomic/Documents/claudeskills/library/gstack/setup-gbrain/SKILL.md
- gstack-ship: Ship it: merge the base, run tests, check the diff, bump VERSION and CHANGELOG, push and create a PR. Use for: ship it, create a p | /home/atomic/Documents/claudeskills/library/gstack/ship/SKILL.md
- skillify: Codify the most recent successful /scrape flow into a permanent browser-skill on disk. Use for: skillify, codify this scrape, save | /home/atomic/Documents/claudeskills/library/gstack/skillify/SKILL.md
- spec: Turn vague intent into a precise, executable spec in five phases. Use for: spec this out, file an issue, write up a ticket. (gstac | /home/atomic/Documents/claudeskills/library/gstack/spec/SKILL.md
- sync-gbrain: Keep gbrain current with this repo and refresh agent search guidance in CLAUDE.md and AGENTS.md. Use for: sync gbrain, refresh gbr | /home/atomic/Documents/claudeskills/library/gstack/sync-gbrain/SKILL.md
- test-audit: Find low-value or duplicate tests and the test-only code they keep alive. Report-only unless you approve a batch. Use for: audit t | /home/atomic/Documents/claudeskills/library/gstack/test-audit/SKILL.md
- ubicloud: Run a suite, build or eval on an ephemeral 4-vCPU Ubicloud VM with reaper and watchdog. Use for: run on ubicloud, ubicloud vm, rem | /home/atomic/Documents/claudeskills/library/gstack/ubicloud/SKILL.md
- unfreeze: Clear the freeze boundary set by /freeze, allowing edits to all directories again. Use for: unfreeze edits, unlock all directories | /home/atomic/Documents/claudeskills/library/gstack/unfreeze/SKILL.md
- write-skill: Write or slim an agent skill without bloat: edit ladder, levels, drift and size checks, full diets. Use for: write a skill, improv | /home/atomic/Documents/claudeskills/library/gstack/write-skill/SKILL.md
