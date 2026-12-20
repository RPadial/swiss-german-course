---
id: "007"
title: What format do vocabulary tables and the Anki CSV use?
type: grilling
status: closed
assignee: RPadial
blocked_by: ["006"]
---

## Question

Define the vocabulary table columns in a lesson (e.g. Züritüütsch / Standard German / English / Spanish / gender / notes / audio link), and how they turn into an Anki-importable CSV: one deck or one deck per level, note type and fields, card directions, tags, and whether the CSV is maintained by hand or generated from the lesson tables.

## Resolution

Decided with the learner (grilling, 2026-12-20), building on [What does a lesson look like?](006-lesson-template.md).

1. **Single source of truth**: each lesson's vocabulary table is the only place a word is recorded. The Anki CSVs are **generated** from the tables by a script, which gets written later, with the lessons. Nobody edits the CSVs by hand.
2. **Phrases are rows too**: a lesson's key phrases (e.g. *Susch no öppis?*, *Ich hett gèèrn …*) go into its vocabulary table and become cards.
3. **Table columns**: 🗣️ ZH (with article) | 📝 DE (with article) | English | Español | Notes. There are no plural, example or audio columns.
4. **Note → cards**: one note per row, two cards:
   - **Recognise**: 🗣️ ZH → meaning
   - **Produce**: Spanish prompt → 🗣️ ZH
   - 📝 DE is shown on the back of both cards for reference; it has no card of its own.
5. **Prompt language**: Spanish on the Produce card (it tells *tú / usted / vosotros* apart); English on the back.
6. **Deck, files, tags**:
   - one deck, `Züritüütsch`
   - one CSV per module, `anki/m<n>.csv`
   - hierarchical tags `zh::<level>::m<n>::l<nn>` (e.g. `zh::A1::m1::l03`)
   - tab-separated UTF-8 with Anki file headers (`#separator:tab`, `#notetype:Züritüütsch`, `#deck:Züritüütsch`, `#tags column:<n>`)
7. **DWDS field**: auto-generated link `https://www.dwds.de/wb/<word>` for **single-word** 📝 DE entries only (articles stripped); it stays empty for phrases.
8. **Custom note type** `Züritüütsch` with fields ZH, DE, EN, ES, Notes, DWDS and the two card templates. A one-page **Anki setup guide** in the course gives copy-paste templates, so the learner creates the note type once.

### Amendment (2026-12-20)

Changed by [How will dialect content be checked for accuracy?](009-dialect-accuracy-check.md):
- The vocabulary table gains a first column `#` with stable row numbers.
- The note type's first field is now `ID` (`m<n>-l<nn>-<#>`), so the fields are ID, ZH, DE, EN, ES, Notes, DWDS.
- Notes from modules not yet checked by a native speaker carry the extra tag `zh::unchecked`.

### Amendment: zero-padding (2026-12-20)

Changed by [How is the course laid out in the repo?](011-repo-layout.md): module numbers are zero-padded everywhere, so IDs are `m01-l03-04` (not `m1-l03-04`), tags are `zh::A1::m01::l03`, and CSV files are `anki/m01.csv`.
