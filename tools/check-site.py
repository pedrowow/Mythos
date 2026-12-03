"""Offline site check (run: python3 tools/check-site.py).

Every relative href/src in every HTML page resolves to a file; images are valid JPEG/PNG; no hotlinked images;
<div>s balance. macOS only (uses sips).

Original summary: every relative href/src in every HTML page resolves to a file; images are valid JPEG/PNG; no hotlinked images."""
import os, re, subprocess, sys
from html.parser import HTMLParser

from pathlib import Path
REPO = str(Path(__file__).resolve().parent.parent)

class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.refs = []; self.depth = 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "a" and "href" in a: self.refs.append(("href", a["href"]))
        if tag in ("img", "script") and "src" in a: self.refs.append((tag, a["src"]))
        if tag == "link" and "href" in a: self.refs.append(("link", a["href"]))
        if tag == "div": self.depth += 1
    def handle_endtag(self, tag):
        if tag == "div": self.depth -= 1

problems = []; pages = 0; imgs = set()
for root, _, files in os.walk(REPO):
    if "/.git" in root: continue
    for f in files:
        if not f.endswith(".html"): continue
        path = os.path.join(root, f); pages += 1
        p = P(); p.feed(open(path, encoding="utf-8").read())
        rel = os.path.relpath(path, REPO)
        if p.depth != 0: problems.append(f"{rel}: unbalanced <div> ({p.depth:+d})")
        for kind, ref in p.refs:
            if ref.startswith(("http://", "https://")):
                if kind == "img": problems.append(f"{rel}: hotlinked image {ref}")
                continue
            if ref.startswith(("#", "mailto:", "javascript:")): continue
            target = os.path.normpath(os.path.join(os.path.dirname(path), ref.split("#")[0].split("?")[0]))
            if not os.path.exists(target): problems.append(f"{rel}: missing {ref}")
            elif kind == "img": imgs.add(target)
for t in sorted(imgs):
    out = subprocess.run(["sips", "-g", "pixelWidth", t], capture_output=True, text=True).stdout
    if "pixelWidth" not in out: problems.append(f"bad image {t}")
print(f"{pages} pages, {len(imgs)} images referenced")
print("\n".join(problems) if problems else "OK: no problems")
