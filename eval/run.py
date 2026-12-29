#!/usr/bin/env python3
"""Ukur pemeriksa: korpus slop harus tertandai, korpus bersih harus diam."""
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
code_clean, line_clean = run("bersih.md")
print("slop  :", line_slop)
print("bersih:", line_clean)
ok = code_slop == 1 and code_clean == 0
print("lulus" if ok else "GAGAL")
raise SystemExit(0 if ok else 1)
