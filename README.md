# Züritüütsch for a Spanish speaker moving to Zurich

A self-study course to reach about **A2** in spoken and heard Zurich German (🗣️ ZH), plus **A2 reading** of Standard German (📝 DE), in 9–12 months. The course is in English, with 🇪🇸 Spanish tips where Spanish helps. How it is built: [BLUEPRINT.md](BLUEPRINT.md). Terms: [GLOSSARY.md](GLOSSARY.md).

## How to use it

- **Start here**: set up Anki once ([Anki setup](course/start/anki-setup.md)) and keep the [sound key](course/start/sound-key.md) handy.
- **Each lesson** takes about 25 minutes: dialogue with a linked 🎧 clip → vocabulary → how it works → practice (answers hidden in ✅) → self-check → 🏃 real-life mission.
- **Two tracks**: 🗣️ ZH (Züritüütsch) is for listening and speaking; 📝 DE (Standard German) is for reading and writing. Dialect always comes first.
- **Dialect check**: each lesson says whether a native Zurich speaker has checked its dialect (✅) or not yet (⚠️). You can study ⚠️ lessons; corrections reach your Anki cards on re-import.
- **Audio**: Markdown can't play sound, so lessons link to timestamped clips. All allowed sources are in [reference/sources.md](reference/sources.md).

## Weekly rhythm (about 5 h)

| What | How much |
|---|---|
| Lessons | 3 a week, about 25 min each |
| Anki | about 15 min a day, answers out loud |
| Listening | the lesson's linked clips again, then more videos from the same channel |
| Real life | each lesson's 🏃 mission |

## Contents

### Start

- [Sound key](course/start/sound-key.md)
- [Anki setup](course/start/anki-setup.md)

### A1 (modules 00–05)

| # | Module | By the end you can… | Status |
|---|---|---|---|
| 00 | [Arrival kit](course/a1/m00-arrival-kit/README.md) | …greet people, ask them to switch language, and get through your first counters | written · ⚠️ dialect not yet checked |
| 01 | [Shopping](course/a1/m01-shopping/README.md) | …shop, ask for things and pay | written · ⚠️ dialect not yet checked |
| 02 | [Getting around](course/a1/m02-getting-around/README.md) | …buy tickets, understand transport announcements and ask the way | written · ⚠️ dialect not yet checked |
| 03 | [Home and neighbours](course/a1/m03-home-and-neighbours/README.md) | …talk about your flat and follow building rules | written · ⚠️ dialect not yet checked |
| 04 | [Work A1](course/a1/m04-work/README.md) | …introduce yourself and make small talk at work | written · ⚠️ dialect not yet checked |
| 05 | [Free time A1](course/a1/m05-free-time/README.md) | …accept or turn down invitations and make plans | written · ⚠️ dialect not yet checked |
| | [Self-check A1](course/a1/self-check-a1.md) | …see what you can already do and what to repeat before A2 | written · ⚠️ dialect not yet checked |

### A2 (modules 06–12)

| # | Module | By the end you can… | Status |
|---|---|---|---|
| 06 | [Telling what happened](course/a2/m06-telling-what-happened/README.md) | …say what you did and what happened | written · ⚠️ dialect not yet checked |
| 07 | [Health](course/a2/m07-health/README.md) | …make an appointment and describe symptoms | written · ⚠️ dialect not yet checked |
| 08 | [Authorities](course/a2/m08-authorities/README.md) | …handle permits and official letters | written · ⚠️ dialect not yet checked |
| 09 | [Housing A2](course/a2/m09-housing/README.md) | …look at flats and deal with the landlord | written · ⚠️ dialect not yet checked |
| 10 | [Post, bank, insurance](course/a2/m10-post-bank-insurance/README.md) | …handle parcels, payments and health insurance | written · ⚠️ dialect not yet checked |
| 11 | [Work A2](course/a2/m11-work/README.md) | …handle phone calls and simple meetings | written · ⚠️ dialect not yet checked |
| 12 | [Zurich social life](course/a2/m12-social-life/README.md) | …join a club and talk about local customs | written · ⚠️ dialect not yet checked |
| | [Self-check A2](course/a2/self-check-a2.md) | …see what you can do at the end of A2 and what to repeat | written · ⚠️ dialect not yet checked |

## For the writer

```sh
python3 tools/check_lessons.py m00      # mechanical definition-of-done checks
python3 tools/make_anki.py m00          # regenerate anki/m00.csv from the vocabulary tables
python3 tools/make_review_sheet.py m00  # regenerate the module's review sheet for the tutor
```
