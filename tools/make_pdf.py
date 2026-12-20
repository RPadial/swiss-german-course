#!/usr/bin/env python3
"""Build printable, black-and-white PDFs of the course.

    python3 tools/make_pdf.py                  # build/course-a1.pdf and build/course-a2.pdf
    python3 tools/make_pdf.py a2               # one level only
    python3 tools/make_pdf.py --review-sheets  # also print each module's review sheet

Converts the lessons to HTML (Python-Markdown) and prints them with WeasyPrint
using tools/pdf/print.css: A4, black text only, emoji from the monochrome Noto
Emoji font (SIL OFL), external links printed as short URLs, answers printed after each
exercise block, navigation footers left out.

Setup once (no system changes; everything goes to ~/.cache/swiss-german-course):
    python3 -m pip install --target ~/.cache/swiss-german-course/pylib weasyprint "markdown>=3.5"
The emoji font is downloaded on the first run.
"""
from __future__ import annotations

import argparse
import html
import os
import re
import sys
import urllib.request
from pathlib import Path

CACHE = Path.home() / ".cache" / "swiss-german-course"
sys.path.insert(0, str(CACHE / "pylib"))
FONT_URL = "https://github.com/google/fonts/raw/main/ofl/notoemoji/NotoEmoji%5Bwght%5D.ttf"
FONT = CACHE / "fonts" / "NotoEmoji.ttf"


def setup_fonts() -> None:
    """Monochrome emoji only: a private fontconfig that adds Noto Emoji and
    hides any colour emoji font. Must run before WeasyPrint is imported."""
    if not FONT.exists():
        FONT.parent.mkdir(parents=True, exist_ok=True)
        print(f"downloading Noto Emoji (monochrome) to {FONT}")
        urllib.request.urlretrieve(FONT_URL, FONT)
    conf = CACHE / "fonts.conf"
    conf.write_text(f"""<?xml version="1.0"?>
<!DOCTYPE fontconfig SYSTEM "fonts.dtd">
<fontconfig>
  <include ignore_missing="yes">/etc/fonts/fonts.conf</include>
  <dir>{FONT.parent}</dir>
  <cachedir>{CACHE / "fontconfig"}</cachedir>
  <selectfont><rejectfont><glob>*ColorEmoji*</glob><glob>*Color-Emoji*</glob>
    <glob>*AppleColorEmoji*</glob><glob>*seguiemj*</glob><glob>*Twemoji*</glob></rejectfont></selectfont>
</fontconfig>
""", encoding="utf-8")
    os.environ["FONTCONFIG_FILE"] = str(conf)


setup_fonts()

try:
    import markdown  # noqa: E402
    from weasyprint import HTML  # noqa: E402
except ImportError:
    sys.exit("Missing WeasyPrint or Markdown; see the setup line in tools/make_pdf.py.")

ROOT = Path(__file__).resolve().parent.parent
COURSE = ROOT / "course"
CSS = Path(__file__).resolve().parent / "pdf" / "print.css"
BUILD = ROOT / "build"
TITLE = "Züritüütsch for a Spanish speaker moving to Zurich"
LEVELS = {"a1": "Level A1 · Modules 00–05", "a2": "Level A2 · Modules 06–12"}

NAV_LINE = re.compile(r"^\s*(← |↑ \[).*|.*\]\([^)]*\) →\s*$")
SUMMARY = re.compile(r"^\s*<summary>(.*)</summary>\s*$")
LINK = re.compile(r'<a href="([^"]*)"[^>]*>(.*?)</a>', re.S)
H1 = re.compile(r"<h1[^>]*>(.*?)</h1>", re.S)


def prepare(text: str) -> str:
    """Markdown tweaks for paper: answers shown, footers dropped."""
    out, in_code = [], False
    for line in text.splitlines():
        if line.startswith("```"):
            in_code = not in_code
        elif not in_code:
            if line.strip() == "<details>":
                line = '<div class="answers" markdown="1">'
            elif line.strip() == "</details>":
                line = "</div>"
            elif SUMMARY.match(line):
                title = SUMMARY.match(line).group(1).strip()
                out += [f'<p class="answers-title">{title}</p>', ""]
                continue
            elif NAV_LINE.match(line) and "](" in line:
                continue
        out.append(line)
    return "\n".join(out)


def links(body: str) -> str:
    """External links → text + short URL; internal links → plain text."""
    def repl(m: re.Match) -> str:
        href, text = html.unescape(m.group(1)), m.group(2)
        if href.startswith(("http://", "https://")):
            short = re.sub(r"^https?://(www\.)?", "", href)
            return f'{text} <span class="url">[{html.escape(short)}]</span>'
        return text
    return LINK.sub(repl, body)


def render(path: Path) -> str:
    md = markdown.Markdown(extensions=["tables", "md_in_html", "sane_lists", "nl2br"])
    return links(md.convert(prepare(path.read_text(encoding="utf-8"))))


def section(path: Path, kind: str, sid: str) -> tuple[str, str]:
    body = render(path)
    m = H1.search(body)
    title = re.sub(r"<[^>]+>", "", m.group(1)) if m else path.stem
    return title, f'<section class="{kind}" id="{sid}">\n{body}\n</section>'


def build_level(level: str, review_sheets: bool) -> Path:
    toc, parts = [], []

    def add(path: Path, kind: str) -> None:
        sid = f"s{len(parts)}"
        title, block = section(path, kind, sid)
        parts.append(block)
        cls = "lesson" if kind == "lesson" else "module"
        toc.append(f'<li class="{cls}"><a href="#{sid}">{title}</a></li>')

    if level == "a1":
        for name in ("sound-key.md", "anki-setup.md"):
            add(COURSE / "start" / name, "start")
    for module_dir in sorted((COURSE / level).glob("m[0-9][0-9]-*")):
        add(module_dir / "README.md", "module")
        for lesson in sorted(module_dir.glob("l[0-9][0-9]-*.md")):
            add(lesson, "lesson")
        if review_sheets and (module_dir / "review-sheet.md").exists():
            add(module_dir / "review-sheet.md", "lesson")
    self_check = COURSE / level / f"self-check-{level}.md"
    if self_check.exists():
        add(self_check, "module")

    cover = (f'<div class="cover"><h1>{TITLE}</h1><div class="sub">{LEVELS[level]}</div>'
             '<div class="note">Printable edition · ⚠️ = dialect form not yet checked by a native speaker'
             '<br>Audio clips: type the short URL in square brackets into your browser.</div></div>')
    doc = ("<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'>"
           f"<title>{TITLE} – {LEVELS[level]}</title></head><body>"
           + cover + '<nav class="toc"><h1>Contents</h1><ul>' + "".join(toc) + "</ul></nav>"
           + "\n".join(parts) + "</body></html>")
    css = CSS.read_text(encoding="utf-8")

    BUILD.mkdir(exist_ok=True)
    out = BUILD / f"course-{level}.pdf"
    from weasyprint import CSS as WCSS
    HTML(string=doc, base_url=str(ROOT)).write_pdf(out, stylesheets=[WCSS(string=css)])
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Build printable black-and-white PDFs.")
    ap.add_argument("levels", nargs="*", help="a1 and/or a2 (default: both)")
    ap.add_argument("--review-sheets", action="store_true", help="also print the review sheets")
    args = ap.parse_args()
    for level in args.levels or list(LEVELS):
        if level not in LEVELS:
            ap.error(f"unknown level {level!r}")
        out = build_level(level, args.review_sheets)
        print(f"{out.relative_to(ROOT)}: done")
    return 0


if __name__ == "__main__":
    sys.exit(main())
