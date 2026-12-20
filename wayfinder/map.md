---
label: wayfinder:map
title: Züritüütsch course for a Spanish speaker moving to Zurich
---

## Destination

> ✅ **Reached 2026-12-20**: the locked blueprint is [BLUEPRINT.md](../BLUEPRINT.md). No open tickets remain; lesson writing is the next effort.

A **locked course blueprint**: levels, a module list with a goal for each module, a fixed lesson template, spelling and pronunciation conventions, the flashcard format, and rules for using sources. Together these are enough to write every lesson as `.md` without deciding anything else. Writing the lessons happens after this map, not inside it.

## Notes

- **Learner**: native Spanish speaker, English C1, no German yet. Moving to Zurich.
- **Goal**: daily and social life. Within 9–12 months, about A2 in spoken and heard Züritüütsch, plus A2 reading of Standard German. Being useful for *fide* later is a bonus.
- **Time budget**: about 5 h/week, in lessons of 20–30 minutes.
- **Approach**: both tracks in parallel. Züritüütsch is for listening and speaking; Standard German (Hochdeutsch) is for reading and writing. Every lesson shows both forms side by side.
- **Dialect**: Zurich only. Other dialects appear only as "you may also hear…".
- **Course language**: English, with a "🇪🇸 Spanish tip" box wherever Spanish actually helps.
- **Role**: this is the main track. It points to outside audio, because markdown can't play sound.
- **Must include**: exercises with answer keys in `<details>`; a vocabulary table per lesson that exports to Anki (CSV); situation themes from real Zurich life (Kreisbüro, Migros/Coop, SBB/ZVV, doctor, landlord, recycling, Apéro); a review lesson every few lessons; "I can…" self-checks at the end of each level.
- **Skills**: grilling tickets call `grilling` + `domain-modeling`. Keep `GLOSSARY.md` up to date.
- **Tracker**: local markdown. See [README](README.md).

## Decisions so far

<!-- one line per closed ticket -->

- [How is Züritüütsch written?](tickets/001-zuritutsch-spelling.md): no official spelling; "practical Dieth" is the published learner and Zurich standard, chat spelling leans toward Standard German.
- [Which outside audio and learning resources exist for Züritüütsch and Standard German A1–A2?](tickets/002-audio-resources.md): no linkable per-word Zurich audio exists; candidate defaults are a Zurich YouTube channel and podcast, plus DW Nicos Weg and DWDS.
- [What must A1–A2 cover, and where do Züritüütsch and Standard German grammar diverge at that level?](tickets/003-cefr-and-grammar-differences.md): fide's 11 everyday areas work as module themes; the key grammar differences and a 12-step learning order are documented, but the CEFR wording is unverified.
- [Which spelling and pronunciation notation will the course use?](tickets/004-spelling-and-pronunciation-notation.md): practical Dieth with è and loanwords in source spelling, plus chat variants for recognition; one sound key with Spanish hints; Swiss Standard German with ss; 🗣️ ZH / 📝 DE labels, dialect first.
- [What are the levels, modules and lesson count?](tickets/005-levels-and-modules.md): about 118 lessons at 3/week; A1 = Modules 0–5 (arrival kit to free time), A2 = Modules 6–12 (past tense to Zurich social life); both tracks in every lesson; a review per module and a self-check per level; the 12-step grammar backbone.
- [How may lessons use outside sources?](tickets/008-source-use-rules.md): link only, free resources only; default sources are Swiss German for Beginners (dialect, by timestamp) and Nicos Weg + DWDS (Standard German); at least one dialect clip per lesson; one source list with last-checked dates; a link-rot policy.
- [What does a lesson look like?](tickets/006-lesson-template.md): textbook template (dialogue table → vocabulary → how it works → practice with a hidden answer key → self-check → Anki pointer → real-life mission), ⏱️ per section.
- [What format do vocabulary tables and the Anki CSV use?](tickets/007-anki-export.md): lesson tables are the source and the CSVs are generated per module; two cards (recognise ZH, produce from a Spanish prompt) with DE on the back; a custom note type with a one-page setup guide; hierarchical tags.
- [How will dialect content be checked for accuracy?](tickets/009-dialect-accuracy-check.md): a paid Zurich tutor checks one review sheet per module; pre-checks against the linked clip and references; lesson status ⚠️/✅ plus inline ⚠️; study allowed before the check (tag `zh::unchecked`); a stable `#` ID column (this amends the Anki decision).
- [What do reading, review and self-check lessons look like?](tickets/010-special-lesson-types.md): reading lesson = template with a 📄 DE text instead of the dialogue; review lesson = no new words, five recall/role-play blocks; self-check = 45 min with an "I can…" list and recorded tasks, rated ✅🟡❌, redo the module review if ≥⅓ ❌.
- [How is the course laid out in the repo?](tickets/011-repo-layout.md): `course/a1|a2/m<nn>-<slug>/l<nn>-<slug>.md` with module READMEs and review sheets; `course/start/` for the sound key and Anki setup; `anki/`, `tools/`, `reference/sources.md`; zero-padded IDs everywhere (amends Anki and dialect check); footer navigation.
- [When is a lesson or module "done"?](tickets/012-definition-of-done.md): lesson/module/level checklists, mechanical items checked by a `tools/` script and the rest by hand; everything consolidated in [BLUEPRINT.md](../BLUEPRINT.md).

## Not yet specified

<!-- nothing left: the remaining areas graduated into tickets or were ruled out of scope -->

## Out of scope

- **B1 and above**: this effort stops at A2. Once A2 is reached, start a new effort.
- ***fide* exam preparation**: no mock tests or exam-format practice. Only its situation themes are borrowed.
- **fide areas Kinder, Arbeitssuche, Weiterbildung**: they don't match the learner's situation (no children, job already found); see [What are the levels, modules and lesson count?](tickets/005-levels-and-modules.md).
- **Dialects other than Zurich**: mentioned only in passing, never taught.
- **Writing order and batch sizes**: when and in what order lessons get written is execution, not blueprint. The quality side of it is the ticket [When is a lesson or module "done"?](tickets/012-definition-of-done.md).
- **Writing the full lesson content**: this is execution after the blueprint is locked, not part of this map.
