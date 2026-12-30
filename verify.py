#!/usr/bin/env python3
"""Check that every skill loads, every routed name exists and nothing secret is inside."""
import glob
import os
import re
import sys

from build import HUBS, LIB, ROOT, SKILLS, entries, meta, read

SECRETS = {
    "kunci Context7": r"ctx7sk-[0-9a-f]{8}-[0-9a-f-]{20,}",
    "kunci Anthropic": r"sk-ant-(api|oat)\d\d-[A-Za-z0-9_-]{40,}",
    "token GitHub": r"gh[pousr]_[A-Za-z0-9]{36}",
    "private key": r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----\n[A-Za-z0-9+/]{40}",
}
NOT_SKILLS = {"git"}


def main():
    problems = []
    skills = set(os.listdir(SKILLS))
    for folder in sorted(skills):
        path = f"{SKILLS}/{folder}/SKILL.md"
        if not os.path.isfile(path):
            problems.append(f"{folder}: SKILL.md tidak ada")
            continue
        front, _, name, desc = meta(read(path))
        if name != folder or not re.fullmatch(r"[a-z0-9-]{1,64}", folder):
            problems.append(f"{folder}: nama tidak cocok dengan folder ({name})")
        if not 0 < len(desc) <= 1024:
            problems.append(f"{folder}: deskripsi {len(desc)} karakter")
    for hub, (_, pattern, _) in HUBS.items():
        if not entries(pattern):
            problems.append(f"indeks {hub}: kosong")

    rules = read(f"{ROOT}/AGENTS.md")
    routed = set(re.findall(r"`([a-z][a-z0-9-]*)`", rules)) - NOT_SKILLS
    problems += [f"AGENTS.md menyebut skill yang tidak ada: {n}" for n in sorted(routed - skills)]
    pstack = {os.path.basename(p) for p in glob.glob(f"{LIB}/pstack/skills/*")}
    for group in re.findall(r"`pstack` \(([^)]*)\)", rules):
        for word in re.findall(r"[a-z-]+", group):
            if word in {"how", "why", "teach", "architect", "blast-radius", "recall", "interrogate",
                        "poteto-mode"} and word not in pstack:
                problems.append(f"pstack tidak punya skill {word}")
    for playbook in ("bug-fix", "feature", "refactoring", "investigation", "perf-issue"):
        if not os.path.isfile(f"{LIB}/pstack/skills/poteto-mode/playbooks/{playbook}.md"):
            problems.append(f"playbook {playbook} tidak ada")
    if len(rules) > 12000:
        problems.append(f"AGENTS.md {len(rules)} karakter, batas aman 12000")

    for folder, _, files in os.walk(ROOT):
        for name in files:
            path = os.path.join(folder, name)
            if path.startswith(f"{ROOT}/backups") or os.path.getsize(path) > 2_000_000:
                continue
            text = read(path)
            problems += [f"{label} di {os.path.relpath(path, ROOT)}"
                         for label, pattern in SECRETS.items() if re.search(pattern, text)]

    for problem in problems:
        print("GAGAL", problem)
    print(f"verify: {len(skills)} skill, {len(routed)} nama dirutekan, {len(problems)} masalah")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
