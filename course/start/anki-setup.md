# Anki setup (one time, about 10 minutes)

Every lesson's vocabulary table becomes Anki flashcards. The files `anki/m00.csv`, `anki/m01.csv`, … are **generated** from the lessons by `tools/make_anki.py`; never edit them by hand ([BLUEPRINT §7](../../BLUEPRINT.md#7-vocabulary-and-anki)).

You do this setup once. After that, each module is one import.

---

## 1. Install Anki

Desktop: [apps.ankiweb.net](https://apps.ankiweb.net) (free). On the phone use AnkiDroid (free) or AnkiMobile (paid), synced through a free AnkiWeb account. Imports are easiest on the desktop. You need version 2.1.55 or later for the import options below.

## 2. Create the note type `Züritüütsch`

1. **Tools → Manage Note Types → Add → Add: Basic → name it `Züritüütsch`**.
2. Select it, click **Fields**, and make exactly these 7 fields, **in this order** (rename *Front* to *ID*, *Back* to *ZH*, then add the rest):

   | # | Field | Contains |
   |---|---|---|
   | 1 | ID | stable note ID, e.g. `m00-l02-04` (never shown) |
   | 2 | ZH | 🗣️ Züritüütsch form |
   | 3 | DE | 📝 Standard German |
   | 4 | EN | English |
   | 5 | ES | Español (the prompt for the Produce card) |
   | 6 | Notes | usage notes |
   | 7 | DWDS | link to the DWDS dictionary entry, single words only |

3. Click **Cards**. The Basic type has one card: replace its three boxes with the **Recognise** templates below. Then **Options → Add Card Type** and fill in the **Produce** templates.

### Card 1: Recognise (🗣️ ZH → meaning)

Front template:

<!-- {% raw %} -->
```html
{{#ZH}}<div class="tag">🗣️ ZH</div>
<div class="zh">{{ZH}}</div>{{/ZH}}
{{^ZH}}<div class="tag">📝 DE (reading only)</div>
<div class="zh">{{DE}}</div>{{/ZH}}
```

Back template:

```html
{{FrontSide}}
<hr id="answer">
<div class="meaning">{{EN}}</div>
<div class="es">🇪🇸 {{ES}}</div>
<div class="de">📝 {{DE}}</div>
{{#Notes}}<div class="notes">{{Notes}}</div>{{/Notes}}
{{#DWDS}}<div class="link"><a href="{{DWDS}}">DWDS 🔊</a></div>{{/DWDS}}
```

### Card 2: Produce (🇪🇸 Spanish prompt → 🗣️ ZH)

Front template:

```html
{{#ZH}}<div class="tag">🇪🇸 → 🗣️ ZH</div>
<div class="es-prompt">{{ES}}</div>{{/ZH}}
```

The `{{#ZH}}…{{/ZH}}` wrapper matters: reading lessons have words with no spoken equivalent ("–" in the 🗣️ ZH column). For those, the ZH field is empty, so Anki makes **no** Produce card and the Recognise card shows the 📝 DE word instead.

Back template:

```html
{{FrontSide}}
<hr id="answer">
<div class="zh">{{ZH}}</div>
<div class="meaning">{{EN}}</div>
<div class="de">📝 {{DE}}</div>
{{#Notes}}<div class="notes">{{Notes}}</div>{{/Notes}}
{{#DWDS}}<div class="link"><a href="{{DWDS}}">DWDS 🔊</a></div>{{/DWDS}}
```
<!-- {% endraw %} -->

### Styling (shared by both cards)

```css
.card { font-family: system-ui, sans-serif; font-size: 22px; text-align: center; color: #222; background: #fff; }
.tag { font-size: 13px; color: #888; margin-bottom: 8px; }
.zh { font-size: 32px; font-weight: 600; }
.es-prompt { font-size: 28px; }
.meaning { font-size: 24px; margin-top: 6px; }
.es, .de { font-size: 18px; color: #555; margin-top: 4px; }
.notes { font-size: 15px; color: #777; margin-top: 10px; font-style: italic; }
.link { font-size: 14px; margin-top: 10px; }
.nightMode .card { color: #eee; background: #1e1e1e; }
```

## 3. Import a module

1. **File → Import** and choose `anki/m00.csv` (then `m01.csv` and so on as you reach each module).
2. Anki reads the header lines in the file and should pre-select: separator *Tab*, note type *Züritüütsch*, deck *Züritüütsch*, tags from the last column. Check that the fields map 1 → ID, 2 → ZH, … 7 → DWDS.
3. Set **Existing notes: Update**. The first field (ID) identifies a note, so re-importing a corrected file updates your cards **without losing their review history**.
4. Click **Import**.

## 4. Tags you will see

- `zh::A1::m00::l02`: level, module and lesson. Use **Browse** to study one lesson, e.g. search `tag:zh::A1::m00::l02`.
- `zh::unchecked`: the module's 🗣️ ZH forms have not been checked by a native speaker yet. You can study them anyway. After the tutor's check, the tag disappears when you re-import the regenerated file. (If you want to remove it from old cards: Browse → search `tag:zh::unchecked tag:zh::A1::m00::*` → Notes → Remove Tags.)

## 5. Daily routine

About 15 minutes a day: new cards per day = 10–15 is plenty. Say every 🗣️ ZH answer **out loud** before you turn the card.
