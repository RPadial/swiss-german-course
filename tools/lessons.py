"""Shared parsing for course lessons (see BLUEPRINT.md §5, §7, §9).

Used by check_lessons.py, make_anki.py and make_review_sheet.py.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COURSE = ROOT / "course"

VOCAB_HEADER = ["#", "🗣️ ZH", "📝 DE", "English", "Español", "Notes"]
DOUBT = "⚠️"
NO_ZH = {"–", "-", "—", ""}

MODULE_DIR_RE = re.compile(r"^m(\d{2})-[a-z0-9-]+$")
LESSON_FILE_RE = re.compile(r"^l(\d{2})-(reading-)?[a-z0-9-]+\.md$")
SELF_CHECK_RE = re.compile(r"^self-check-(a\d)\.md$")


@dataclass
class VocabRow:
    num: str
    zh: str
    de: str
    en: str
    es: str
    notes: str
    line: int


@dataclass
class Lesson:
    path: Path
    level: str  # "A1" / "A2"
    module: str  # "00"
    lesson: str  # "01"
    kind: str  # standard | reading | review | self-check
    text: str
    lines: list[str] = field(default_factory=list)

    @property
    def tag(self) -> str:
        return f"zh::{self.level}::m{self.module}::l{self.lesson}"

    @property
    def unchecked(self) -> bool:
        line = header_value(self.text, "Dialect check") or ""
        return "✅" not in line


def lesson_kind(path: Path) -> str:
    name = path.name
    if SELF_CHECK_RE.match(name):
        return "self-check"
    if re.match(r"^l\d{2}-review\.md$", name):
        return "review"
    if re.match(r"^l\d{2}-reading-", name):
        return "reading"
    return "standard"


def load_lesson(path: Path) -> Lesson:
    text = path.read_text(encoding="utf-8")
    if SELF_CHECK_RE.match(path.name):  # level-end lesson: course/a1/self-check-a1.md
        return Lesson(path, path.parent.name.upper(), "", "", "self-check", text, text.splitlines())
    level = path.parent.parent.name.upper()
    module = MODULE_DIR_RE.match(path.parent.name).group(1)
    lesson = path.name[1:3]
    return Lesson(path, level, module, lesson, lesson_kind(path), text, text.splitlines())


def lesson_files(module_dir: Path | None = None) -> list[Path]:
    dirs = [module_dir] if module_dir else sorted(p for p in COURSE.glob("a*/m*") if p.is_dir())
    out: list[Path] = []
    for d in dirs:
        out += sorted(p for p in d.glob("l*.md"))
    return out


def self_check_files() -> list[Path]:
    return sorted(p for p in COURSE.glob("a*/self-check-*.md"))


def header_value(text: str, key: str) -> str | None:
    m = re.search(rf"^> .*\*\*{re.escape(key)}\*\*:\s*(.+)$", text, re.M)
    return m.group(1).strip() if m else None


def split_row(line: str) -> list[str]:
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in line.split("|")]


def section_text(lesson: Lesson, heading_word: str) -> tuple[int, list[str]]:
    """Return (start line index, lines) of the first `## n. <heading_word>` section."""
    start = None
    for i, line in enumerate(lesson.lines):
        if line.startswith("## ") and heading_word in line:
            start = i
            continue
        if start is not None and line.startswith("## "):
            return start, lesson.lines[start:i]
    if start is None:
        return -1, []
    return start, lesson.lines[start:]


def vocab_table(lesson: Lesson) -> tuple[list[str] | None, list[VocabRow]]:
    start, lines = section_text(lesson, "Vocabulary")
    header = None
    rows: list[VocabRow] = []
    for offset, line in enumerate(lines):
        if not line.startswith("|"):
            if header is not None:
                break
            continue
        cells = split_row(line)
        if header is None:
            header = cells
            continue
        if set("".join(cells)) <= set("-: "):
            continue  # separator row
        cells += [""] * (6 - len(cells))
        rows.append(VocabRow(*cells[:6], line=start + offset + 1))
    return header, rows


def clean(cell: str) -> str:
    """Strip Markdown emphasis and the doubt marker for export."""
    cell = cell.replace(DOUBT, "")
    cell = re.sub(r"\*\*(.+?)\*\*", r"\1", cell)
    cell = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"\1", cell)
    cell = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cell)
    return re.sub(r"\s+", " ", cell).strip()


def note_id(lesson: Lesson, row: VocabRow) -> str:
    return f"m{lesson.module}-l{lesson.lesson}-{row.num}"


ARTICLES = {"der", "die", "das", "den", "dem", "des", "ein", "eine", "einen", "einem", "einer"}


def dwds_link(de: str) -> str:
    words = [w for w in clean(de).split() if w.lower() not in ARTICLES]
    if len(words) != 1:
        return ""
    word = words[0].strip("!?.,()")
    if not re.fullmatch(r"[A-Za-zÄÖÜäöü-]+", word):
        return ""
    return f"https://www.dwds.de/wb/{word}"
