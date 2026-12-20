---
id: "012"
title: When is a lesson or module "done"?
type: grilling
status: closed
assignee: RPadial
blocked_by: []
---

## Question

Turn the decisions on this map into a checklist that the lesson-writing work will use: what must be true for a **lesson** to count as written (template sections, ⏱️ budgets, house spelling, 🗣️/📝 labels, at least one 🎧 clip from the source list, vocabulary `#` IDs, dialect-check status line…), and what must be true for a **module** to count as finished (review sheet produced, links checked, CSV generated, native check status). Also decide whether this checklist is checked by hand or partly by a script.

## Resolution

Decided with the learner (grilling, 2026-12-20). The checklists are recorded verbatim in [BLUEPRINT.md](../../BLUEPRINT.md) § Definition of done. Summary:

1. **Lesson "written"**:
   - placement, naming and header (goal, ⏱️, level, dialect-check line)
   - every template section for its type, in order, with ⏱️ on each `##` and the totals matching (25 min; 45 min for a self-check)
   - house spelling for ZH, Swiss spelling for DE (no ß), every form labelled 🗣️/📝
   - at least one 🎧 ZH clip in the agreed format from the source list, with key phrases checked against it
   - the vocabulary table with its `#` column (none in review lessons)
   - at least one DE reading item, plus Spanish tips where useful
   - answers in a single `<details>`, plus the self-check items, real-life mission and footer navigation
2. **Module "finished"**:
   - all lessons written, including exactly one reading lesson and one closing review lesson
   - the module README with each lesson's type and status
   - a complete review sheet
   - the CSV generated and test-imported
   - links checked and dates updated in `reference/sources.md`
   - the native check is not required (it is tracked by ⚠️/✅)
3. **Level "finished"**: all modules finished, the self-check lesson written, and all links in the level re-checked.
4. **Checking**: a script in `tools/` covers the mechanical items (naming and paths, section order, ⏱️ and totals, unique `#`, 🎧 domains on the source list, dialect-check line, footer targets exist, no ß). Spelling quality, content accuracy and Spanish tips are reviewed by hand against the checklist.
5. **Writer's guide**: the whole blueprint is consolidated in a single `BLUEPRINT.md` at the repo root, which links back to each decision. It is the destination of this map.
