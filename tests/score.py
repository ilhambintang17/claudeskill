#!/usr/bin/env python3
"""Score routing answers. Usage: python3 score.py answers.txt ("number. skill+skill" per line)."""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def names(text):
    return set(re.findall(r"[a-z0-9][a-z0-9-]*", text.lower()))


def main():
    with open(sys.argv[1]) as handle:
        answers = dict(re.findall(r"^\s*(\d+)\s*[.):\t]\s*(.+)$", handle.read(), re.M))
    with open(f"{HERE}/key.tsv") as handle:
        key = [line.split("\t") for line in handle.read().split("\n") if line]
    wrong = 0
    for number, expected in key:
        got = names(answers.get(number, ""))
        if "+" in expected:
            ok = names(expected.replace("+", " ")) <= got
        else:
            ok = bool(set(expected.split("|")) & got)
        if not ok:
            wrong += 1
            print(f"BEDA {number}: harap {expected}, dapat {answers.get(number, '(kosong)')}")
    print(f"{len(key) - wrong}/{len(key)} cocok")
    sys.exit(1 if wrong else 0)


if __name__ == "__main__":
    main()
