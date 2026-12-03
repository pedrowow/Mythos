#!/usr/bin/env python3
"""Regenerate search-index.json for search.html.

Run from anywhere after adding or editing pages:

    python3 tools/build-search-index.py

This is a development aid, not a build step: the site is served as-is, and
search-index.json is committed alongside the pages. Standard library only.
"""
import json
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {"header", "nav", "footer", "script", "style", "aside", "figcaption", "button"}
SKIP_CLASSES = {"story-breadcrumb", "story-image-caption", "appears-in", "relations-grid",
                "character-symbol", "character-attrs", "dossier-section-label", "story-meta-top"}
SOURCES = [
    ("characters", "Character"),
    ("stories", "Story"),
]
EXTRA = [("archetypes.html", "Index"), ("timeline.html", "Index")]


class Extract(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []          # (tag, skipping) for open elements
        self.skip_depth = 0
        self.title = ""
        self.subtitle = ""
        self.headings = []
        self.text = []
        self._in_title = False
        self._grab = None        # "subtitle" or "heading" while inside one
        self._buf = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        classes = set((a.get("class") or "").split())
        if tag in ("meta", "link", "img", "br", "hr", "input"):
            return
        skipping = tag in SKIP or bool(classes & SKIP_CLASSES)
        self.stack.append((tag, skipping))
        if skipping:
            self.skip_depth += 1
        if tag == "title":
            self._in_title = True
        elif self.skip_depth == 0 and not self.subtitle and classes & {"character-title", "story-subtitle"}:
            self._grab, self._buf = "subtitle", []
        elif self.skip_depth == 0 and tag in ("h2", "h3"):
            self._grab, self._buf = "heading", []

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        while self.stack:
            t, skipping = self.stack.pop()
            if skipping:
                self.skip_depth -= 1
            if t == tag:
                break
        if self._grab and tag in ("p", "h2", "h3"):
            s = norm("".join(self._buf))
            if self._grab == "subtitle":
                self.subtitle = s
            elif s:
                self.headings.append(s)
            self._grab = None

    def handle_data(self, data):
        if self._in_title:
            self.title += data
            return
        if self.skip_depth:
            return
        if self._grab:
            self._buf.append(data)
        self.text.append(data)


def norm(s):
    s = re.sub(r"\s+", " ", s).strip()
    # Text nodes are joined with spaces, which strands punctuation after links.
    return re.sub(r" ([.,;:!?)’”])", r"\1", s)


def index_page(path, kind):
    p = Extract()
    p.feed(path.read_text(encoding="utf-8"))
    title = norm(p.title).split(" — ")[0]
    text = norm(" ".join(p.text))
    # Drop the repeated title/subtitle from the front of the body text.
    for lead in (title, p.subtitle):
        if lead and text.startswith(lead):
            text = text[len(lead):].lstrip()
    return {
        "url": path.relative_to(ROOT).as_posix(),
        "kind": kind,
        "title": title,
        "subtitle": p.subtitle,
        "headings": p.headings,
        "text": text,
    }


def main():
    pages = []
    for folder, kind in SOURCES:
        for f in sorted((ROOT / folder).glob("*.html")):
            pages.append(index_page(f, kind))
    for name, kind in EXTRA:
        pages.append(index_page(ROOT / name, kind))
    out = ROOT / "search-index.json"
    out.write_text(json.dumps(pages, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    words = sum(len(p["text"].split()) for p in pages)
    print(f"{len(pages)} pages, {words:,} words, {out.stat().st_size:,} bytes -> {out.name}")


if __name__ == "__main__":
    main()
