---
name: gsd
description: "GSD: turn a rough idea into a phased roadmap, then plan, execute and verify phase by phase."
---

# gsd

This is an index. Pick the one skill that matches the task, read its SKILL.md at the path shown, and follow it. Relative paths inside that file start from its folder.

The user's limits still apply: no commit, push, publish, payment, message, hook install or settings change without a request.

Where a file says `~/.claude/gsd-core`, use `/home/atomic/Documents/claudeskills/library/gsd-core/gsd-core`. CLI: `node /home/atomic/Documents/claudeskills/library/gsd-core/gsd-core/bin/gsd-tools.cjs`. Never run the GSD installer.

## Skills

- gsd-add-tests: Generate tests for a completed phase based on UAT criteria and implementation | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-add-tests/SKILL.md
- gsd-ai-integration-phase: Generate an AI-SPEC.md design contract for phases that involve building AI systems. | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-ai-integration-phase/SKILL.md
- gsd-audit-fix: Autonomous audit-to-fix pipeline — find issues, classify, fix, test, commit | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-audit-fix/SKILL.md
- gsd-audit-milestone: Audit milestone completion against original intent before archiving | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-audit-milestone/SKILL.md
- gsd-audit-uat: Cross-phase audit of all outstanding UAT and verification items | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-audit-uat/SKILL.md
- gsd-autonomous: Run all remaining phases autonomously — discuss→plan→execute per phase | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-autonomous/SKILL.md
- gsd-capture: Capture ideas, tasks, notes, and seeds to their destination | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-capture/SKILL.md
- gsd-cleanup: Archive accumulated phase directories from completed milestones | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-cleanup/SKILL.md
- gsd-code-review: Review source files changed during a phase for bugs, security issues, and code quality problems | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-code-review/SKILL.md
- gsd-complete-milestone: Archive completed milestone and prepare for next version | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-complete-milestone/SKILL.md
- gsd-config: Configure GSD settings — workflow toggles, advanced knobs, integrations, and model profile | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-config/SKILL.md
- gsd-debug: Systematic debugging with persistent state across context resets | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-debug/SKILL.md
- gsd-discuss-phase: Gather phase context through adaptive questioning before planning. | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-discuss-phase/SKILL.md
- gsd-docs-update: Generate or update project documentation verified against the codebase | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-docs-update/SKILL.md
- gsd-eval-review: Audit an executed AI phase's evaluation coverage and produce an EVAL-REVIEW.md remediation plan. | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-eval-review/SKILL.md
- gsd-execute-phase: Execute all plans in a phase with wave-based parallelization | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-execute-phase/SKILL.md
- gsd-explore: Socratic ideation and idea routing — think through ideas before committing to plans | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-explore/SKILL.md
- gsd-extract-learnings: Extract decisions, lessons, patterns, and surprises from completed phase artifacts | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-extract-learnings/SKILL.md
- gsd-fast: Execute a trivial task inline — no subagents, no planning overhead | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-fast/SKILL.md
- gsd-forensics: Post-mortem investigation for failed GSD workflows — diagnoses what went wrong. | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-forensics/SKILL.md
- gsd-graphify: Build, query, and inspect the project knowledge graph in .planning/graphs/ | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-graphify/SKILL.md
- gsd-health: Diagnose planning directory health and optionally repair issues | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-health/SKILL.md
- gsd-help: Show available GSD commands and usage guide | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-help/SKILL.md
- gsd-import: Ingest external plans with conflict detection against project decisions before writing anything. | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-import/SKILL.md
- gsd-inbox: Triage and review open GitHub issues and PRs against project templates and contribution guidelines. | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-inbox/SKILL.md
- gsd-ingest-docs: Bootstrap or merge a .planning/ setup from existing ADRs, PRDs, SPECs, and docs in a repo. | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-ingest-docs/SKILL.md
- gsd-manager: Interactive command center for managing multiple phases from one terminal | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-manager/SKILL.md
- gsd-map-codebase: Analyze codebase with parallel mapper agents to produce .planning/codebase/ documents | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-map-codebase/SKILL.md
- gsd-mempalace-capture: File a phase artifact into MemPalace; mirror decision facts into its temporal KG | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-mempalace-capture/SKILL.md
- gsd-mempalace-recall: Recall decisions, patterns, and surprises from MemPalace before planning | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-mempalace-recall/SKILL.md
- gsd-milestone-summary: Generate a comprehensive project summary from milestone artifacts for team onboarding and review | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-milestone-summary/SKILL.md
- gsd-mvp-phase: Plan a phase as a vertical MVP slice — user story, SPIDR splitting, then plan-phase | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-mvp-phase/SKILL.md
- gsd-new-milestone: Start a new milestone cycle — update PROJECT.md and route to requirements | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-new-milestone/SKILL.md
- gsd-new-project: Initialize a new project with deep context gathering and PROJECT.md | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-new-project/SKILL.md
- gsd-next: Smart entry — detect project state and route to the right next GSD action. | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-next/SKILL.md
- gsd-ns-context: codebase intel | map graphify docs learnings mempalace | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-ns-context/SKILL.md
- gsd-ns-ideate: exploration capture | explore sketch spike spec capture | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-ns-ideate/SKILL.md
- gsd-ns-manage: config workspace | workstreams thread update ship inbox | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-ns-manage/SKILL.md
- gsd-ns-project: project lifecycle | milestones audits summary | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-ns-project/SKILL.md
- gsd-ns-review: quality gates | code review debug audit security eval ui | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-ns-review/SKILL.md
- gsd-ns-workflow: workflow | discuss plan execute verify phase progress | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-ns-workflow/SKILL.md
- gsd-onboard: Guide existing codebase onboarding through mapping, doc ingest, and planning setup | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-onboard/SKILL.md
- gsd-pause-work: Create context handoff when pausing work mid-phase | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-pause-work/SKILL.md
- gsd-phase: CRUD for phases in ROADMAP.md — add, insert, remove, or edit phases | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-phase/SKILL.md
- gsd-plan-phase: Create detailed phase plan (PLAN.md) with verification loop | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-plan-phase/SKILL.md
- gsd-plan-review-convergence: Cross-AI plan convergence - replan until review concerns are resolved. | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-plan-review-convergence/SKILL.md
- gsd-pr-branch: Create a clean PR branch by filtering out .planning/ commits — ready for code review | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-pr-branch/SKILL.md
- gsd-profile-user: Generate developer behavioral profile and create Claude-discoverable artifacts | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-profile-user/SKILL.md
- gsd-progress: Check progress, advance workflow, or dispatch freeform intent — the unified GSD situational command | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-progress/SKILL.md
- gsd-quick: Execute a quick task with GSD guarantees (atomic commits, state tracking) but skip optional agents | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-quick/SKILL.md
- gsd-resume-work: Resume work from previous session with full context restoration | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-resume-work/SKILL.md
- gsd-review-backlog: Review and promote backlog items to active milestone | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-review-backlog/SKILL.md
- gsd-review: Request cross-AI peer review of phase plans from external AI CLIs | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-review/SKILL.md
- gsd-secure-phase: Retroactively verify threat mitigations for a completed phase | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-secure-phase/SKILL.md
- gsd-settings: Configure GSD workflow toggles and model profile | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-settings/SKILL.md
- gsd-ship: Create PR, run review, and prepare for merge after verification passes | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-ship/SKILL.md
- gsd-sketch: Sketch UI/design ideas with throwaway HTML mockups, or propose what to sketch next (frontier mode) | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-sketch/SKILL.md
- gsd-spec-phase: Clarify WHAT a phase delivers with ambiguity scoring; produces a SPEC.md before discuss-phase. | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-spec-phase/SKILL.md
- gsd-spike: Spike an idea through experiential exploration, or propose what to spike next (frontier mode) | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-spike/SKILL.md
- gsd-stats: Display project statistics — phases, plans, requirements, git metrics, and timeline | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-stats/SKILL.md
- gsd-surface: Toggle which skills are surfaced — apply a profile, list, or disable a cluster without reinstall | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-surface/SKILL.md
- gsd-thread: Manage persistent context threads for cross-session work | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-thread/SKILL.md
- gsd-ui-phase: Generate UI design contract (UI-SPEC.md) for frontend phases | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-ui-phase/SKILL.md
- gsd-ui-review: Retroactive 6-pillar visual audit of implemented frontend code | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-ui-review/SKILL.md
- gsd-ultraplan-phase: [BETA] Offload plan phase to Claude Code's ultraplan cloud; review in browser and import back. | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-ultraplan-phase/SKILL.md
- gsd-undo: Safe git revert. Roll back phase or plan commits using the phase manifest with dependency checks. | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-undo/SKILL.md
- gsd-update: Update GSD to latest version with changelog display | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-update/SKILL.md
- gsd-validate-phase: Retroactively audit and fill Nyquist validation gaps for a completed phase | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-validate-phase/SKILL.md
- gsd-verify-work: Validate built features through conversational UAT | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-verify-work/SKILL.md
- gsd-workspace: Manage GSD workspaces — create, list, or remove isolated workspace environments | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-workspace/SKILL.md
- gsd-workstreams: Manage parallel workstreams — list, create, switch, status, progress, complete, and resume | /home/atomic/Documents/claudeskills/library/gsd-core/skills/gsd-workstreams/SKILL.md
