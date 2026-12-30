---
name: skill-updater
description: Update installed skills from their source repositories. Manual only - use it ONLY when the user explicitly asks to update, upgrade or check for new versions of skills ("update skill", "cek versi skill terbaru", /skill-updater). Never run it on your own.
---

# Skill updater

This runs only on an explicit request. Do not schedule it, do not run it as part of another task.

The exported library is at `$CLAUDESKILLS_DIR`, default `~/Documents/claudeskills`. The script is `update.py` in that folder and `sources.json` lists where every skill came from.

## Steps

1. Check, which changes nothing:
   `python3 ~/Documents/claudeskills/update.py check`
2. Show the user which units are outdated, which are `manual` (local edits or unknown origin) and which are `original` (no upstream).
3. Apply only what the user asked for:
   `python3 ~/Documents/claudeskills/update.py apply NAME [NAME...]` or `apply --all`
   `manual` units are skipped unless `--force` is given. `--force` overwrites local additions: say so and get a clear yes first.
4. The script backs up the old copy to `backups/`, rebuilds the index skills and runs `verify.py`. Report its output, including failures.
5. Before installing a new version, look at what changed in scripts and hooks. Do not run a pack's installer and do not add hooks or permission rules.

## Claude Code's own copy

`python3 ~/Documents/claudeskills/update.py claude` pulls the git repositories under `~/Documents/skill`, rebuilds the index skills, updates the installed plugins and lists folders that have no git history with their source URL.

## Unit with no source

Search GitHub by the `name:` line and by a distinctive sentence from SKILL.md (`gh search code "..."`, `gh search repos "..."`). Record the repo in `sources.json` only when the content matches. If nothing matches, say so and leave the unit as `manual`.
