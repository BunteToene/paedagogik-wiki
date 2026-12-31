#!/usr/bin/env python3
"""Paket-Ordner fürs Paket 05.01. bis 10.01.2027 aus posts/ und tools/woche_kw01.py.
Je Video genau 1 Video + 1 Vorschaubild (Kinder-Cover, zugleich YouTube-, TikTok- und LinkedIn-Coverbild; Person 14./16.12.).
Nimmt cover.jpg aus dem Post-Ordner (Szenen-Cover; build.py überschreibt es mit einem Videobild, danach zurückkopieren).
Aufruf (im Repo-Ordner): python3 tools/paket_kw01.py <zielordner>"""
import importlib.util, json, pathlib, shutil, subprocess, sys, tempfile, datetime as dt
from PIL import Image
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

ROOT = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("w", ROOT / "tools" / "woche_kw01.py")
w = importlib.util.module_from_spec(spec); spec.loader.exec_module(w)
Z = pathlib.Path(sys.argv[1]); (Z / "vorschaubilder").mkdir(parents=True, exist_ok=True); (Z / "texte").mkdir(exist_ok=True); (Z / "youtube-shorts-titelbild").mkdir(exist_ok=True)
TAGE = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]

# 1) Szenen-Cover (Person 22.12.2026) liegen fertig als cover.jpg in den Post-Ordnern: nie neu als Porträt rendern
for k in w.P:
    assert Image.open(ROOT / "posts" / k / "cover.jpg").size == (1080, 1920), k


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True).stdout)


rows, covers = [], []
for nr, (pid, v) in enumerate(w.P.items(), 1):
    d = dt.date.fromisoformat(pid[:10]); tag = TAGE[d.weekday()]
    thema = pid[11:]
    for pre in ("5-minuten-idee-", "wiki-wort-", "eltern-fragen-", "alltags-tipp-", "musik-idee-", "mythos-"):
        thema = thema.removeprefix(pre)
    if pid.split("-")[3] == "mythos": thema = "mythos-" + thema
    name = f"{d.day:02d}-{d.month:02d}_{tag}_{v['uhrzeit'].replace(':', '')}_{thema}"
    src = ROOT / "posts" / pid
    shutil.copy2(src / "video.mp4", Z / f"{name}.mp4")
    shutil.copy2(src / "cover.jpg", Z / "vorschaubilder" / f"{name}.jpg")
    shutil.copy2(src / "cover.jpg", Z / "youtube-shorts-titelbild" / f"{name}.jpg")
    covers.append(src / "cover.jpg")
    p = json.loads((src / "post.json").read_text())
    yt, li = p["youtube"], v["linkedin"]
    rows.append([nr, tag, f"{d:%d.%m.%Y}", v["uhrzeit"], v["uhrzeit"], v["uhrzeit"], v["linkedin_zeit"], f"{name}.mp4",
                 f"vorschaubilder/{name}.jpg", round(dur(src / "video.mp4"), 1), v["suchwort"], yt["title"], yt["description"],
                 ", ".join(yt["tags"]), p["first_comment"], v["tiktok"], li["titel"], li["text"], li["kommentar"]])
    # Kopierblöcke je Video als Textdatei (für den Einzel-Versand nach der Freigabe)
    (Z / "texte" / f"{name}.txt").write_text(
        f"Planzeiten: Instagram/Facebook/YouTube automatisch {v['uhrzeit']} (YouTube NICHT selbst hochladen) · TikTok {v['uhrzeit']} · LinkedIn {v['linkedin_zeit']}\n\n"
        f"=== TikTok-Beschreibung ===\n{v['tiktok']}\n\n"
        f"=== LinkedIn-Titel ===\n{li['titel']}\n\n=== LinkedIn-Text ===\n{li['text']}\n\n=== LinkedIn-Erstkommentar ===\n{li['kommentar']}\n", encoding="utf-8")

