#!/usr/bin/env python3
"""Check the mechanical (🤖) items of the definition of done (BLUEPRINT.md §10).

Usage:
    python3 tools/check_lessons.py              # every lesson and module
    python3 tools/check_lessons.py m00          # one module
    python3 tools/check_lessons.py a1           # a level's self-check lesson

Exit code 0 when everything passes, 1 otherwise. Spelling quality, content accuracy,
Spanish tips and the single <details> block are checked by hand.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import urlparse

from lessons import (COURSE, LESSON_FILE_RE, MODULE_DIR_RE, ROOT, SELF_CHECK_RE, VOCAB_HEADER,
                     header_value, lesson_files, load_lesson, self_check_files, vocab_table)

SECTIONS = {
    "standard": ["Dialogue", "Vocabulary", "How it works", "Practice", "Self-check"],
    "reading": ["The text", "Vocabulary", "How it works", "Practice", "Self-check"],
    "review": ["Recall", "Listen again", "Mixed role-play", "Module goal check", "Real-life mission"],
    "self-check": ["Part A", "Part B1", "Part B2", "Part B3", "What next"],
}
TOTALS = {"self-check": 45}  # every other kind: 25
CLIP_RE = re.compile(r"🎧 \[(?P<source>[^\]]+?) – \"(?P<title>[^\"]+)\" @ (?P<ts>\d+:\d{2})\]\((?P<url>[^)]+)\)")
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")


def allowed_domains() -> set[str]:
    text = (ROOT / "reference" / "sources.md").read_text(encoding="utf-8")
    allowed = text.split("## Allowed", 1)[1].split("\n## ", 1)[0]
    domains: set[str] = set()
    for line in allowed.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 4 and "." in cells[3] and not set(cells[3]) <= set("-: "):
            domains |= {d.strip() for d in cells[3].split(",") if d.strip()}
    return domains


def domain_ok(url: str, domains: set[str]) -> bool:
    host = (urlparse(url).hostname or "").lower()
    return any(host == d or host.endswith("." + d) for d in domains)


def check_lesson(path: Path, domains: set[str]) -> list[str]:
    errs: list[str] = []
    rel = path.relative_to(ROOT)
    level_dir, module_dir = path.parent.parent.name, path.parent.name

    # 1. name, place, header
    sc = SELF_CHECK_RE.match(path.name)
    if sc:
        if sc.group(1) != module_dir or module_dir not in ("a1", "a2"):
            return [f"{rel}: name or place does not follow BLUEPRINT §9"]
    elif level_dir not in ("a1", "a2") or not MODULE_DIR_RE.match(module_dir) or not LESSON_FILE_RE.match(path.name):
        return [f"{rel}: name or place does not follow BLUEPRINT §9"]
    lesson = load_lesson(path)
    first = lesson.lines[0] if lesson.lines else ""
    title = f"# {lesson.level} · Self-check · " if sc else f"# M{lesson.module} · L{lesson.lesson} · "
    if not first.startswith(title):
        errs.append(f"{rel}:1: title must start with '{title}'")
    quote = "\n".join(l for l in lesson.lines[:8] if l.startswith(">"))
    if "⏱️" not in quote:
        errs.append(f"{rel}: header has no ⏱️ time")
    if f"Level {lesson.level}" not in quote:
        errs.append(f"{rel}: header must say 'Level {lesson.level}'")
    if not header_value(lesson.text, "Goal"):
        errs.append(f"{rel}: header has no **Goal**")
    dc = header_value(lesson.text, "Dialect check")
    if not dc or not (dc.startswith("⚠️ not yet checked") or re.match(r"✅ checked by a native speaker, \d{4}-\d{2}-\d{2}", dc)):
        errs.append(f"{rel}: header needs '**Dialect check**: ⚠️ not yet checked' or '✅ checked by a native speaker, YYYY-MM-DD'")

    # 2. sections in order, ⏱️ on each, total 25 (45 for a self-check)
    heads = [(i, l) for i, l in enumerate(lesson.lines) if l.startswith("## ")]
    expected = SECTIONS[lesson.kind]
    names = [l for _, l in heads]
    if len(names) != len(expected) or any(e not in n for e, n in zip(expected, names)):
        errs.append(f"{rel}: sections must be, in order: {', '.join(expected)} (found: {[n[3:] for n in names]})")
    total = 0
    for i, h in heads:
        m = re.search(r"\(⏱️ (\d+) min\)", h)
        if not m:
            errs.append(f"{rel}:{i + 1}: section heading has no '(⏱️ N min)'")
        else:
            total += int(m.group(1))
    want = TOTALS.get(lesson.kind, 25)
    if total != want:
        errs.append(f"{rel}: section times add up to {total} min, not {want}")

    # 3. no sharp s
    for i, l in enumerate(lesson.lines):
        if "ß" in l:
            errs.append(f"{rel}:{i + 1}: contains ß (Swiss spelling uses ss)")

    # 4. clips
    clips = [(i, l) for i, l in enumerate(lesson.lines) if l.startswith("🎧")]
    if not clips:
        errs.append(f"{rel}: no 🎧 ZH clip")
    for i, l in clips:
        m = CLIP_RE.match(l)
        if not m:
            errs.append(f"{rel}:{i + 1}: 🎧 line does not follow '🎧 [<source> – \"<title>\" @ m:ss](<url>): listen for …'")
            continue
        if not domain_ok(m.group("url"), domains):
            errs.append(f"{rel}:{i + 1}: {urlparse(m.group('url')).hostname} is not on reference/sources.md")
        if not l[m.end():].startswith(": listen for "):
            errs.append(f"{rel}:{i + 1}: 🎧 link must be followed by ': listen for <target>'")
    for i, l in enumerate(lesson.lines):
        for url in LINK_RE.findall(l):
            if url.startswith("http") and not domain_ok(url, domains):
                errs.append(f"{rel}:{i + 1}: link to {urlparse(url).hostname}, which is not on reference/sources.md")

    # 5. vocabulary table
    header, rows = vocab_table(lesson)
    if lesson.kind in ("review", "self-check"):
        if header is not None:
            errs.append(f"{rel}: {lesson.kind} lessons have no vocabulary table")
    else:
        if header != VOCAB_HEADER:
            errs.append(f"{rel}: vocabulary header must be {' | '.join(VOCAB_HEADER)} (found {header})")
        nums = [r.num for r in rows]
        for r in rows:
            if not re.fullmatch(r"\d{2,}", r.num):
                errs.append(f"{rel}:{r.line}: '#' must be a zero-padded number, got '{r.num}'")
        dups = {n for n in nums if nums.count(n) > 1}
        if dups:
            errs.append(f"{rel}: duplicate '#' values {sorted(dups)}")
        if not rows:
            errs.append(f"{rel}: vocabulary table is empty")

    # 6. footer and relative links
    tail = [l for l in lesson.lines if l.strip()][-1]
    up = "↑ [course home](../../README.md)" if sc else "↑ [module](README.md)"
    if not (tail.startswith("← ") and up in tail and tail.endswith("→")):
        errs.append(f"{rel}: last line must be the footer '← … · {up} · … →'")
    for i, l in enumerate(lesson.lines):
        for url in LINK_RE.findall(l):
            if url.startswith(("http", "mailto:", "#")):
                continue
            target = (path.parent / url.split("#", 1)[0]).resolve()
            if not target.exists():
                errs.append(f"{rel}:{i + 1}: link target {url} does not exist")
    return errs


def check_module(module_dir: Path) -> list[str]:
    errs: list[str] = []
    rel = module_dir.relative_to(ROOT)
    files = lesson_files(module_dir)
    reading = [f for f in files if "-reading-" in f.name]
    review = [f for f in files if f.name.endswith("-review.md")]
    if len(reading) != 1:
        errs.append(f"{rel}: needs exactly one reading lesson (found {len(reading)})")
    if len(review) != 1 or (files and files[-1] not in review):
        errs.append(f"{rel}: needs exactly one review lesson, and it must be the last")
    nums = [int(f.name[1:3]) for f in files]
    if nums != list(range(1, len(files) + 1)):
        errs.append(f"{rel}: lesson numbers are not 01…{len(files):02d} without gaps: {nums}")
    readme = module_dir / "README.md"
    if not readme.exists():
        errs.append(f"{rel}: README.md missing")
    else:
        text = readme.read_text(encoding="utf-8")
        for f in files:
            if f"]({f.name})" not in text:
                errs.append(f"{rel}/README.md: does not list {f.name}")
    if not (module_dir / "review-sheet.md").exists():
        errs.append(f"{rel}: review-sheet.md missing (run tools/make_review_sheet.py)")
    csv = ROOT / "anki" / f"{module_dir.name[:3]}.csv"
    if not csv.exists():
        errs.append(f"{rel}: {csv.relative_to(ROOT)} missing (run tools/make_anki.py)")
    return errs


def main() -> int:
    domains = allowed_domains()
    modules = sorted(p for p in COURSE.glob("a*/m*") if p.is_dir())
    checks = self_check_files()
    if len(sys.argv) > 1:
        modules = [m for m in modules if m.name[:3] in sys.argv[1:]]
        checks = [c for c in checks if c.parent.name in sys.argv[1:]]
    errs: list[str] = []
    count = 0
    for m in modules:
        for f in lesson_files(m):
            errs += check_lesson(f, domains)
            count += 1
        errs += check_module(m)
    for c in checks:
        errs += check_lesson(c, domains)
        count += 1
    for e in errs:
        print(e)
    print(f"\n{count} lessons in {len(modules)} module(s) checked: {'OK' if not errs else f'{len(errs)} problem(s)'}")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
