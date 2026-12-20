#!/usr/bin/env python3
"""Generate anki/m<nn>.csv from the lessons' vocabulary tables (BLUEPRINT.md §7).

Usage:
    python3 tools/make_anki.py            # every module
    python3 tools/make_anki.py m00 m01    # only these modules

Never edit the CSV files by hand: fix the lesson table and run this again.
"""
from __future__ import annotations

import sys
from pathlib import Path

from lessons import NO_ZH, ROOT, COURSE, clean, dwds_link, lesson_files, load_lesson, note_id, vocab_table

FIELDS = ["ID", "ZH", "DE", "EN", "ES", "Notes", "DWDS"]


def module_dirs(selected: list[str]) -> list[Path]:
    dirs = sorted(p for p in COURSE.glob("a*/m*") if p.is_dir())
    if selected:
        dirs = [d for d in dirs if d.name[:3] in selected]
    return dirs


def build(module_dir: Path) -> Path:
    module = module_dir.name[:3]
    rows_out: list[list[str]] = []
    for path in lesson_files(module_dir):
        lesson = load_lesson(path)
        if lesson.kind == "review":
            continue
        _, rows = vocab_table(lesson)
        for row in rows:
            zh = "" if clean(row.zh) in NO_ZH else clean(row.zh)
            notes = clean(row.notes)
            if "⚠️" in row.zh:
                notes = ("⚠️ doubtful form, to be checked. " + notes).strip()
            tags = [lesson.tag] + (["zh::unchecked"] if lesson.unchecked else [])
            rows_out.append([
                note_id(lesson, row), zh, clean(row.de), clean(row.en), clean(row.es),
                notes, dwds_link(row.de), " ".join(tags),
            ])
    out = ROOT / "anki" / f"{module}.csv"
    out.parent.mkdir(exist_ok=True)
    header = [
        "#separator:tab",
        "#notetype:Züritüütsch",
        "#deck:Züritüütsch",
        f"#tags column:{len(FIELDS) + 1}",
    ]
    body = ["\t".join(cell.replace("\t", " ") for cell in r) for r in rows_out]
    out.write_text("\n".join(header + body) + "\n", encoding="utf-8")
    print(f"{out.relative_to(ROOT)}: {len(rows_out)} notes")
    return out


def main() -> int:
    dirs = module_dirs(sys.argv[1:])
    if not dirs:
        print("no matching module folders", file=sys.stderr)
        return 1
    for d in dirs:
        build(d)
    return 0


if __name__ == "__main__":
    sys.exit(main())
