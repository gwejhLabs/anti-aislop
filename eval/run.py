#!/usr/bin/env python3
"""Measure the checker: the slop corpus must be flagged, the clean corpus silent.

Both corpus texts are Indonesian examples (test data for the Indonesian
phrase lists), kept in Indonesian on purpose.
"""
import subprocess
import sys
from pathlib import Path

here = Path(__file__).parent
check = here.parent / "tools" / "check.py"


def run(name):
    out = subprocess.run([sys.executable, str(check), str(here / name)],
                         capture_output=True, text=True)
    return out.returncode, out.stdout.strip().splitlines()[-1]


code_slop, line_slop = run("slop.md")
code_clean, line_clean = run("clean.md")
print("slop :", line_slop)
print("clean:", line_clean)
ok = code_slop == 1 and code_clean == 0
print("pass" if ok else "FAIL")
raise SystemExit(0 if ok else 1)
