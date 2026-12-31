#!/usr/bin/env python3
"""6 Abend-Storys 05.01. bis 10.01.2027, 19:30 (Test A/B/C, Entscheidung Person 18.12.). Braucht fertige cover.jpg der Reels.
Aufruf (im Repo-Ordner): python3 tools/story_kw01.py"""
import json, pathlib, subprocess, sys
R = pathlib.Path(__file__).resolve().parent.parent
# Immer ein Reel, das um 19:30 schon online ist; Varianten fest im Wechsel
S = [("2027-01-05-eltern-fragen-kind-isst-nicht-teil-2", "B"), ("2027-01-06-5-minuten-idee-montessori-zu-hause", "C"),
     ("2027-01-07-wiki-wort-wackelzahnpubertaet", "A"), ("2027-01-08-alltags-tipp-geschwisterstreit", "B"),
     ("2027-01-09-musik-idee-kopf-schulter-knie-und-fuss", "C"), ("2027-01-10-mythos-jungen-weinen-nicht", "A")]
for reel, v in S:
    utc = f"{reel[:10]}T18:30:00+00:00"
    assert json.loads((R / "posts" / reel / "post.json").read_text())["publish_at"] < utc, reel
    thema = reel[11:]
    for p in ("wiki-wort-", "eltern-fragen-", "alltags-tipp-", "musik-idee-", "5-minuten-idee-", "mythos-"): thema = thema.removeprefix(p)
    d = R / "posts" / f"{reel[:10]}-story-{thema}"; d.mkdir(exist_ok=True)
    subprocess.run([sys.executable, str(R / "tools/abend_story/story.py"), str(R / "posts" / reel), v, str(d / "story.jpg")], check=True)
    (d / "post.json").write_text(json.dumps({"type": "story", "publish_at": utc, "platforms": ["instagram", "facebook"], "images": [{"file": "story.jpg"}],
        "story_variante": v, "reel": reel, "approved": False}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
