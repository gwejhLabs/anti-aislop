#!/usr/bin/env python3
"""Tandai frasa generik dan klaim tanpa bukti di draf Markdown/teks.

Hanya menandai, tidak menulis ulang. Kode, URL, dan kutipan dilewati.
"""
import json
import re
import sys
from pathlib import Path

STOCK = [
    "inovatif", "mutakhir", "revolusioner", "terdepan", "solusi terbaik",
    "pengalaman yang mulus", "tanpa hambatan", "di era digital",
    "masa depan", "perjalanan Anda", "delve", "tapestry", "meticulous",
    "cutting-edge", "game-changer", "seamless", "leverage", "utilize",
    "in today's fast-paced world", "unlock the power", "elevate your",
    "penting untuk dicatat", "perlu diingat bahwa", "pada dasarnya",
    "dalam dunia yang", "solusi lengkap", "satu atap", "berbagai perbaikan",
    "peningkatan kinerja", "pengalaman pengguna yang", "it is important to note",
    "in conclusion", "furthermore", "moreover", "additionally",
]
CLAIMS = [
    "signifikan", "sangat cepat", "terbaik", "tercepat", "paling",
    "significantly", "blazing fast", "best-in-class", "world-class",
]
HEDGES = ["mungkin", "barangkali", "sepertinya", "perhaps", "arguably"]
WEAK = ["sangat", "amat", "begitu", "really", "very", "just", "actually"]


def prose_lines(text):
    in_fence = False
    for number, line in enumerate(text.splitlines(), 1):
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or line.strip().startswith(">"):
            continue
        line = re.sub(r"`[^`]*`", "", line)
        line = re.sub(r"https?://\S+", "", line)
        yield number, line


def check(path):
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    findings = []
    for number, line in prose_lines(text):
        low = line.lower()
        for phrase in STOCK:
            if phrase in low:
                findings.append((number, "frasa-generik", phrase, line.strip()[:100]))
        for phrase in CLAIMS:
            if phrase in low and not re.search(r"\d", line):
                findings.append((number, "klaim-tanpa-angka", phrase, line.strip()[:100]))
        hedges = sum(low.count(h) for h in HEDGES)
        if hedges >= 2:
            findings.append((number, "ragu-berlapis", str(hedges), line.strip()[:100]))
        weak = sum(len(re.findall(r"\b"+w+r"\b", low)) for w in WEAK)
        if weak >= 3:
            findings.append((number, "kata-lemah-berlebih", str(weak), line.strip()[:100]))
        if low.count("—") >= 3:
            findings.append((number, "tanda-pisah-berlebih", str(low.count("—")), line.strip()[:100]))
        if len(line) > 240:
            findings.append((number, "baris-panjang", str(len(line)), line.strip()[:100]))
    return findings


def main(argv):
    as_json = "--json" in argv
    paths = [a for a in argv if a != "--json"]
    if not paths:
        print("pakai: check.py BERKAS... [--json]", file=sys.stderr)
        return 2
    files = []
    for item in paths:
        p = Path(item)
        files.extend(sorted(p.rglob("*.md")) if p.is_dir() else [p])
    report = []
    for f in files:
        for number, kind, detail, excerpt in check(f):
            report.append({"file": str(f), "line": number, "kind": kind,
                           "detail": detail, "excerpt": excerpt})
    if as_json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        for r in report:
            print(f"{r['file']}:{r['line']} {r['kind']} ({r['detail']}) {r['excerpt']}")
        print(f"{len(report)} temuan di {len(files)} berkas")
    return 1 if report else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
