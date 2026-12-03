# Handover: state of Mythos as of 3 December 2026

Read this after `CLAUDE.md` (the project brief) at the start of a fresh session. It records what exists, how the pages are built, and what is left. Everything below is committed and pushed: the live site at pedrowow.github.io/Mythos matches `main`.

## Where things stand

All five phases in `CLAUDE.md` are complete.

| Phase | Status |
|---|---|
| 1. Foundations | Done. Images self-hosted, parchment/dark theme toggle, stories broken into sections with side myths. |
| 2. Twelve Olympians | Done. All twelve have full dossiers. |
| 3. Non-Olympians | Done. Hades, Persephone, Hecate, Prometheus, Pan, Eros, Gaia, Cronus, Nyx, the Fates, the Muses. |
| 4. Myth cycles | Done, with three optional pieces outstanding (see below). |
| 5. Navigation | Done. Timeline extended, archetype index, client-side search, Archetypes and Search in the header, mobile menu. |

**Pages:** 50 in all.
- 26 character pages: 23 full dossiers, plus short pages for Chaos, Rhea and Uranus.
- 19 story pages.
- Home, Characters, Archetypes, Timeline and Search.
- 96 self-hosted images.

**Stories:**
- **Creation Cycle I to VI:** `chaos`, `titans`, `titanomachy`, `three-kingdoms`, `prometheus-mankind`, `five-ages`.
- **The Olympian Age:**
  - `birth-of-aphrodite`, `birth-of-athena`, `apollo-python`, `contest-for-athens`, `persephone-descent`, `dionysus-arrival`.
  - `loves-of-zeus`, a hub page linking six pieces: `zeus-io`, `zeus-europa`, `zeus-danae`, `zeus-callisto`, `zeus-ganymede`, `zeus-punishments`.

## What to do next (suggested order)

1. **Review the judgement-heavy sections on Fable 5.**
   - These are the Archetype, In Modern Life and Correspondences sections of all 23 dossiers. They were written on Opus, not Fable 5 as `CLAUDE.md` asks.
   - Correspondences were checked against sources and anything unattestable was cut or flagged as modern convention, but a second, stricter pass is the brief's intent.
   - Do one dossier per session window, starting with Hermes and Hecate (the ones Pedro uses most in practice).
   - Do not add correspondences without a source; removing a doubtful one is always acceptable.
