#!/usr/bin/env python3
"""Karussells 07.01. und 09.01.2027 (Test seit 28.12., Person 18.12.): die beiden besten Videos zum Nachlesen, zusätzlich zu den Reels.
Seite 1 = Kinder-Cover, letzte Seite = Speichern. Instagram/Facebook automatisch; TikTok-Bilder (1080x1920) und LinkedIn-PDF für die Person.
Aufruf (im Repo-Ordner): python3 tools/karussell_kw01.py <paket-ordner>"""
import json, os, pathlib, shutil, subprocess, sys, tempfile
from PIL import Image
R = pathlib.Path(__file__).resolve().parent.parent
Z = pathlib.Path(sys.argv[1]) / "karussells"
ENV = {**os.environ, "NODE_PATH": subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()}
KI = "ℹ️ Mit KI-Unterstützung erstellt."
K = {
 "2027-01-07-eltern-fragen-kind-isst-nicht-karussell": dict(
  utc="2027-01-07T08:00:00+00:00", acc="#72B52B", cover="Will dein Kind nichts ESSEN?", titel="Kind isst nicht: 5 Tipps zum Nachlesen",
  items=[["Etwas Bekanntes dazustellen", "Brot, Gurke oder Nudeln: Ein Teil auf dem Tisch ist immer vertraut. So findet dein Kind etwas."],
         ["Kleine Portionen auftun", "Ein Löffel reicht für den Anfang. Nachnehmen ist leichter, als einen vollen Teller zu schaffen."],
         ["Ohne Probierzwang essen", "Riechen, anschauen oder anfassen zählt auch. Du bietest an, dein Kind entscheidet."],
         ["Pausen vom Tisch erlauben", "Zehn Minuten sitzen sind für kleine Kinder oft schon lang. Vereinbart, wann es aufstehen darf."],
         ["Auf die ganze Woche schauen", "Ein Tag mit wenig Hunger ist oft normal. Nimmt dein Kind ab, frag in der Kinderarztpraxis nach."]],
  cta="Was isst dein Kind zurzeit gar nicht?",
  caption=f"""Kind isst nicht: 5 Tipps zum Nachlesen 👇

Der Teller bleibt voll, und am Tisch wird die Stimmung schlechter. Etwas Bekanntes dazu, kleine Portionen und kein Probierzwang nehmen vielen Familien den Druck. Ein Tag mit wenig Hunger ist bei Kindern oft normal. Nimmt dein Kind ab oder isst es über längere Zeit kaum etwas, frag in der Kinderarztpraxis nach.

💬 Was isst dein Kind zurzeit gar nicht? Schreib es in die Kommentare.
📌 Speichern für das nächste Abendessen.
➡️ Schick es an Eltern, die das kennen.

{KI}

#kindisstnicht #kleinkind #familienessen #elternsein #kita""",
  fc="Ein Satz, der am Tisch oft hilft: „Du musst nichts probieren, es steht einfach hier.“ 🥦👇"),
 "2027-01-09-eltern-fragen-oma-umarmen-karussell": dict(
  utc="2027-01-09T11:00:00+00:00", acc="#00A3C4", cover="Muss dein Kind alle UMARMEN?", titel="Kind will nicht umarmen: 5 Tipps zum Nachlesen",
  items=[["Eine andere Begrüßung anbieten", "Winken, abklatschen oder ein Faustgruß. Dein Kind sucht aus, was ihm gerade passt."],
         ["Vorher mit Oma und Opa reden", "Ein kurzer Satz am Telefon reicht: „Unser Kind entscheidet zurzeit selbst, wen es drückt.“"],
         ["Nicht überreden", "Auch „Oma ist sonst traurig“ macht Druck. Ein freundliches Hallo genügt."],
         ["Zeit zum Ankommen geben", "Viele Kinder tauen nach einer Weile auf. Dann kommt die Umarmung manchmal von allein."],
         ["Ein Nein ernst nehmen", "So lernt dein Kind: Mein Körper gehört mir. Das gilt auch beim Kitzeln und Toben."]],
  cta="Wie begrüßt dein Kind Oma und Opa?",
  caption=f"""Kind will nicht umarmen: 5 Tipps zum Nachlesen 👇

Die Arme von Oma sind offen, und dein Kind versteckt sich hinter deinem Bein. Nähe darf freiwillig sein. Biete Winken oder Abklatschen an und sprich vorher kurz mit den Großeltern. So lernt dein Kind: Mein Körper gehört mir.

💬 Wie begrüßt dein Kind Oma und Opa? Schreib es in die Kommentare.
📌 Speichern für den nächsten Besuch.
➡️ Schick es an Eltern und Großeltern.

{KI}

#kindgrenzen #großeltern #kleinkind #elternsein #kita""",
  fc="Lustige Begrüßungen zum Aussuchen: Ellenbogen an Ellenbogen, Fußgruß oder ein Geheimzeichen nur für Oma. 👋👇"),
}


