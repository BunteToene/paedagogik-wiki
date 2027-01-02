"""Nur lesen: lädt die auf YouTube hinterlegten Vorschaubilder der eigenen Shorts (auch der privaten, geplanten)
nach out/ und nennt Größe und Abweichung vom Cover. Ändert nichts.
python scripts/yt_bilder_ansehen.py <ab-datum JJJJ-MM-TT>   (Aufruf über .github/workflows/yt_bilder_ansehen.yml)"""
import io
import json
import os
import pathlib
import sys

import requests
from PIL import Image, ImageChops, ImageStat

sys.path.insert(0, os.path.dirname(__file__))
from yt_stats import API, get, token  # noqa: E402

POSTS = pathlib.Path(__file__).resolve().parent.parent / "posts"
OUT = pathlib.Path("out")


def mitte(im):
    """Inhalt auf 9:16 in der Mitte zuschneiden, damit breite und hochkante Bilder vergleichbar sind."""
    w, h = im.size
    b = min(w, round(h * 9 / 16))
    return im.crop(((w - b) // 2, 0, (w + b) // 2, h)).convert("RGB").resize((90, 160))


def main(ab):
    OUT.mkdir(exist_ok=True)
    auth = {"Authorization": f"Bearer {token()}"}
    ids = {}
    for pj in sorted(POSTS.glob("*/post.json")):
        v = json.loads(pj.read_text(encoding="utf-8")).get("status", {}).get("youtube", {}).get("video_id")
        if v and pj.parent.name[:10] >= ab:
            ids[v] = pj.parent.name
    d, err = get(f"{API}/videos", auth, part="snippet,status", id=",".join(list(ids)[:50]))
    if err:
        sys.exit(f"Fehler: {err}")
    for it in d.get("items", []):
        name, v = ids[it["id"]], it["id"]
        cover = mitte(Image.open(POSTS / name / "cover.jpg"))
        urls = {k: t["url"] for k, t in it["snippet"].get("thumbnails", {}).items()}
        basis = (urls.get("high") or urls.get("default") or "").rsplit("/", 1)[0]
        if basis:
            urls["oar2"] = basis + "/oar2.jpg"
        print(f"{name} | {v} | {it['status'].get('privacyStatus')}")
        for k, u in urls.items():
            r = requests.get(u, timeout=30)
            if r.status_code != 200:
                print(f"   {k}: HTTP {r.status_code}")
                continue
            im = Image.open(io.BytesIO(r.content))
            diff = sum(ImageStat.Stat(ImageChops.difference(cover, mitte(im))).mean) / 3
            print(f"   {k}: {im.size[0]}x{im.size[1]}, Abweichung vom Cover {diff:.0f}")
            (OUT / f"{name}_{k}.jpg").write_bytes(r.content)


if __name__ == "__main__":
    main(sys.argv[1])
