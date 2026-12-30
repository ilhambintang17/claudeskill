#!/usr/bin/env python3
"""Fix skill frontmatter, generate index skills, AGENTS.md and the catalogs. Safe to re-run."""
import glob
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
SKILLS = f"{ROOT}/skills"
LIB = f"{ROOT}/library"

HUBS = {
    "pstack": ("Engineering workflow by Lauren Tan: poteto-mode with playbooks (bug-fix, feature, refactoring, "
               "perf, investigation), architect, how, why, teach, recall, blast-radius, interrogate, TDD.",
               "pstack/skills/*",
               f"For multi-file work read `{LIB}/pstack/skills/poteto-mode/SKILL.md` first, then one file from its "
               "`playbooks/` folder. Ignore its autonomy, shipping and PR steps unless the user asked."),
    "matt-pocock": ("Matt Pocock engineering skills: grill a plan, write a spec, split into tickets, domain "
                    "modelling, deepen architecture, handoff notes, triage.",
                    "matt-pocock/skills/*/*", "Its tdd, code-review and teach are used only when asked for by name."),
    "marketing-skills": ("Marketing: copywriting, SEO, ads, pricing, launch, emails, CRO, growth, positioning.",
                         "marketingskills/skills/*", "Draft only. Never post, send or spend without a request."),
    "bmad-method": ("BMAD Method: brief, PRD, architecture, epics and stories with role agents.",
                    "bmad-method/*/*",
                    "Many steps need a `_bmad/` folder in the project: `npx -y bmad-method install` inside it, and "
                    "say what it added. bmad-build is deprecated; use bmad-agent-dev."),
    "gsd": ("GSD: turn a rough idea into a phased roadmap, then plan, execute and verify phase by phase.",
            "gsd-core/skills/*",
            f"Where a file says `~/.claude/gsd-core`, use `{LIB}/gsd-core/gsd-core`. CLI: "
            f"`node {LIB}/gsd-core/gsd-core/bin/gsd-tools.cjs`. Never run the GSD installer."),
    "gstack": ("GStack: pre-ship review, QA, security audit, product and engineering plan reviews, retro.",
               "gstack/*",
               f"Where a file says `~/.claude/skills/gstack`, use `{LIB}/gstack`. Skip `!` preamble lines, "
               "telemetry and self-update. Never run `./setup`. Do not ship or deploy unless asked."),
    "ecc": ("ECC library of 300+ language, framework, testing, security and devops skills. Use when no more "
            "specific skill covers the stack.", "ecc/*", "Only skills are included, no ECC hooks or rules."),
    "openmontage": ("OpenMontage video studio: script, footage, voice, music, subtitles and render from a brief.",
                    "openmontage/.agents/skills/*",
                    f"Work inside `{LIB}/openmontage`, read AGENT_GUIDE.md first and set up its `.venv`. Ask before "
                    "anything that costs money."),
    "career-ops": ("Job search: scan portals, score a job post against a CV, tailor a CV, track applications.",
                   "career-ops/.claude/skills/*",
                   f"User data lives in `~/career-ops` (`npx -y @santifer/career-ops init`). Code: "
                   f"`{LIB}/career-ops`. Never submit or send anything without a request."),
    "superpowers": ("Superpowers process skills: brainstorming, writing and executing plans, TDD, systematic "
                    "debugging, git worktrees. Use only when nothing more specific fits or the user asks.",
                    "superpowers/*", "The user's routing rules win over the 1% rule in using-superpowers."),
    "claude-mem": ("Cross-session memory skills (search past work, handoff, plans). Needs claude-mem installed.",
                   "claude-mem/*", "Install first: `npx claude-mem install --ide <agent>`."),
    "desktop-commander": ("Computer health check, AI tool setup, knowledge base, Obsidian vault, terminal. Needs "
                          "the Desktop Commander MCP server.", "desktop-commander/*", "Read-only unless asked."),
    "repo-dev": ("Maintainer skills for the RTK and CodeGraph repositories only.", "repo-dev/*",
                 "Use only while working inside those repositories."),
}
INLINE_LIMIT = 80


def read(path):
    with open(path, errors="ignore") as handle:
        return handle.read()


def meta(text):
    """Return (frontmatter lines, body, name, description) of a SKILL.md."""
    match = re.match(r"^---\s*\n(.*?)\n---[ \t]*\n?(.*)$", text, re.S)
    front, body = (match.group(1).split("\n"), match.group(2)) if match else ([], text)
    name = desc = ""
    for index, line in enumerate(front):
        if line.startswith("name:"):
            name = line[5:].strip().strip("\"'")
        if line.startswith("description:"):
            parts = [line[12:].strip()]
            for extra in front[index + 1:]:
                if not extra[:1] in (" ", "\t"):
                    break
                parts.append(extra.strip())
            if parts[0] in (">", "|", ">-", "|-", ">+", "|+"):
                parts = parts[1:]
            desc = " ".join(p for p in parts if p).strip().strip("\"'")
    return front, body, name, desc


