#!/usr/bin/env python3
"""Manual updater. `check` changes nothing; `apply` replaces chosen units from their source repos."""
import argparse
import glob
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.abspath(__file__))
LIBRARY = os.path.expanduser("~/Documents/skill")
ALWAYS = {".git", "node_modules", ".venv", "__pycache__", ".DS_Store", ".codegraph", "graphify-out"}


def run(*cmd, timeout=600):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)


def load():
    with open(f"{ROOT}/sources.json") as handle:
        return json.load(handle)


def latest(repo, cache):
    if repo not in cache:
        out = run("git", "ls-remote", repo, "HEAD", timeout=60).stdout.split()
        cache[repo] = out[0] if out else None
    return cache[repo]


def status(unit, cache):
    if unit["policy"] == "original" or not unit["repo"]:
        return "original"
    head = latest(unit["repo"], cache)
    if head is None:
        return "repo tidak terjangkau"
    if unit["commit"] == head:
        return "terbaru"
    return "ada versi baru" if unit["commit"] else "versi belum tercatat"


def check(data):
    cache, groups = {}, {}
    for unit in data["units"]:
        state = status(unit, cache)
        if unit["policy"] == "manual":
            state += " (manual)"
        groups.setdefault(state, []).append(unit["name"])
    for state, names in sorted(groups.items()):
        print(f"{state} [{len(names)}]: {', '.join(names)}")
    print("\nTerapkan: python3 update.py apply NAMA...  atau  apply --all")


def fetch(repo, sub, folder):
    """Clone only the wanted path; large repos stay small on slow links."""
    if run("git", "clone", "-q", "--depth", "1", "--filter=blob:none", "--no-checkout", repo, folder).returncode:
        return None
    if sub != ".":
        run("git", "-C", folder, "sparse-checkout", "set", "--no-cone", f"/{sub}/", "/LICENSE*")
    if run("git", "-C", folder, "-c", "core.hooksPath=/dev/null", "checkout", "-q").returncode:
        return None
    return run("git", "-C", folder, "rev-parse", "HEAD").stdout.strip()


def ignore_for(root, extra):
    def ignore(folder, names):
        out = []
        for name in names:
            path = os.path.join(folder, name)
            secret = name == ".env" or (name.startswith(".env.") and not name.endswith((".example", ".sample")))
            outside = os.path.islink(path) and not os.path.realpath(path).startswith(root + os.sep)
            broken = os.path.islink(path) and not os.path.exists(path)
            if name in ALWAYS or name in extra or secret or outside or broken:
                out.append(name)
        return out
    return ignore


def apply_unit(unit, stamp):
    with tempfile.TemporaryDirectory() as tmp:
        clone = f"{tmp}/repo"
        commit = fetch(unit["repo"], unit["path"], clone)
        source = os.path.normpath(f"{clone}/{unit['path']}")
        if not commit or not os.path.isdir(source):
            print(f"GAGAL {unit['name']}: tidak bisa mengambil {unit['path']} dari {unit['repo']}")
            return False
        dest = f"{ROOT}/{unit['dest']}"
        staged = f"{tmp}/staged"
        shutil.copytree(os.path.realpath(source), staged,
                        ignore=ignore_for(os.path.realpath(clone), set(unit["exclude"])))
        if unit["dest"].startswith("skills/") and not os.path.isfile(f"{staged}/SKILL.md"):
            print(f"GAGAL {unit['name']}: versi baru tidak punya SKILL.md, yang lama dipertahankan")
            return False
        keep = f"{ROOT}/backups/{stamp}/{unit['name']}"
        os.makedirs(os.path.dirname(keep), exist_ok=True)
        shutil.move(dest, keep)
        shutil.move(staged, dest)
        unit["commit"] = commit
        print(f"ok    {unit['name']} -> {commit[:8]} (lama: {keep})")
        return True


def apply(data, args):
    wanted = [u for u in data["units"] if args.all or u["name"] in args.names]
    unknown = set(args.names) - {u["name"] for u in data["units"]}
    if unknown:
        sys.exit(f"tidak dikenal: {', '.join(sorted(unknown))}")
    cache, stamp, failed = {}, time.strftime("%Y%m%d-%H%M%S"), 0
    for unit in wanted:
        state = status(unit, cache)
        if state in ("original", "terbaru"):
            continue
        if unit["policy"] == "manual" and not args.force:
            print(f"lewati {unit['name']}: manual ({unit['note'] or 'ada perubahan lokal'})")
            continue
        failed += not apply_unit(unit, stamp)
        with open(f"{ROOT}/sources.json", "w") as handle:
            json.dump(data, handle, indent=1)
    code = subprocess.call([sys.executable, f"{ROOT}/build.py"])
    code |= subprocess.call([sys.executable, f"{ROOT}/verify.py"])
    sys.exit(1 if failed or code else 0)


def claude():
    """Update Claude Code's own copies: git repos, index skills and plugins."""
    repos = [LIBRARY, *glob.glob(f"{LIBRARY}/*"), *glob.glob(f"{LIBRARY}/packs/*")]
    for repo in sorted(r for r in repos if os.path.isdir(f"{r}/.git")):
        result = run("git", "-C", repo, "pull", "--ff-only", "-q")
        lines = result.stderr.strip().splitlines()
        print(f"{'ok   ' if result.returncode == 0 else 'GAGAL'} {os.path.relpath(repo, LIBRARY)} "
              f"{lines[-1] if result.returncode and lines else ''}")
    if os.path.isfile(f"{LIBRARY}/packs/build-hubs.py"):
        print(run(sys.executable, f"{LIBRARY}/packs/build-hubs.py").stdout.strip().splitlines()[-1])
    for plugin in ("pstack@cursor-plugins", "claude-mem@thedotmack"):
        result = run("claude", "plugin", "update", plugin)
        print((result.stdout or result.stderr).strip().splitlines()[-1])
    print("\nTanpa riwayat git, unduh ulang manual dari sumbernya:")
    sources = {u["name"]: u["repo"] for u in load()["units"] if u["repo"]}
    for folder in sorted(glob.glob(f"{LIBRARY}/packs/*")):
        name = os.path.basename(folder)
        if os.path.isdir(folder) and not name.startswith("_") and not os.path.isdir(f"{folder}/.git"):
            print(f"  {name}: {sources.get(name, 'lihat SOURCES.md')}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["check", "apply", "claude"])
    parser.add_argument("names", nargs="*")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--force", action="store_true", help="timpa juga unit manual (tambahan lokal hilang)")
    args = parser.parse_args()
    if args.command == "check":
        check(load())
    elif args.command == "claude":
        claude()
    elif args.names or args.all:
        apply(load(), args)
    else:
        parser.error("apply butuh nama skill atau --all")


if __name__ == "__main__":
    main()
