#!/usr/bin/env python3
"""Connect this skill library to an AI agent. Never overwrites what the agent already has."""
import argparse
import os
import shutil
import subprocess
import sys
import time

import build

ROOT = build.ROOT
HOME = os.path.expanduser("~")
START, END = "<!-- claudeskills:start -->", "<!-- claudeskills:end -->"
AGENTS = {
    "antigravity": (".gemini/config/skills", ".gemini/AGENTS.md"),
    "codex": (".agents/skills", ".codex/AGENTS.md"),
    "gemini": (".agents/skills", ".gemini/GEMINI.md"),
    "opencode": (".agents/skills", ".config/opencode/AGENTS.md"),
    "cursor": (".agents/skills", None),
    "claude": (".claude/skills", ".claude/CLAUDE.md"),
}
CLAUDE_BUILT_IN = {"code-review", "security-review", "simplify", "run", "dataviz", "deep-research",
                   "consolidate-memory", "claude-api", "skill-creator"}


def backup(path, label):
    folder = f"{ROOT}/backups/{time.strftime('%Y%m%d-%H%M%S')}-{label}"
    os.makedirs(folder, exist_ok=True)
    shutil.move(path, f"{folder}/{os.path.basename(path)}")


def link_skills(agent, target, args):
    linked, kept = 0, []
    if not args.dry_run:
        os.makedirs(target, exist_ok=True)
    for name in sorted(os.listdir(build.SKILLS)):
        source, dest = f"{build.SKILLS}/{name}", f"{target}/{name}"
        if agent == "claude" and name in CLAUDE_BUILT_IN:
            continue
        ours = os.path.islink(dest) and os.path.realpath(dest) == os.path.realpath(source)
        if args.uninstall:
            if ours:
                linked += 1
                if not args.dry_run:
                    os.unlink(dest)
            continue
        if ours:
            continue
        if os.path.lexists(dest):
            if not args.replace:
                kept.append(name)
                continue
            if not args.dry_run:
                backup(dest, agent)
        linked += 1
        if args.dry_run:
            continue
        if args.copy:
            shutil.copytree(source, dest)
        else:
            os.symlink(source, dest, target_is_directory=True)
    verb = "dilepas" if args.uninstall else "dipasang"
    print(f"  {linked} skill {verb} di {target}")
    if kept:
        print(f"  {len(kept)} sudah ada dan dibiarkan (pakai --replace untuk mengganti, yang lama dicadangkan):")
        print("   ", ", ".join(kept))


def write_rules(agent, path, args):
    with open(f"{ROOT}/AGENTS.md") as handle:
        block = f"{START}\n{handle.read().rstrip()}\n{END}\n"
    old = ""
    if os.path.isfile(path):
        with open(path) as handle:
            old = handle.read()
    if START in old and END in old:
        head, rest = old.split(START, 1)
        new = head + ("" if args.uninstall else block) + rest.split(END, 1)[1].lstrip("\n")
    elif args.uninstall:
        return
    else:
        new = (old.rstrip() + "\n\n" if old.strip() else "") + block
    if new == old:
        print(f"  aturan sudah terbaru: {path}")
        return
    print(f"  aturan {'akan ditulis' if args.dry_run else 'ditulis'}: {path}")
    if args.dry_run:
        return
    if old:
        folder = f"{ROOT}/backups/{time.strftime('%Y%m%d-%H%M%S')}-{agent}-rules"
        os.makedirs(folder, exist_ok=True)
        shutil.copy2(path, folder)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as handle:
        handle.write(new)


def warn_conflicts(agent):
    old = f"{HOME}/.gemini/GEMINI.md"
    if agent == "antigravity" and os.path.isfile(old):
        with open(old, errors="ignore") as handle:
            text = handle.read()
        if "skill" in text.lower() and START not in text:
            print(f"  PERHATIAN: {old} punya aturan skill lama yang juga dibaca Antigravity. "
                  "Hapus bagian itu kalau pilihan skill terasa bentrok.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agent", required=True, choices=[*AGENTS, "all"])
    parser.add_argument("--dry-run", action="store_true", help="hanya tampilkan yang akan dilakukan")
    parser.add_argument("--replace", action="store_true", help="ganti skill bernama sama (yang lama dicadangkan)")
    parser.add_argument("--copy", action="store_true", help="salin, bukan symlink (Windows tanpa izin symlink)")
    parser.add_argument("--uninstall", action="store_true", help="lepas symlink dan blok aturan")
    args = parser.parse_args()
    if not args.dry_run:
        build.main()
    names = list(AGENTS) if args.agent == "all" else [args.agent]
    if args.agent == "all":
        names = [n for n in names if os.path.isdir(f"{HOME}/{AGENTS[n][0].split('/')[0]}")
                 and shutil.which({"antigravity": "agy", "cursor": "cursor"}.get(n, n))]
        print("agent terdeteksi:", ", ".join(names) or "tidak ada")
    for agent in names:
        skills, rules = AGENTS[agent]
        print(f"[{agent}]")
        link_skills(agent, f"{HOME}/{skills}", args)
        if rules:
            write_rules(agent, f"{HOME}/{rules}", args)
        elif not args.uninstall:
            print(f"  Cursor tidak membaca file aturan global: tempel isi {ROOT}/AGENTS.md ke Settings > Rules.")
        warn_conflicts(agent)
    if not args.uninstall and not args.dry_run:
        sys.exit(subprocess.call([sys.executable, f"{ROOT}/verify.py"]))


if __name__ == "__main__":
    main()