def drop_key(front, key):
    out, skipping = [], False
    for line in front:
        if line.startswith(key + ":"):
            skipping = True
            continue
        if skipping and (line[:1] in (" ", "\t") or not line.strip()):
            continue
        skipping = False
        out.append(line)
    return out


def normalise(folder):
    """Make a skill valid for every agent: name matches folder, description at most 1024 chars."""
    path = f"{SKILLS}/{folder}/SKILL.md"
    front, body, name, desc = meta(read(path))
    if name == folder and 0 < len(desc) <= 1024 and len(front) and ": " not in front_value(front):
        return
    if not desc:
        desc = next((l.strip("# ").strip() for l in body.split("\n") if l.strip()), folder)
    if len(desc) > 1024:
        desc = desc[:1020].rsplit(" ", 1)[0] + "..."
    front = drop_key(drop_key(front, "name"), "description")
    header = [f"name: {folder}", f"description: {json.dumps(desc, ensure_ascii=False)}", *front]
    with open(path, "w") as handle:
        handle.write("---\n" + "\n".join(header) + "\n---\n" + body)


def front_value(front):
    """An unquoted description holding ': ' breaks strict YAML parsers."""
    for line in front:
        if line.startswith("description:"):
            value = line[12:].strip()
            return "" if value[:1] in ('"', "'", ">", "|") else value
    return ""


def entries(pattern):
    found = []
    for path in sorted(glob.glob(f"{LIB}/{pattern}/SKILL.md", include_hidden=True)):
        _, _, name, desc = meta(read(path))
        found.append((name or os.path.basename(os.path.dirname(path)), desc[:130], path))
    return found


def build_hub(name, description, pattern, note):
    rows = [f"- {n}: {d} | {p}" for n, d, p in entries(pattern)]
    hub = f"{SKILLS}/{name}"
    os.makedirs(hub, exist_ok=True)
    if len(rows) > INLINE_LIMIT:
        with open(f"{hub}/INDEX.md", "w") as handle:
            handle.write("\n".join(rows) + "\n")
        listing = (f"{len(rows)} skills are listed in `{hub}/INDEX.md`, one per line. Do not read the whole "
                   "file: search it for two or three keywords of the task.")
    else:
        listing = "\n".join(rows)
    with open(f"{hub}/SKILL.md", "w") as handle:
        handle.write(f"""---
name: {name}
description: {json.dumps(description)}
---

# {name}

This is an index. Pick the one skill that matches the task, read its SKILL.md at the path shown, and follow it. Relative paths inside that file start from its folder.

The user's limits still apply: no commit, push, publish, payment, message, hook install or settings change without a request.

{note}

## Skills

{listing}
""")
    return len(rows)


def catalog(units):
    lines = ["# Katalog skill", "", "Dibuat otomatis oleh `build.py`.", "", "## Skill yang terlihat agent", ""]
    for folder in sorted(os.listdir(SKILLS)):
        _, _, _, desc = meta(read(f"{SKILLS}/{folder}/SKILL.md"))
        lines.append(f"- `{folder}`: {desc[:160]}")
    lines += ["", "## Isi paket (dipakai lewat skill indeks)", ""]
    for hub, (_, pattern, _) in HUBS.items():
        names = [n for n, _, _ in entries(pattern)]
        lines.append(f"- `{hub}` ({len(names)}): {', '.join(names)}")
    with open(f"{ROOT}/CATALOG.md", "w") as handle:
        handle.write("\n".join(lines) + "\n")

    rows = ["# Sumber tiap skill", "", "Dibuat otomatis dari `sources.json`.", "",
            "- `auto`: `update.py apply` boleh menggantinya.",
            "- `manual`: berisi tambahan lokal atau asalnya belum pasti; dilewati kecuali `--force`.",
            "- `original`: ditulis lokal, tidak punya repo asal.", "",
            "| Skill / paket | Sumber | Folder di repo asal | Lisensi | Update | Catatan |", "|---|---|---|---|---|---|"]
    for u in sorted(units, key=lambda u: u["name"]):
        rows.append(f"| `{u['name']}` | {u['repo'] or '-'} | {u['path'] or '-'} | {u['license']} | {u['policy']} "
                    f"| {u['note']} |")
    with open(f"{ROOT}/SOURCES.md", "w") as handle:
        handle.write("\n".join(rows) + "\n")


def main():
    for hub, (description, pattern, note) in HUBS.items():
        build_hub(hub, description, pattern, note)
    for folder in sorted(os.listdir(SKILLS)):
        normalise(folder)
    rules = read(f"{ROOT}/AGENTS.template.md").replace("{{ROOT}}", ROOT)
    with open(f"{ROOT}/AGENTS.md", "w") as handle:
        handle.write(rules)
    catalog(json.loads(read(f"{ROOT}/sources.json"))["units"])
    print(f"build: {len(os.listdir(SKILLS))} skill, AGENTS.md {len(rules)} karakter")


if __name__ == "__main__":
    main()
