#!/usr/bin/env python3
"""Flag stock phrases and claims without evidence in Markdown/text drafts.

Flags only, never rewrites. Code, URLs, and quoted lines are skipped.
"""
import json
import re
import sys
from pathlib import Path

STOCK = [
    "innovative", "state-of-the-art", "revolutionary", "industry-leading",
    "ultimate solution", "frictionless experience", "without friction",
    "in the digital age", "future-proof", "embark on a journey",
    "delve", "tapestry", "meticulous", "cutting-edge", "game-changer",
    "seamless", "leverage", "utilize", "in today's fast-paced world",
    "unlock the power", "elevate your", "it's worth noting",
    "keep in mind that", "at the end of the day", "in a world where",
    "all-in-one", "under one roof", "various improvements",
    "enhanced performance", "exceptional user experience",
    "it is important to note", "in conclusion", "furthermore", "moreover",
    "additionally",
]
CLAIMS = [
    "dramatically", "lightning-fast", "unmatched", "the fastest",
    "second to none", "significantly", "blazing fast", "best-in-class",
    "world-class",
]
HEDGES = ["maybe", "possibly", "presumably", "perhaps", "arguably"]
WEAK = ["extremely", "incredibly", "truly", "really", "very", "just",
        "actually"]
# Staged-contrast frame: "not just X, it's Y" and its relatives.
CONTRAST = [
    re.compile(r"\bnot only\b[^.!?]{0,80}\bbut also\b", re.I),
    re.compile(r"\bnot\s+(just|only|merely)\b[^.!?]{0,80}\b(but|it'?s)\b", re.I),
    re.compile(r"\bit'?s not\b[^.!?]{0,60},\s*it'?s\b", re.I),
]
# Slop-score weights, 0-100: every point traces to one rule.
WEIGHTS = {"stock-phrase": 8, "claim-without-number": 10,
           "staged-contrast": 12, "stacked-hedges": 6,
           "excess-weak-words": 4, "excess-dashes": 4,
           "long-line": 3}
# Qualifiers and duties that must not vanish during an edit.
QUALIFIERS = ["up to", "at least", "at most", "around", "approximately",
              "roughly", "nearly", "only", "average", "on average",
              "no more than", "must", "should", "required", "recommended",
              "may", "might"]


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
                findings.append((number, "stock-phrase", phrase, line.strip()[:100]))
        for phrase in CLAIMS:
            if phrase in low and not re.search(r"\d", line):
                findings.append((number, "claim-without-number", phrase, line.strip()[:100]))
        hedges = sum(low.count(h) for h in HEDGES)
        if hedges >= 2:
            findings.append((number, "stacked-hedges", str(hedges), line.strip()[:100]))
        weak = sum(len(re.findall(r"\b"+w+r"\b", low)) for w in WEAK)
        if weak >= 3:
            findings.append((number, "excess-weak-words", str(weak), line.strip()[:100]))
        if low.count("—") >= 3:
            findings.append((number, "excess-dashes", str(low.count("—")), line.strip()[:100]))
        for pattern in CONTRAST:
            if pattern.search(line):
                findings.append((number, "staged-contrast",
                                 pattern.pattern[:40], line.strip()[:100]))
                break
        if len(line) > 240:
            findings.append((number, "long-line", str(len(line)), line.strip()[:100]))
    return findings


def score(findings):
    """Slop score 0-100 from rule weights; 0 clean, 100 full of patterns."""
    return min(100, sum(WEIGHTS.get(kind, 5) for _, kind, _, _ in findings))


def facts(text):
    """Guarded facts: numbers, quotations, links, qualifiers."""
    found = {}
    found["numbers"] = re.findall(r"\d[\d.,:%/-]*\d|\d", text)
    found["quotes"] = re.findall(r'"([^"\n]{3,})"', text)
    found["links"] = re.findall(r"https?://\S+", text)
    low = text.lower()
    found["qualifiers"] = [q for q in QUALIFIERS
                         if re.search(r"\b" + re.escape(q) + r"\b", low)]
    return found


def compare(before_path, after_path):
    """Report facts lost or added; a lost fact fails the gate."""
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
            print("usage: check.py --compare BEFORE AFTER", file=sys.stderr)
            return 2
        lost, added = compare(pair[0], pair[1])
        for kind, item in lost:
            print(f"lost {kind}: {item}")
        for kind, item in added:
            print(f"added {kind}: {item}")
        print(f"{len(lost)} facts lost, {len(added)} added")
        return 3 if lost else 0
    paths = [a for a in argv if not a.startswith("--")]
    if not paths:
        print("usage: check.py FILE... [--json] [--score]", file=sys.stderr)
        print("       check.py --compare BEFORE AFTER", file=sys.stderr)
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
        print(f"{len(report)} finding{'s' if len(report) != 1 else ''} "
              f"in {len(files)} file{'s' if len(files) != 1 else ''}")
        if want_score:
            for name, value in per_file.items():
                print(f"slop score {value}/100 {name}")
    return 1 if report else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
