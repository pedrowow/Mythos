# Mythos: A Greek Mythology Atlas

A personal reading site for Greek mythology, built around the gods as archetypes. Each major deity has a dossier (essence, myths, epithets, Jungian reading, modern life, correspondences for practice, relations); the stories serve the dossiers, and everything is cross-linked.

Static HTML, CSS and vanilla JavaScript, served by GitHub Pages as-is. No build step, no frameworks, no npm. Project brief and content standards: see `CLAUDE.md`.

## Structure

```
index.html            home: story cycles and character strip
characters.html       all characters, grouped by generation
archetypes.html       the gods grouped by psychological pattern
timeline.html         scrollable timeline of the myth cycles
search.html           client-side search (reads search-index.json)
search-index.json     generated search index (commit it with page changes)

css/style.css         the one shared stylesheet (parchment default, dark theme)
js/theme.js           light/dark toggle, persisted in localStorage
js/progress.js        reading progress bar on story pages
js/search.js          search logic for search.html
tools/build-search-index.py   regenerates search-index.json (dev aid)
tools/check-site.py           offline link, image and markup check
tools/fetch-image.py          Wikimedia Commons search and download helper
HANDOVER.md           current state and next steps, for a fresh session

characters/           26 pages: 23 full dossiers, plus short pages for
                      Chaos, Rhea and Uranus
stories/              19 story pages in two cycles:
                      Creation Cycle I to VI (chaos, titans, titanomachy,
                      three-kingdoms, prometheus-mankind, five-ages)
                      Olympian Age (birth-of-aphrodite, birth-of-athena,
                      apollo-python, contest-for-athens, persephone-descent,
                      dionysus-arrival, and loves-of-zeus with its six
                      linked pieces, zeus-*.html)
images/               self-hosted artwork; see images/README.md
```

## Adding or changing pages

- Copy the nearest existing page as a template. Every page needs the theme script in `<head>`, the theme-toggle button in the nav, and `js/theme.js`; story pages also need the reading-progress div and `js/progress.js`.
- Link the first mention of any deity with a page using `.char-link`, and related stories with `.story-link`.
- Add new stories to `index.html`, to the timeline, and to the "Appears in" list of each dossier that features in them. Add new characters to `characters.html`, and to `archetypes.html` if they have an Archetype section.
- Then regenerate the search index:

```
python3 tools/build-search-index.py
```

## Viewing locally

Search fetches its index, so it needs a server rather than opening files directly:

```
python3 -m http.server 8000
```

Then open http://localhost:8000.

## Images

Never hotlink. For each image:

1. Find public-domain artwork on Wikimedia Commons (pre-1928 works, or explicit PD/CC licences; credit CC photographers).
2. Download, resize to max 1600px, compress as JPEG quality ~80, and save to `images/` with a descriptive kebab-case filename.
3. Reference it with a relative path, caption it (artist, title, date, collection) and log it in `images/README.md`.
4. Check it loads before committing.

Code and content drafted with Claude.
