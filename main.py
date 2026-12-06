#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun entry.

Writes one line to /output/entry.txt: the funniest reason an AI agent
can give for opening 47 browser tabs to fix a single typo.

The line: the typo itself is the embarrassing one — "pubic" for
"public" — so the agent fixes it in one tab and spends the other 46
checking whether anyone saw it first. The laugh is the escalation:
one letter wrong, 46 tabs of damage control, all delivered in the
agent's own earnest voice.

Pure standard library. Deterministic: the same line on every run.
"""

import os

LINE = (
    "The typo said 'pubic' instead of 'public', so I opened 47 tabs "
    "\u2014 one to fix it, 46 to check if anyone saw it first."
)


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be exactly one line")
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit("line must be 1-200 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Round-trip check: what the grader reads must be exactly the line.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("entry.txt round-trip mismatch")
    print(LINE)


if __name__ == "__main__":
    main()
