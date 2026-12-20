# Outside audio and practice resources for Züritüütsch and Standard German A1–A2

Research for ticket [002](../wayfinder/tickets/002-audio-resources.md). Checked 2026-12-20.

The course is written in Markdown, so it cannot hold audio itself. Every sound a learner hears has to come from a link to an outside resource. Each resource below was checked against its own site (or its official store or podcast listing) on the date above. "Exists" means the URL returned HTTP 200 and showed the expected content.

**Columns**

- **Deep link:** whether a lesson can link straight to one word or phrase (word), one episode or video (episode), or only to the resource as a whole (site).
- **Stable:** whether the URL is likely to survive for years. "Yes" means an institutional publisher or a long-running ID scheme. "Medium" means a single creator or a commercial product.

## Züritüütsch (Zurich dialect)

| Resource | Type | Dialect | Level | Cost | Terms for linking | Stable | Deep link | Exists |
|---|---|---|---|---|---|---|---|---|
| [Swiss German for Beginners](https://www.youtube.com/@swissgermanbeginners) (YouTube, Andrea) + [swissgermanbeginners.ch](https://swissgermanbeginners.ch/) | Video lessons | **Zurich**: the channel description says "(Kanton of Zurich)" | Beginner and up | Videos free; courses, books and Patreon extras paid | YouTube: linking to public videos is normal use; no reuse of the media | Medium (one creator, about 40K subscribers, 244 videos) | Episode, plus a timestamp (`&t=`) for a phrase | Yes |
| [Beyond the Alps – Lerne Schweizerdeutsch](https://podcasts.apple.com/us/podcast/beyond-the-alps-lerne-schweizerdeutsch/id1846026287) | Podcast | **Zurich** ("Swiss German (Züridütsch)"), same producer | Not stated; everyday topics, roughly A2+ | Free; transcripts on Patreon (paid) | Public podcast; link only | Medium (started 2025, 27 episodes) | Episode | Yes |
| [Schweizerdeutsch Wörterbuch](https://apps.apple.com/us/app/schweizerdeutsch-w%C3%B6rterbuch/id1590726206) (iOS app, Peter Schorn) | Dictionary with audio | **Zurich** ("Dialekt von Zürich") | All | USD 9.99 one-off | Commercial app; audio cannot be reused, only the store page can be linked | Medium | Site only (the audio lives inside the app) | Yes (v1.9) |
| [PRO ZURITUUTSCH](https://pro-zurituutsch.ch/) (foundation, 1998) | Texts plus read-aloud recordings | **Zurich** | Native or literary level, B2+ | No price shown | No terms published; treat as link-only | Medium (small foundation) | Text or recording page (e.g. `/PodCast/Gedichte`) | Yes |
| [Swiss German Online](https://podcasts.apple.com/us/podcast/swiss-german-online/id1563378488) (Kathrin) | Podcast | Swiss German; region not stated | Mostly B2–C1; A1/A2 texts for paying members only | Free podcast; membership paid | Public podcast | Medium (100 episodes, still active) | Episode | Podcast yes; the swissgermanonline.ch site has an invalid TLS certificate (only plain http works) |
| [Pimsleur Swiss German](https://www.pimsleur.com/learn-swiss-german/) | Audio course | Mixed urban accents: "St. Gallen, Zürich, and Basel" | A1 | Paid (price not shown publicly) | Commercial | Yes | Site only | Yes |
| [Easy Swiss German](https://www.youtube.com/@EasySwissGerman) (YouTube) | Video | Not stated | Beginner | Free | YouTube | Low (15 videos) | Episode, plus timestamp | Yes |
| [easyswissgerman.ch](https://www.easyswissgerman.ch/) / [@easyswissgermanofficial](https://www.youtube.com/@easyswissgermanofficial) | Video lessons with per-sentence audio | Not stated; aimed at French speakers | Beginner | Free | Has a legal notice (/legal/) but no terms of use | Low (13 videos, new) | Lesson | Yes |
| [SRF Dini Mundart](https://www.srf.ch/audio/dini-mundart) | Podcast about dialect | Swiss German in general | Native speakers (C1+) | Free (public broadcaster) | SRF; link only | Yes | Episode | Yes |
| [Schweizerisches Idiotikon](https://www.idiotikon.ch/woerterbuch/idiotikon-digital) / [digital.idiotikon.ch](https://digital.idiotikon.ch/) | Historical dialect dictionary | All Swiss German dialects | Reference | Free to search online | Not stated; a REST webservice exists | Yes | Search URL (`?suchwort=`) | Yes, **but no audio** |
| [Dialäktatlas](https://www.dialektatlas.ch/) (vdf, 2025) | Dialect atlas of changes since 1950, with an "Audios" section | All regions | Linguistics | Book is paid; site text is CC BY-NC-ND | CC BY-NC-ND (link and attribute; no derivatives) | Yes | Site | Yes |
| [Wikimedia Commons: Swiss German pronunciation](https://commons.wikimedia.org/wiki/Category:Swiss_German_pronunciation) | Audio files | Mixed | – | Free | CC licences on each file | Yes | File | Yes, **but only 4 files** |
| [Forvo](https://forvo.com/) (gsw) | Crowd-recorded pronunciations | Swiss German, region set per speaker | Word level | Free to listen; paid API | No longer CC since 2019 (per [Wikipedia](https://en.wikipedia.org/wiki/Forvo)) | Medium | Word (`/word/<slug>/`) | Blocks automated checks (HTTP 403); terms could not be read |
| Dialäkt Äpp (`dialaektaepp.ch`) | (formerly a UZH dialect app) | – | – | – | – | **Dead** | – | **No**: the domain now hosts an unrelated gaming blog. Do not link. |

## Standard German (Hochdeutsch) A1–A2

| Resource | Type | Level | Cost | Terms for linking | Stable | Deep link | Exists |
|---|---|---|---|---|---|---|---|
| [DW Nicos Weg](https://learngerman.dw.com/en/nicos-weg/c-36519789) | Video course with exercises and grammar pages | A1, A2, B1 (the page says "A1 to B1") | Free, publicly funded | DW legal notice at `/en/legal-notice/a-57667099`; it is rendered by JavaScript and its text could not be read. Linking to public pages is normal use; do not re-host the media | Yes (state broadcaster; numeric IDs) | Lesson (e.g. [`/en/hallo/l-37250531`](https://learngerman.dw.com/en/hallo/l-37250531)) | Yes |
| [DWDS](https://www.dwds.de/wb/Haus) | Dictionary with audio for each headword | Reference | Free | [Terms](https://www.dwds.de/d/nutzungsbedingungen): reuse only with permission, and the source must be cited; linking is not restricted | Yes (BBAW academy) | **Word**: entry `dwds.de/wb/<word>`, audio `dwds.de/audio/001/das_Haus.mp3` | Yes |
| [Wiktionary (de)](https://de.wiktionary.org/wiki/Haus) + Commons audio | Dictionary with "Hörbeispiele" | Reference | Free | Audio is CC BY-SA (e.g. [De-Haus.ogg](https://commons.wikimedia.org/wiki/File:De-Haus.ogg), CC BY-SA 3.0); can even be reused with attribution | Yes | **Word** | Yes |
| [Easy German](https://www.easygerman.org/) / [YouTube](https://www.youtube.com/@EasyGerman) | Street interviews, "Super Easy German", podcast | A1–C1 | Videos free; membership (transcripts, exercises) paid | YouTube | Yes (684K subscribers, 1.7K videos) | Episode, plus timestamp | Yes |
| [nachrichtenleicht](https://www.nachrichtenleicht.de/) (Deutschlandfunk) | News in plain language, with audio on many articles | About A2–B1 | Free | Public broadcaster; link only | Yes | Article | Yes |
| [Slow German](https://slowgerman.com/) | Podcast | B1+ (as the site says) | Podcast free; Premium paid | Link only | Medium (one creator, 300+ episodes) | Episode (`/YYYY/MM/DD/slug/`) | Yes |
| [vhs-Lernportal](https://www.vhs-lernportal.de/) | Online German courses (Volkshochschule) | A1–B1 | Free with registration | Account required, so links are less useful from a lesson | Yes | Site (needs login) | Yes (needs JavaScript; course details could not be read) |
| Goethe-Institut exercises (`goethe.de/en/spr/ueb.html`) | Exercises | A1+ | Free | – | Yes | – | Blocks automated checks (HTTP 403); not verified |

## Notes

1. **No free, word-level Zurich audio dictionary exists on the open web.** The only Zurich dictionary with audio for every entry is the paid iOS app *Schweizerdeutsch Wörterbuch*, and its audio cannot be deep-linked. The Idiotikon is free and authoritative, but it is a historical text dictionary with no audio. Wikimedia Commons has only 4 Swiss German pronunciation files. Forvo has gsw recordings, but they come from mixed regions, their licence has been restrictive since 2019, and the site blocks automated checks.
2. **For Züritüütsch, the most practical approach is to link a video at a timestamp.** YouTube supports `https://youtu.be/<id>?t=<seconds>`, so a lesson can send the learner to the exact moment a phrase is said. *Swiss German for Beginners* is the only free source that both says it teaches Canton of Zurich dialect and has a large back catalogue (244 videos). It also runs the Zurich-dialect podcast *Beyond the Alps*. The weakness is that it depends on a single creator. Ticket 009 (dialect accuracy check) should still review any phrase taken from it.
3. **Standard German has good word-level links.** Both DWDS (`/wb/<word>`, with an MP3 for each headword) and Wiktionary (CC BY-SA audio) give every vocabulary item its own pronunciation link. DWDS is the more consistent of the two; Wiktionary has the more permissive licence.
4. **Nicos Weg suits this learner.** The protagonist, Nico, is from Spain, and the course has an English interface for A1–A2. Each lesson has its own numeric-ID URL, so a course module can link the matching lesson.
5. **Link only; never copy.** Apart from the Wikimedia/Wiktionary files (CC BY-SA), none of these resources allows the audio to be re-hosted. The Markdown course should link out and attribute, and should not embed or download the media. This affects ticket 008 (source-use rules).
6. **Link rot.** The Dialäkt Äpp domain is now an unrelated blog, and swissgermanonline.ch serves an invalid certificate. Single-creator resources should be re-checked before each release. Institutional sources (DW, DWDS, Wiktionary, SRF, Deutschlandfunk, Idiotikon) are the safe long-term links.
7. **What could not be verified.** DW's terms text, Forvo's licence page and Goethe's exercise pages could not be read: the first is rendered by JavaScript and the other two return 403 to automated clients. Pimsleur and swissgermanbeginners.ch do not show prices publicly.

## Recommendation: default audio source per track

- **Züritüütsch:** **Swiss German for Beginners** ([YouTube @swissgermanbeginners](https://www.youtube.com/@swissgermanbeginners)), linked by video and timestamp, with **Beyond the Alps** (same producer, Züridütsch) as the listening/podcast supplement. If a learner wants an offline Zurich word-audio dictionary, recommend the paid *Schweizerdeutsch Wörterbuch* app as optional, never required.
- **Standard German:** **DW Nicos Weg** as the default for lesson-level audio and video (free, A1–A2, stable per-lesson URLs, English UI). Use **DWDS** as the default for word-level pronunciation links, and Wiktionary/Commons as the fallback whenever a CC-licensed file is needed.