wb = Workbook(); ws = wb.active; ws.title = "Videos"
head = ["Nr", "Tag", "Datum", "Instagram/Facebook (automatisch)", "YouTube (automatisch)", "TikTok", "LinkedIn", "Datei", "Vorschaubild (alle Plattformen)",
        "Länge (s)", "Suchwort", "YouTube-Titel", "YouTube-Beschreibung", "YouTube-Tags", "YouTube-Kommentar (automatisch, Anpinnen optional)", "TikTok-Text",
        "LinkedIn-Videotitel", "LinkedIn-Text", "LinkedIn-Erstkommentar"]
ws.append(head)
for r in rows: ws.append(r)
widths = [5, 5, 11, 14, 9, 9, 9, 44, 44, 9, 24, 45, 60, 40, 45, 50, 40, 60, 45]
from openpyxl.utils import get_column_letter
for i, wd in enumerate(widths): ws.column_dimensions[get_column_letter(i + 1)].width = wd
for c in ws[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1B2550"); c.alignment = Alignment(wrap_text=True)
for row in ws.iter_rows(min_row=2):
    for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")
ws.freeze_panes = "A2"
h = wb.create_sheet("Hinweise")
for line in ["Instagram, Facebook und YouTube posten automatisch nach der Freigabe (nur Reels/Shorts). YouTube bitte NICHT selbst hochladen, sonst gibt es doppelte Videos. Den Kommentar kannst du in YouTube Studio anpinnen.",
             "TikTok und LinkedIn: je Video dieselbe Datei und dasselbe Vorschaubild hochladen (Vorschaubild = LinkedIn-Coverbild).",
             "Uhrzeiten je Wochentag wie 21. bis 27.12., diesmal ohne bundesweite Feiertage (06.01. nur in drei Bundesländern): Di/Do 13:00 und 20:00, Mi/Fr 12:00 und 18:00, Sa 9:00 und 20:00, So 9:00 und 18:00. LinkedIn fest 8:30 und 16:30. Entscheidung über die Uhrzeiten am 11.01.",
             "Di 05.01. 13:00 ist „Teil 2“ zu „Kind isst nicht“, dem stärksten YouTube-Video der Woche 21. bis 27.12.",
             "2 Karussells zusätzlich (Test bis 24.01.): Do 07.01. 9:00 Kind isst nicht und Sa 09.01. 12:00 Kind will nicht umarmen. Instagram und Facebook automatisch. TikTok-Bilder und LinkedIn-PDF liegen im Ordner karussells, Texte im Blatt Karussells.",
             "Abend-Story jeden Tag 19:30 auf Instagram und Facebook automatisch. Ideen mit Sticker: texte/stories-mit-sticker-05-01-bis-10-01.md (freiwillig).",
             "TikTok (am Computer) und LinkedIn haben eine eigene Planen-Funktion. So kannst du mehrere Tage auf einmal vorbereiten.",
             "TikTok: Musik „Spring In My Step“ ist im Video, Schalter „KI-generierter Inhalt“ an."]:
    h.append([line])
h.column_dimensions["A"].width = 130
kb = wb.create_sheet("Karussells")
kb.append(["Datum", "Instagram/Facebook (automatisch)", "TikTok-Fotos (selbst)", "LinkedIn-PDF (selbst)", "Ordner", "Titel (TikTok/LinkedIn)", "TikTok- und LinkedIn-Text", "Erstkommentar"])
for pid, zeit in (("2027-01-07-eltern-fragen-kind-isst-nicht-karussell", "9:00"), ("2027-01-09-eltern-fragen-oma-umarmen-karussell", "12:00")):
    p = json.loads((ROOT / "posts" / pid / "post.json").read_text()); o = next((Z / "karussells").glob(f"{pid[8:10]}-*")).name
    titel, kom = p["caption"].split("\n")[0].replace(" 👇", ""), p["first_comment"]
    kb.append([f"{pid[8:10]}.{pid[5:7]}.{pid[:4]}", zeit, "15:00", "12:00", f"karussells/{o}", titel, p["caption"], kom])
    (Z / "karussells" / o / "text.txt").write_text(f"Planzeiten: Instagram/Facebook automatisch {zeit} · LinkedIn-PDF 12:00 · TikTok-Fotos 15:00\n\n=== Titel ===\n{titel}\n\n=== Text für TikTok und LinkedIn ===\n{p['caption']}\n\n=== Erstkommentar ===\n{kom}\n", encoding="utf-8")
for i, wd in enumerate([11, 16, 14, 14, 42, 44, 70, 45]): kb.column_dimensions[get_column_letter(i + 1)].width = wd
for row in kb.iter_rows():
    for c in row: c.alignment = Alignment(wrap_text=True, vertical="top"); c.font = Font(bold=c.row == 1)
wb.save(Z / "wochenpaket-5-bis-10-januar.xlsx")

tw, th = 270, 480
sheet = Image.new("RGB", (tw * 6, th * 2), "white")
for i, t in enumerate(covers):
    sheet.paste(Image.open(t).convert("RGB").resize((tw, th)), ((i // 2) * tw, (i % 2) * th))
sheet.save(Z / "vorschau-alle-posts.jpg", quality=88)
print(len(rows), "Videos ->", Z)

# 2) Kopiervorlage TikTok und LinkedIn in Reihenfolge der Tage, danach Downloads
B = lambda t: f"```text\n{t}\n```\n"
out, letzter = ["# TikTok und LinkedIn, 05.01. bis 10.01.\nInstagram, Facebook und YouTube laufen automatisch. Hier steht nur, was du selbst einplanst, in der Reihenfolge der Tage. Die Datei heißt immer wie die Überschrift.\n"], None
kar = {pid[8:10]: pid for pid in ("2027-01-07-eltern-fragen-kind-isst-nicht-karussell", "2027-01-09-eltern-fragen-oma-umarmen-karussell")}
def karussell(tag):
    pid = kar.pop(tag, None)
    if not pid: return
    p = json.loads((ROOT / "posts" / pid / "post.json").read_text()); o = next((Z / "karussells").glob(f"{pid[8:10]}-*")).name
    out.append(f"## Karussell karussells/{o}\n**Einplanen: LinkedIn-PDF 12:00 · TikTok-Fotos 15:00**\n\n**Titel**\n" + B(p["caption"].split("\n")[0].replace(" 👇", "")) + "\n**Text für TikTok und LinkedIn**\n" + B(p["caption"]) + "\n**Erstkommentar**\n" + B(p["first_comment"]))
for r in rows:
    if r[2] != letzter:
        if letzter: karussell(letzter[:2])
        out.append(f"# {r[1]} {r[2][:6]}\n"); letzter = r[2]
    out.append(f"## {r[7]}\n**Einplanen: TikTok {r[5]} · LinkedIn {r[6]}**\n\n**TikTok-Beschreibung**\n{B(r[15])}\n**LinkedIn-Titel**\n{B(r[16])}\n**LinkedIn-Text**\n{B(r[17])}\n**LinkedIn-Erstkommentar**\n{B(r[18])}")
karussell(letzter[:2])
(Z / "texte" / "tiktok-linkedin-05-01-bis-10-01.md").write_text("\n".join(out), encoding="utf-8")
import zipfile
(Z / "download").mkdir(exist_ok=True)
def packen(name, dateien, basis):
    with zipfile.ZipFile(Z / "download" / name, "w", zipfile.ZIP_STORED) as z:
        for f in sorted(dateien): z.write(f, f.relative_to(basis))
packen("videos-05-01-bis-10-01.zip", Z.glob("*.mp4"), Z)
packen("shorts-titelbilder-05-01-bis-10-01.zip", (Z / "youtube-shorts-titelbild").glob("*.jpg"), Z / "youtube-shorts-titelbild")
for o in (Z / "karussells").iterdir(): packen(o.name + ".zip", [f for f in o.rglob("*") if f.is_file()], o)
print("Kopiervorlage und Downloads fertig")