def node(*a, **e):
    subprocess.run(["node", *map(str, a)], check=True, env={**ENV, **e})


def wischen(bild):
    """„Wischen →“ oben rechts auf Seite 1, neben dem Logo (verdeckt das Kind nicht)."""
    w, h = Image.open(bild).size
    font = (R / "tools/outfit.woff2")
    with tempfile.TemporaryDirectory() as t:
        t = pathlib.Path(t); shutil.copy(font, t); shutil.copy(bild, t / "b.jpg")
        (t / "s.html").write_text(f"""<style>@font-face{{font-family:O;src:url(outfit.woff2)}}*{{margin:0}}body{{width:{w}px;height:{h}px;position:relative;font-family:O}}img{{display:block}}
p{{position:absolute;right:40px;top:{80 if h < 1500 else 290}px;background:#fff;color:#1B2550;font-size:38px;font-weight:700;padding:14px 28px;border-radius:60px}}</style><img src=b.jpg><p>Wischen →</p>""")
        (t / "s.js").write_text(f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{w},height:{h}}}}});await p.goto('file://{t}/s.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{bild}',type:'jpeg',quality:92}});await b.close()}})()")
        node(t / "s.js")


for pid, k in K.items():
    d = R / "posts" / pid; d.mkdir(parents=True, exist_ok=True)
    assert len(k["items"]) + 2 <= 8 and not any(c in json.dumps(k, ensure_ascii=False) for c in "–—")
    spec = {"type": "carousel", "publish_at": k["utc"], "accent": k["acc"], "cover_text": k["cover"],
            "design": {"series": "Zum Nachlesen", "topic": "", "title": k["cover"], "badge": "", "items": k["items"], "cta": k["cta"], "share": "Und schick es deiner Kollegin."}}
    (d / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    name = f"{pid[8:10]}-{pid[5:7]}_{pid[11:].replace('alltags-tipp-', '').replace('eltern-fragen-', '')}"
    out = Z / name; (out / "tiktok-bilder").mkdir(parents=True, exist_ok=True)
    # TikTok 9:16
    node(R / "tools/render.js", d, CAR_H="1920"); node(R / "tools/kind_cover/szene.js", R / "tools/kind_cover/szenen_kw01.js", d, pid)
    q = d / (pid + ".jpg"); c = Image.open(q).convert("RGB"); q.unlink()
    c.save(d / "slide-01.jpg", quality=92); wischen(d / "slide-01.jpg")
    for s in sorted(d.glob("slide-*.jpg")): shutil.copy(s, out / "tiktok-bilder" / s.name)
    # Instagram/Facebook/LinkedIn 4:5
    node(R / "tools/render.js", d)
    q = c.crop((0, 240, 1080, 1840)); q = q.resize((911, 1350))  # ganze Szene samt Teddy zeigen, nicht abschneiden (Wächter 22.12.)
    b = Image.new("RGB", (1080, 1350), c.getpixel((5, 5))); b.paste(q, (84, 0)); b.save(d / "slide-01.jpg", quality=92); wischen(d / "slide-01.jpg")
    S = sorted(d.glob("slide-*.jpg"))
    ims = [Image.open(s).convert("RGB") for s in S]
    ims[0].save(out / f"{name}_linkedin.pdf", save_all=True, append_images=ims[1:], resolution=150)
    alts = [f"Titelbild mit gezeichneter Szene: {k['cover']}"] + [f"{a}: {b}" for a, b in k["items"]] + [f"Abschluss: {k['cta']} Speichern und teilen."]
    post = {"type": "carousel", "publish_at": k["utc"], "caption": k["caption"], "caption_facebook": k["caption"].replace(f"\n\n{KI}", f"\n👉 Folg der Seite für täglich neues Kita-Wissen\n\n{KI}"),
            "first_comment": k["fc"], "platforms": ["instagram", "facebook"], "images": [{"file": s.name, "alt": a} for s, a in zip(S, alts)], "approved": False}
    (d / "post.json").write_text(json.dumps(post, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(name, len(S), "Seiten")
