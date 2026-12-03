"""Wikimedia Commons helper for self-hosted images. macOS only (uses sips).
Wikimedia rate-limits (HTTP 429): the script retries; if it still fails, wait a minute.

search:  python3 tools/fetch-image.py search "query" ["query2" ...]
info:    python3 tools/fetch-image.py info "File:..." [...]
fetch:   python3 tools/fetch-image.py fetch "File:..." out-name.jpg   (downloads 1600px thumb into images/, recompresses q80)
"""
import json, re, subprocess, sys, time, urllib.parse, urllib.request, os, tempfile

UA = {"User-Agent": "MythosImageFetcher/1.0 (personal study site)"}
from pathlib import Path
REPO = str(Path(__file__).resolve().parent.parent)
API = "https://commons.wikimedia.org/w/api.php?"

def req(url, raw=False):
    for attempt in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                data = r.read()
                return data if raw else json.loads(data)
        except Exception:
            time.sleep(2 + attempt * 3)
    raise SystemExit(f"failed: {url}")

def search(q):
    d = req(API + "action=query&list=search&srnamespace=6&srlimit=6&format=json&srsearch=" + urllib.parse.quote(q))
    print("==", q)
    for r in d["query"]["search"]:
        print("  ", r["title"])

def info(t):
    d = req(API + "action=query&prop=imageinfo&iiprop=url|size|extmetadata&format=json&titles=" + urllib.parse.quote(t))
    p = list(d["query"]["pages"].values())[0]
    if "imageinfo" not in p:
        print("MISSING", t); return
    i = p["imageinfo"][0]; m = i["extmetadata"]
    s = lambda k: re.sub(r"\s+", " ", re.sub("<[^>]+>", "", m.get(k, {}).get("value", ""))).strip()
    print(p["title"], f'{i["width"]}x{i["height"]}', "|", m.get("LicenseShortName", {}).get("value"), "|", s("Artist")[:50], "|", s("DateTimeOriginal")[:30], "|", s("ImageDescription")[:200])

def fetch(t, name):
    d = req(API + "action=query&prop=imageinfo&iiprop=url|size&iiurlwidth=1600&format=json&titles=" + urllib.parse.quote(t))
    i = list(d["query"]["pages"].values())[0]["imageinfo"][0]
    url = i.get("thumburl") if i["width"] > 1600 else i["url"]
    data = req(url, raw=True)
    tmpdir = tempfile.mkdtemp()
    tmp = os.path.join(tmpdir, "src")
    open(tmp, "wb").write(data)
    out = os.path.join(REPO, "images", name)
    src = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", tmp], capture_output=True, text=True).stdout.split()
    resize = ["-Z", "1600"] if max(int(src[-3]), int(src[-1])) > 1600 else []
    subprocess.run(["sips", *resize, "-s", "format", "jpeg", "-s", "formatOptions", "80", tmp, "--out", out], check=True, capture_output=True)
    dims = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", out], capture_output=True, text=True).stdout.split()
    print(name, os.path.getsize(out), "bytes", dims[-3], dims[-1])

cmd = sys.argv[1]
if cmd == "search":
    for q in sys.argv[2:]: search(q); time.sleep(1)
elif cmd == "info":
    for t in sys.argv[2:]: info(t); time.sleep(1)
elif cmd == "fetch":
    args = sys.argv[2:]
    for t, n in zip(args[::2], args[1::2]): fetch(t, n); time.sleep(1)
