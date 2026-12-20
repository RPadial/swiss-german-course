---
id: "006"
title: What does a lesson look like?
type: prototype
status: closed
assignee: RPadial
blocked_by: ["004", "005", "008"]
---

## Question

Prototype one complete sample lesson in markdown to fix the lesson template: section order, Züritüütsch and Standard German side by side, the Spanish-tip box, audio links, the vocabulary table, exercises with a <details> answer key, and the time budget per section. Iterate with the learner until the template is locked.

## Context

Prototype: branch `prototype/lesson-template` (local, throwaway), folder `prototype/lesson-template/`. Three variants of "M1 · L3 · At the bakery": A textbook, B dialogue-first, C session plan.

## Resolution

Chosen with the learner (prototype review, 2026-12-20): **Variant A (textbook)**, plus the **real-life mission** from variant C. Nothing missing, and the length fits 25 min.

The locked template, in section order:

1. **Header**: `# M<n> · L<n> · <English title> (*<ZH title>*)`, then a quote block with module, lesson x of y, ⏱️ time, level, and the **goal** sentence.
2. **Dialogue** (⏱️ about 5 min):
   - a 🎧 link in the source-use format
   - a 4-column table: speaker emoji | 🗣️ ZH | 📝 DE | English
   - a 💬 "In chat you may see" line with 2–3 chat variants (reading only)
3. **Vocabulary** (⏱️ about 5 min): a table with 🗣️ ZH | 📝 DE | English | Español | Notes. ZH nouns carry their article (*s Gipfeli*). The exact columns may be adjusted by the Anki-format ticket.
4. **How it works** (⏱️ about 5 min):
   - 1–2 short grammar or usage points, bold-titled
   - a `> 🇪🇸 **Spanish tip**` blockquote when Spanish helps
   - a 🔊 new-sound hint pointing to the sound key, only when a new difficult sound first appears
5. **Practice** (⏱️ about 8 min):
   - numbered sub-exercises, each labelled 🗣️ ZH or 📝 DE
   - at least one 📝 DE reading item
   - all answers in a single `<details><summary>✅ Answers</summary>` at the end of the section
6. **Self-check** (⏱️ about 2 min): 2–4 `- [ ] I can …` items tied to the goal.
7. **Anki pointer**: 📇 line naming the CSV and the lesson tag.
8. **🏃 Real-life mission**: one concrete thing to do in Zurich using today's phrases.

Sections are separated by `---`, and each `##` heading carries its ⏱️ time budget.
