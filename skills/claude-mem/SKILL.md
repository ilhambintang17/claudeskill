---
name: claude-mem
description: "Cross-session memory skills (search past work, handoff, plans). Needs claude-mem installed."
---

# claude-mem

This is an index. Pick the one skill that matches the task, read its SKILL.md at the path shown, and follow it. Relative paths inside that file start from its folder.

The user's limits still apply: no commit, push, publish, payment, message, hook install or settings change without a request.

Install first: `npx claude-mem install --ide <agent>`.

## Skills

- 2026: Open my personal Claude-Mem 2026 Year in Review from local memory. Run only on request, including /2026 or $2026. | /home/atomic/Documents/claudeskills/library/claude-mem/2026/SKILL.md
- agent-cost-report: Believable agent cost report for any period, default the last 7 full days PT, not counting today. Measured tokens from Claude Code | /home/atomic/Documents/claudeskills/library/claude-mem/agent-cost-report/SKILL.md
- babysit: Watch a pull request or review cycle until it is ready to merge. Use when asked to babysit, monitor, or keep checking PR comments, | /home/atomic/Documents/claudeskills/library/claude-mem/babysit/SKILL.md
- backup-setup: Set up, check, or restore local claude-mem database snapshots. Use when the user says "set up backups", "back up my memories", "ba | /home/atomic/Documents/claudeskills/library/claude-mem/backup-setup/SKILL.md
- build-and-release: Fully automate building and releasing a coding task. | /home/atomic/Documents/claudeskills/library/claude-mem/build-and-release/SKILL.md
- build: Fully automate a coding task with make-plan, do, and babysit. | /home/atomic/Documents/claudeskills/library/claude-mem/build/SKILL.md
- ccs-align: Run the CCS Align seat's hourly breathing cycle — prove the local claude-mem worker is healthy, pull needle observations through s | /home/atomic/Documents/claudeskills/library/claude-mem/ccs-align/SKILL.md
- childhood: Babysit a shipped release after merge, publication, or deployment. Verify published packages, production behavior, installed plugi | /home/atomic/Documents/claudeskills/library/claude-mem/childhood/SKILL.md
- cloud-sync: Set up or check claude-mem cloud sync with cmem.ai Pro. Use when the user says "set up cloud sync", "sync my memories", "cmem pro" | /home/atomic/Documents/claudeskills/library/claude-mem/cloud-sync/SKILL.md
- codex-setup: Verify Claude-Mem in Codex Desktop after installation or when the user asks whether this Codex checkout captures and recalls memor | /home/atomic/Documents/claudeskills/library/claude-mem/codex-setup/SKILL.md
- design-is: Audit a design against Dieter Rams' ten "Good design is..." principles, then hand off a /make-plan prompt for one of three outcome | /home/atomic/Documents/claudeskills/library/claude-mem/design-is/SKILL.md
- do: Execute a phased implementation plan using subagents. Use when asked to execute, run, or carry out a plan — especially one created | /home/atomic/Documents/claudeskills/library/claude-mem/do/SKILL.md
- gbrain: Bring the user's GBrain pages into Claude-Mem as observations, then search them with mem-search. Use when the user wants to import | /home/atomic/Documents/claudeskills/library/claude-mem/gbrain/SKILL.md
- handoff: Generate a HANDOFF.md that captures goal, current state, files touched, failed attempts, and next steps — so a fresh Claude sessio | /home/atomic/Documents/claudeskills/library/claude-mem/handoff/SKILL.md
- how-it-works: Explain how claude-mem captures observations, when memory injection kicks in, and where data lives. Use when the user asks "how do | /home/atomic/Documents/claudeskills/library/claude-mem/how-it-works/SKILL.md
- knowledge-agent: Build and query AI-powered knowledge bases from claude-mem observations. Use when users want to create focused "brains" from their | /home/atomic/Documents/claudeskills/library/claude-mem/knowledge-agent/SKILL.md
- learn-codebase: Prime a codebase by reading every source file in full. Use when starting work on a new or unfamiliar project, or when the user ask | /home/atomic/Documents/claudeskills/library/claude-mem/learn-codebase/SKILL.md
- make-plan: Create a detailed, phased implementation plan with documentation discovery. Use when asked to plan a feature, task, or multi-step  | /home/atomic/Documents/claudeskills/library/claude-mem/make-plan/SKILL.md
- mem-search: Smart search (default). Search claude-mem's persistent cross-session memory database in three steps — search, timeline, then selec | /home/atomic/Documents/claudeskills/library/claude-mem/mem-search/SKILL.md
- mode-creator: Interactively create, install, activate, and verify custom claude-mem modes, including domain-specific observation types, concept  | /home/atomic/Documents/claudeskills/library/claude-mem/mode-creator/SKILL.md
- oh-my-issues: Cluster a GitHub issue backlog by root cause into a small set of plan-master issues, redirect children with a standardized comment | /home/atomic/Documents/claudeskills/library/claude-mem/oh-my-issues/SKILL.md
- owner-goals: Map what the owner wants from the prompts they typed themselves (prompts an agent wrote are left out), then sort it into focus are | /home/atomic/Documents/claudeskills/library/claude-mem/owner-goals/SKILL.md
- pathfinder: Map a codebase into feature-grouped flowcharts, identify duplicated concerns across features, and propose a unified architecture.  | /home/atomic/Documents/claudeskills/library/claude-mem/pathfinder/SKILL.md
- release: Fully automate a release with version-bump and childhood. | /home/atomic/Documents/claudeskills/library/claude-mem/release/SKILL.md
- repo-index-trace: Locate code, check blast radius (dependents and dependencies), read line-numbered snippets, and see current reviewed checkout deci | /home/atomic/Documents/claudeskills/library/claude-mem/repo-index-trace/SKILL.md
- request-progress: Group recent conversations into overall requests, review each one's progress from memory, sort each into one of the owner's focus  | /home/atomic/Documents/claudeskills/library/claude-mem/request-progress/SKILL.md
- screenpipe: Search screen and audio history recorded by Screenpipe and optionally save selected context into claude-mem. Use when the user ask | /home/atomic/Documents/claudeskills/library/claude-mem/screenpipe/SKILL.md
- set-mode: Set the claude-mem observation mode for one project only, by writing its .claude-mem.json. Use when asked to "set mode", "change m | /home/atomic/Documents/claudeskills/library/claude-mem/set-mode/SKILL.md
- smart-explore: Token-optimized structural code search using tree-sitter AST parsing. Use instead of reading full files when you need to understan | /home/atomic/Documents/claudeskills/library/claude-mem/smart-explore/SKILL.md
- standup: Facilitate a read-only standup across git worktrees, branches, or PRs to compare changes and produce one consolidation plan. | /home/atomic/Documents/claudeskills/library/claude-mem/standup/SKILL.md
- timeline-report: Generate a "Journey Into [Project]" narrative report analyzing a project's entire development history from claude-mem's timeline.  | /home/atomic/Documents/claudeskills/library/claude-mem/timeline-report/SKILL.md
- top-of-mind: Keep the user's standing rules and the tools for their jobs in top of mind, the short list Claude-Mem checks on every prompt. Use  | /home/atomic/Documents/claudeskills/library/claude-mem/top-of-mind/SKILL.md
- version-bump: Maintainer release workflow for the thedotmack/claude-mem repository only. Handles version increments across package.json, marketp | /home/atomic/Documents/claudeskills/library/claude-mem/version-bump/SKILL.md
- weekly-digests: Generate a serial week-by-week narrative digest of a project's full claude-mem timeline. Splits the timeline into per-ISO-week fil | /home/atomic/Documents/claudeskills/library/claude-mem/weekly-digests/SKILL.md
- what-the: What the? Use when the user wants a plain-English breakdown of something technical — the who, what, where, why, and when. | /home/atomic/Documents/claudeskills/library/claude-mem/what-the/SKILL.md
- wowerpoint: Turn one document into a kawaii NotebookLM slide deck. Use for "wowerpoint this", "make a deck about <file>", "turn this report in | /home/atomic/Documents/claudeskills/library/claude-mem/wowerpoint/SKILL.md