2. **Finish the Loves of Zeus set (Sonnet).**
   - Three pieces are missing: Leda (the swan; Helen and the Dioscuri), Alcmene (Amphitryon's shape; the birth of Heracles) and Antiope (the satyr; Amphion and Zethus).
   - Copy `stories/zeus-ganymede.html` as the template.
   - The order lives in the hub page `stories/loves-of-zeus.html`, so update it there. Then update the prev/next links in the sidebars of the neighbouring pieces, the timeline's Loves of Zeus track, and the Appears-in lists on `zeus.html` and `hera.html`.
3. **Upgrade Chaos, Rhea and Uranus to full dossiers (Sonnet for structure, Fable 5 for Archetype and Correspondences).** Each is about 200 to 250 words. Rhea in particular deserves a proper page (the Great Mother before Demeter; Cretan cult; the stone in swaddling clothes). Once they have Archetype sections, add them to `archetypes.html`.
4. **Optional further myth cycles**, if Pedro wants more: Orpheus and Eurydice, Demeter at Eleusis (the Hymn in full), the Judgement of Paris, Hephaestus, Aphrodite and Ares (the net), Artemis and Actaeon. Each new story must also be added to the home page, the timeline and the relevant dossiers' Appears-in lists, and the search index must be regenerated.

## How pages are built

There is no template engine. Copy the nearest existing page and edit it by hand. Shared look and behaviour come from three files:

- `css/style.css`: the only stylesheet. Light parchment theme by default, dark theme under `:root[data-theme="dark"]`.
- `js/theme.js`:
  - the theme toggle (persisted as `mythos-theme` in localStorage);
  - the mobile menu, which it builds from each page's own `<nav>` links, so new pages get it for free.
- `js/progress.js`: the reading progress bar on story pages.

**Every page needs:**
- the inline theme script at the top of `<head>`;
- the `<nav>` with Characters, Timeline, Stories, Archetypes and Search;
- the `#theme-toggle` button;
- `js/theme.js` loaded with `defer`.

Paths are `../` from `characters/` and `stories/`.

**Dossier sections, in this order:**
- Essence
- The myths
- Epithets and domains
- The archetype
- In modern life
- Correspondences
- Relations

Each starts with `p.dossier-section-label`. Other dossier classes:
- epithets: `.epithet-list`
- correspondences: `.corr-panel`, `.corr-grid`, `.corr-item`, plus `.corr-flag` for modern convention and `.corr-note` for notes
- relations: `.relations-grid`, `.relation-group`
- Appears in: `.appears-in`

**Story pages:**
- Layout: `.story-layout` with `main.story-main` and `aside.story-sidebar`, which holds "Characters in this story", "Continue reading" and "Note on the sources".
- Side myths use this markup:
  ```html
  <details class="side-myth"><summary><span class="side-myth-label">Side myth</span> Title</summary><div class="side-myth-body">…</div></details>
  ```

**Links:**
- First mention of a deity with a page: `a.char-link`.
- Links to other stories: `a.story-link`.

**Images:**
- `.image-pair` figures with `figcaption` (uncropped; the usual choice)
- `.story-image` (wide 16:7 crop)
- `.story-image-half` and `.character-image-sm` (4:3 crop)
- `.character-image` (16:7)

Captions give artist, title, date and collection, and credit the photographer for CC photographs.

**Character dot colours:** used on cards, in sidebars, in the timeline and in the archetype index. Keep them consistent.

| Deity | Colour | Deity | Colour |
|---|---|---|---|
| Aphrodite | `#d98a9a` | Hephaestus | `#aa6a3a` |
| Apollo | `#c9a84c` | Hera | `#9a7aaa` |
| Ares | `#cc4444` | Hermes | `#d98e32` |
| Artemis | `#7a9a8a` | Muses | `#b08ac0` |
| Athena | `#8a9a6a` | Nyx | `#505070` |
| Chaos | `#7a5e28` | Pan | `#7a8a4a` |
| Cronus | `#b04040` | Persephone | `#8a3a4a` |
| Demeter | `#4a9a8a` | Poseidon | `#4a7aaa` |
| Dionysus | `#7a4a8a` | Prometheus | `#cc7744` |
| Eros | `#c06a7a` | Rhea | `#9a7aaa` |
| Fates | `#8a8aa0` | Uranus | `#4a7aaa` |
| Gaia | `#4a9a7a` | Zeus | `#c9a84c` |
| Hades | `#505060` | | |
| Hecate | `#6a4a7a` | | |

## Checklist when adding or changing a page

1. Write or edit the page, keeping the link density high: link every deity with a page on first mention, and other stories where relevant.
2. Add 2 to 4 images with `tools/fetch-image.py` and log each one in `images/README.md`.
3. Wire it in. For a new story:
   - a card on `index.html`;
   - an event on `timeline.html`;
   - an entry in the Appears-in list of every dossier involved;
   - the "Continue reading" links of its neighbours.

   For a new character: `characters.html`, and `archetypes.html` if the page has an Archetype section.
4. Regenerate search with `python3 tools/build-search-index.py` and commit `search-index.json` with the page.
5. Run `python3 tools/check-site.py`. It must print "OK: no problems".
6. Check that every image loads in a browser before committing, either with the local server and a look at the page, or by script in the browser pane. Serve the site with `python3 -m http.server 8000` (search needs a server).
7. Commit one page or one coherent change at a time. Do not push until Pedro asks.

## Tools (`tools/`)

- `build-search-index.py`: rebuilds `search-index.json` from every character and story page plus the archetype index and the timeline.
- `check-site.py`: offline check.
  - Every relative link and image resolves.
  - No hotlinked images.
  - Images are valid.
  - `<div>`s balance.
- `fetch-image.py`: Wikimedia Commons helper.
  - `search "query"`
  - `info "File:…"` to see licence, artist and date before using an image
  - `fetch "File:…" name.jpg` downloads into `images/`, resized to 1600px and saved at quality 80
  - It sends a generic User-Agent; keep it that way (no personal details).

The two check and fetch tools use macOS `sips`.

## Gotchas learned the hard way

- **Wikimedia rate limits.** It returns HTTP 429 when hit too often. The fetcher retries; if it still fails, wait a minute.
- **Check that the image shows what the caption says.** A Munich vase came back showing the wrong side, with Heracles instead of the scene we wanted.
- **Don't repeat images.** Never use the hero image again as an inline image on the same page.
- **Browser caching while previewing.** The browser caches `css/style.css` and the JSON hard. Add `?v=N` to page URLs, or fetch the file with `{cache: 'reload'}` before reloading.
- **Em-dashes.** Prose has none (house style). The one sanctioned use is the existing "Title — Mythos" pattern in `<title>`, captions ("Artist, Title, date — Collection") and the footer; leave those.
- **Source hedging.** When a detail comes from a late or single source, say so in the text ("Hyginus says…", "later writers add…"). Several invented-sounding details were caught and removed during this build, including an unattested Nyx epithet, a made-up Dionysus quote and a wrong Eleusinia attribution. Stay suspicious of anything that sounds too neat.
- **No mobile nav markup to maintain.** Below 769px the header links are hidden and `theme.js` shows a ☰ menu, so there is nothing to add per page.

## Decisions Pedro has made

- Character-first architecture: dossiers are the destination and stories serve them.
- Archetypes and Search sit in the header nav on every page; a mobile ☰ menu exposes all nav links on phones.
- Pedro reviews design and structure, not mythology content. On content questions, pick the best-attested variant, note the alternative in the text and move on.
