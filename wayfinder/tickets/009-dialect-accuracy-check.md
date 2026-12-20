---
id: "009"
title: How will dialect content be checked for accuracy?
type: grilling
status: closed
assignee: RPadial
blocked_by: ["001", "002"]
---

## Question

The lessons will be drafted with AI help, and written Züritüütsch is error-prone (there's little written data, and it varies by region). Decide how dialect forms get checked before a lesson counts as done: cross-check against a named dictionary, review by a native speaker (e.g. a tandem partner in Zurich), mark unverified forms in the text, or a mix.

## Resolution

Decided with the learner (grilling, 2026-12-20).

1. **Reviewer**: a paid online tutor from Zurich (italki or Preply, about CHF 30–40/h), about one hour per module. Switch to a tandem partner, colleague or friend once a Zurich network exists.
2. **Review sheet per module**: a single list of every 🗣️ ZH form in the module, with 📝 DE and English beside it. The reviewer corrects the list (about 30–45 min), not whole lessons.
3. **Pre-checks while writing**:
   - key phrases are taken from what is actually said in the lesson's linked 🎧 clip wherever possible
   - words are cross-checked against the Zurich Tourism list, the Verein Züritüütsch spelling page and the research findings
   - anything unsupported is marked doubtful on the review sheet
4. **Status display**:
   - in each lesson header, a status line: "Dialect check: ⚠️ not yet checked" or "✅ checked by a native speaker, <date>"
   - an inline ⚠️ only on individually doubtful forms
5. **Study before the check**: allowed. Anki notes from unchecked modules carry an extra `zh::unchecked` tag, which is removed once the module is checked.
6. **Stable note IDs** (amends [What format do vocabulary tables and the Anki CSV use?](007-anki-export.md)): every note gets an **ID as its first field**, so a re-import updates the existing card instead of duplicating it and losing its review history.
7. **ID column**: the vocabulary table gets a first column `#` (01, 02, …):
   - numbers are never reused or renumbered
   - a new row takes the next free number, even if inserted in the middle
   - full ID = `m<n>-l<nn>-<#>` (e.g. `m1-l03-04`)

### Amendment: zero-padding (2026-12-20)

Changed by [How is the course laid out in the repo?](011-repo-layout.md): module numbers are zero-padded everywhere, so IDs are `m01-l03-04` (not `m1-l03-04`), tags are `zh::A1::m01::l03`, and CSV files are `anki/m01.csv`.
