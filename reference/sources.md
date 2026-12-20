# Source list

This is the **only** list of outside resources the course may link to ([BLUEPRINT §6](../BLUEPRINT.md#6-sources-and-audio)). A lesson may link a source only if it is in the "Allowed" table. The lesson checker (`tools/check_lessons.py`) reads the **Link domains** column to validate every 🎧 link.

Rules: link only, never re-host; quotes at most one sentence, with attribution; free resources only (paid ones go under *Optional extras*).

## Allowed

| Name | Track | URL | Link domains | Cost | Licence | Permitted use | Last checked |
|---|---|---|---|---|---|---|---|
| Swiss German for Beginners (YouTube, Andrea) | 🗣️ ZH | https://www.youtube.com/@swissgermanbeginners | youtube.com, youtu.be | Videos free; Patreon extras paid | Standard YouTube licence | Link to public videos by timestamp (`https://youtu.be/<id>?t=<seconds>`); no download or re-hosting | 2026-12-20 |
| Beyond the Alps – Lerne Schweizerdeutsch (podcast, same creator) | 🗣️ ZH (from A2) | https://podcasts.apple.com/us/podcast/beyond-the-alps-lerne-schweizerdeutsch/id1846026287 | podcasts.apple.com | Free; transcripts on Patreon (paid) | Public podcast | Link to episodes | 2026-12-20 |
| Easy Swiss German (YouTube) — **backup** for the dialect channel; dialect not confirmed as Zurich | 🗣️ ZH | https://www.youtube.com/@EasySwissGerman | youtube.com, youtu.be | Free | Standard YouTube licence | Link only, and only if the default channel has no clip | 2026-12-20 |
| Zurich Tourism – Zurich dialect | 🗣️ ZH (spelling cross-check) | https://www.zuerich.com/en/inform-plan/useful-information-and-services/zurich-dialect | zuerich.com | Free | Website | Link; cross-check spellings | 2026-12-20 |
| Verein Züritüütsch – Schreibweise | 🗣️ ZH (spelling cross-check) | https://www.xn--zrittsch-65ada.org/zueritueuetsch/schreibweise | xn--zrittsch-65ada.org | Free | Website | Link; cross-check spellings | 2026-12-20 |
| DW – Nicos Weg | 📝 DE | https://learngerman.dw.com/en/nicos-weg/c-36519789 | learngerman.dw.com | Free | DW terms (not readable by script; link only) | Link to lessons. Its audio is **Germany** Standard German | 2026-12-20 |
| DWDS | 📝 DE | https://www.dwds.de | dwds.de | Free | [Terms](https://www.dwds.de/d/nutzungsbedingungen): reuse only with permission | Link to entries `https://www.dwds.de/wb/<word>` for word audio | 2026-12-20 |
| Wiktionary (de) | 📝 DE | https://de.wiktionary.org | de.wiktionary.org | Free | CC BY-SA | Link only (course rule, even though the licence allows more) | 2026-12-20 |
| Migros – weekly offers | 📝 DE | https://www.migros.ch/de/offers/home | migros.ch | Free | Commercial website | Link as a real example of offer flyers | 2026-12-20: blocks automated checks (HTTP 403); check by hand |
| Kanton Zürich – Willkommen (newcomer information) | 📝 DE | https://www.zh.ch/de/migration-integration/willkommen/deutsch/ankommen.html | zh.ch | Free | Official website | Link as a real example of official texts | 2026-12-20 |
| ZVV – Abos und Tickets (Zurich public transport fares) | 📝 DE | https://www.zvv.ch/de/abos-und-tickets.html | zvv.ch | Free | Official website of the Zurich transport network | Link as a real example of fare information | 2026-12-20 |
| Europass – CEFR self-assessment grid (official A1–C2 "I can…" descriptors, PDF) | 📝 DE, 🗣️ ZH (level descriptors) | https://europass.europa.eu/system/files/2020-05/CEFR%20self-assessment%20grid%20EN.pdf | europass.europa.eu | Free | © European Union and Council of Europe | Link; self-check statements paraphrase it (coe.int blocks automated fetching, so this copy was used to check the wording) | 2026-12-20 |

## Optional extras (paid, never required)

| Name | Track | URL | Cost | Note |
|---|---|---|---|---|
| Schweizerdeutsch Wörterbuch (iOS app) | 🗣️ ZH | https://apps.apple.com/us/app/schweizerdeutsch-w%C3%B6rterbuch/id1590726206 | about USD 10, one-off | Zurich dialect, audio for every entry |
| Swiss German for Beginners on Patreon | 🗣️ ZH | https://www.patreon.com/swissgermanbeginners | monthly | Transcripts of the videos linked in the lessons |
| Pimsleur Swiss German | 🗣️ ZH | https://www.pimsleur.com/learn-swiss-german/ | paid | Mixed accents (St. Gallen, Zurich, Basel) |

## Banned

| Domain | Reason |
|---|---|
| dialaektaepp.ch | Dead: now an unrelated blog |
| swissgermanonline.ch | Invalid TLS certificate |
