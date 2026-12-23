#!/usr/bin/env python3
"""Refresh officials.json.

Pulls officials.json from the danpune/greencard-checklist project, which rebuilds it daily from
senate.gov, clerk.house.gov, the National Governors Association and the USCIS test updates page.
The file is only replaced when it parses and passes basic sanity checks; the app
also validates every download before using it.

Usage: python3 sync.py
"""
import json
import pathlib
import sys
import urllib.request

SOURCE = "https://raw.githubusercontent.com/danpune/greencard-checklist/main/officials.json"
TARGET = pathlib.Path(__file__).resolve().parent / "officials.json"
FIFTY = 50


def main() -> int:
    with urllib.request.urlopen(SOURCE, timeout=30) as response:
        data = json.load(response)

    parts = data["parts"]
    problems = []
    for qid in ("30", "38", "39", "57"):
        if not parts["federal"].get(qid):
            problems.append(f"missing federal answer {qid}")
    states = [s for s in parts["senators"] if s not in ("DC",)]
    if len(states) < FIFTY:
        problems.append(f"only {len(states)} states have senators")
    seats = sum(len(v) for k, v in parts["reps"].items() if k in parts["senators"])
    if not 425 <= seats <= 435:
        problems.append(f"implausible House seat count {seats}")
    if problems:
        print("Rejected upstream data:", "; ".join(problems), file=sys.stderr)
        return 1

    current = json.loads(TARGET.read_text(encoding="utf-8"))
    if data.get("changed", "") < current.get("changed", ""):
        print("Upstream is older than the bundled copy; keeping ours.")
        return 0
    TARGET.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"officials.json: {current.get('changed')} -> {data.get('changed')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
