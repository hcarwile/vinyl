# Harry & Jenna's Records

This is a coffee-table iPad site for our real record collection, with 121 records.
It ties the physical shelf (five color-coded divider sections) to the screen. You can browse by vibe,
read the backstory, then follow the colored location tag to the exact slot.

## Files
| File | What it is |
|---|---|
| `index.html` | The whole app (inline CSS and JS). Open it straight from a file or host it on GitHub Pages. |
| `records.js` | Collection data, generated from `vinyl-work/` (see below). Plain JS, so it works from `file://`. |
| `covers/` | Local cover images (Cover Art Archive / iTunes artwork). A missing cover shows a generated sleeve in the section color. |
| `vendor/qrcode.js` | QR library (bundled, so the divider sheet works offline). |
| `divider-sheet.pdf` | The printable divider labels and the Now Playing / Return slot card. |
| `collection-list.md` / `.csv` | The plain master list. |

## The physical system (the site mirrors it exactly)
Left to right, five dividers:

1. **Orange: Soul, Funk & Disco** (includes the R&B and disco 12" singles)
2. **Blue: Jazz**
3. **Green: Rock, Indie & Hip-Hop** (metal, psych, punk, pop)
4. **Purple: Vocal, Country & Easy Listening** (plus the comedy LP and the Spanish-guitar and Greek LPs)
5. **Red: Holiday, Soundtracks & Compilations** (every Various Artists record lives here)

**Filing rule inside a section:** A–Z by the artist name *as printed on the sleeve*, ignoring a leading "The"
(so Frank Sinatra files under F, and The Isley Brothers under I). The same artist's records go oldest first.
Numbers file before A. In the red section, named artists come first, then all **Various Artists** records,
filed A–Z by album title.

No record has a stored slot number. The site works out each record's position and its "between X and Y"
neighbors from the list, so adding a record never breaks the tags.

## Using it on the iPad
- **Browse**: filter by vibe (Sunday morning, dinner party, late night, get up & dance, road trip, deep listen, holiday), energy and section, or search.
- **Pick for us**: choose a mood and an energy level (1–5) and get three suggestions, each with its shelf location. Records you haven't played recently are favored. The "Artists you don't usually play" row lives here too.
- **Album page**: cover, backstory, a mini career timeline, what to listen for on Side A and Side B (or key tracks), fun facts, label and format, plus the big colored location tag and **Find it**.
- **Find it**: the five sections drawn as a shelf, with the target section lit up and a marker at the record's position, "about 1/3 of the way in", the two neighbors, and a close-up of the spines around it.
- **Now playing**: logs a play and shows the **Return slot** so the record goes back in the right place. Undo is available from the toast.
- **Guests** (top right): a big-button mode. Tap a vibe, get three picks, and follow the tag.
- **Played**: the play log and stats (stored on this device).
- **Wishlist**: add or remove records we're hunting for (stored on this device).
- **Dividers**: the printable sheet. Set the site URL first, then print.
- 🌗 toggles light and dark.

Tip: on the iPad, open the site in Safari, then Share → **Add to Home Screen** for a full-screen app feel.

## Put it on GitHub Pages
1. Create a repo (e.g. `vinyl`) and upload everything in this folder (including `covers/` and `vendor/`).
2. Go to Settings → Pages → Deploy from branch → `main` / root.
3. Your site will be at `https://<username>.github.io/vinyl/`. Put that address in `records.js` → `config.siteUrl`
   (or type it into the box on the Dividers page), then print the dividers so the QR codes open each section
   (`…/#/section/soul`, `…/#/section/jazz`, and so on).

## Adding records
Preferred: add the record to the next `setNN.py` in `tools/` (a copy of the build scripts), add its notes entry in a `notes_*.py` file, and run:
```
cd tools && python3 covers.py && python3 build_site.py && python3 build_list.py
```
`build_site.py` maps it to a section from its genre (Various Artists always go to red) and regenerates `records.js`.

By hand: copy any entry in `records.js` and set `section`, `moods` (1–3 ids) and `energy` (1–5). `notes` can stay empty.
The location tag and the divider letter ranges update automatically. If the new record changes a divider's
letter range, reprint that label.

## Notes policy
Liner notes stick to well-documented facts: chart positions, awards, personnel and famous samples.
Where something couldn't be verified (exact side splits, obscure pressings), it's left out. Some albums
therefore show "Key tracks" instead of Side A / Side B, and compilations and obscure 12"s carry only a short, honest note.
