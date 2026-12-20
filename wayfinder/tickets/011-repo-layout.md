---
id: "011"
title: How is the course laid out in the repo?
type: grilling
status: closed
assignee: RPadial
blocked_by: []
---

## Question

Fix the folder structure and file naming for the course: levels, modules and lessons (including reading, review and self-check lessons); a course entry page / table of contents; and where these live:
- the sound key
- the Anki setup guide, the generated `anki/m<n>.csv` files and their generator script
- the source list
- the per-module review sheets
- the wayfinder/research material

Also decide how lessons link to each other (previous/next, back to the module page).

## Resolution

Decided with the learner (grilling, 2026-12-20).

1. **Folder structure**:

```
README.md                         course home: how to use it, weekly rhythm, full table of contents
course/
  start/
    sound-key.md
    anki-setup.md
  a1/
    m00-arrival-kit/
      README.md                   module page: goal, lesson list, dialect-check status
      l01-<slug>.md …
      l<nn>-reading-<slug>.md
      l<nn>-review.md
      review-sheet.md             dialect list for the native reviewer
    m01-shopping/ … m05-…/
    self-check-a1.md
  a2/
    m06-…/ … m12-…/
    self-check-a2.md
anki/m00.csv … m12.csv            generated, never edited by hand
tools/                            Anki generator (later: link checker)
reference/sources.md              the source list
wayfinder/                        planning map and decisions
GLOSSARY.md                       stays at the top level
```

2. **Zero-padded numbers everywhere**: `m00`–`m12` and `l01`–`l10` in folder and file names, in Anki IDs (`m01-l03-04`) and in tags (`zh::A1::m01::l03`). This amends [What format do vocabulary tables and the Anki CSV use?](007-anki-export.md) and [How will dialect content be checked for accuracy?](009-dialect-accuracy-check.md).
3. **File names**:
   - normal lessons: `l<nn>-<english-slug>.md`
   - reading lessons: `l<nn>-reading-<slug>.md`
   - review lessons: `l<nn>-review.md`
   - self-checks: `self-check-<level>.md`
4. **Navigation**:
   - every lesson ends with a footer: `← previous lesson · ↑ module · next lesson →`
   - a module's last lesson links to the next module's first lesson
   - each module's README lists its lessons with their type and dialect-check status
   - the top-level README links every module
5. **Throwaway branches** (`research/*`, `prototype/lesson-template`) are never merged and never linked from `course/`. Only files under `wayfinder/` point to them.
