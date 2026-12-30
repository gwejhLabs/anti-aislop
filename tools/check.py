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
    "masa depan", "perjalanan anda", "delve", "tapestry", "meticulous",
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
# Rangka kontras panggung: "bukan cuma X, tapi Y" / "not just X, it's Y".
CONTRAST = [
    re.compile(r"\bbukan\s+(cuma|hanya|sekadar)\b[^.!?]{0,80}\b(tapi|melainkan)\b", re.I),
    re.compile(r"\bnot\s+(just|only|merely)\b[^.!?]{0,80}\b(but|it'?s)\b", re.I),
    re.compile(r"\bit'?s not\b[^.!?]{0,60},\s*it'?s\b", re.I),
]
# Bobot skor slop 0-100: tiap poin tertelusur ke satu aturan.
WEIGHTS = {"frasa-generik": 8, "klaim-tanpa-angka": 10,
           "kontras-panggung": 12, "ragu-berlapis": 6,
           "kata-lemah-berlebih": 4, "tanda-pisah-berlebih": 4,
           "baris-panjang": 3}
# Kata pembatas dan kewajiban yang tidak boleh hilang saat mengedit.
QUALIFIERS = ["hingga", "minimal", "maksimal", "sekitar", "hanya",
              "rata-rata", "paling", "wajib", "harus", "disarankan",
              "mungkin", "up to", "at least", "at most", "around",
              "only", "average", "must", "should", "may", "might"]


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
        for pattern in CONTRAST:
            if pattern.search(line):
                findings.append((number, "kontras-panggung",
                                 pattern.pattern[:40], line.strip()[:100]))
                break
        if len(line) > 240:
            findings.append((number, "baris-panjang", str(len(line)), line.strip()[:100]))
    return findings


def score(findings):
    """Skor slop 0-100 dari bobot aturan; 0 bersih, 100 penuh pola."""
    return min(100, sum(WEIGHTS.get(kind, 5) for _, kind, _, _ in findings))


def facts(text):
    """Fakta yang dijaga: angka, tanggal, kutipan, tautan, pembatas."""
    found = {}
    found["angka"] = re.findall(r"\d[\d.,:%/-]*\d|\d", text)
    found["kutipan"] = re.findall(r'"([^"\n]{3,})"', text)
    found["tautan"] = re.findall(r"https?://\S+", text)
    low = text.lower()
    found["pembatas"] = [q for q in QUALIFIERS
                         if re.search(r"\b" + re.escape(q) + r"\b", low)]
    return found


def compare(before_path, after_path):
    """Laporkan fakta yang hilang/bertambah; hilang berarti gerbang gagal."""
    before = facts(Path(before_path).read_text(encoding="utf-8",
                                               errors="replace"))
    after = facts(Path(after_path).read_text(encoding="utf-8",
                                             errors="replace"))
    lost, added = [], []
    for kind in before:
        for item in before[kind]:
            if item not in after[kind]:
                lost.append((kind, item))
        for item in after[kind]:
            if item not in before[kind]:
                added.append((kind, item))
    return lost, added


def main(argv):
    as_json = "--json" in argv
    want_score = "--score" in argv
    if "--compare" in argv:
        pair = [a for a in argv if not a.startswith("--")]
        if len(pair) != 2:
            print("pakai: check.py --compare ASLI HASIL", file=sys.stderr)
            return 2
        lost, added = compare(pair[0], pair[1])
        for kind, item in lost:
            print(f"hilang {kind}: {item}")
        for kind, item in added:
            print(f"bertambah {kind}: {item}")
        print(f"{len(lost)} fakta hilang, {len(added)} bertambah")
        return 3 if lost else 0
    paths = [a for a in argv if not a.startswith("--")]
    if not paths:
        print("pakai: check.py BERKAS... [--json] [--score]", file=sys.stderr)
        print("       check.py --compare ASLI HASIL", file=sys.stderr)
        return 2
    files = []
    for item in paths:
        p = Path(item)
        files.extend(sorted(p.rglob("*.md")) if p.is_dir() else [p])
    report = []
    per_file = {}
    for f in files:
        found = check(f)
        per_file[str(f)] = score(found)
        for number, kind, detail, excerpt in found:
            report.append({"file": str(f), "line": number, "kind": kind,
                           "detail": detail, "excerpt": excerpt})
    if as_json:
        print(json.dumps({"score": per_file, "findings": report},
                         ensure_ascii=False, indent=2))
    else:
        for r in report:
            points = WEIGHTS.get(r["kind"], 5)
            print(f"{r['file']}:{r['line']} {r['kind']} (+{points}) "
                  f"({r['detail']}) {r['excerpt']}")
        print(f"{len(report)} temuan di {len(files)} berkas")
        if want_score:
            for name, value in per_file.items():
                print(f"skor slop {value}/100 {name}")
    return 1 if report else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
