#!/usr/bin/env python3
"""Wochenpaket Di 05.01. bis So 10.01.2027 (12 Reels, geklonte Stimme, Szenen-Cover, 2 Karussells, 6 Abend-Storys). Mo 04.01. kam schon mit dem Paket davor.
Länge 22 bis 25 s, Sprechtext in woche_kw01_say.json: jeder Satz mit Punkt fällt am Ende, Ankündigungen mit „:“ haben mindestens 4 Wörter,
letzter Satz „Folg uns für mehr Kitawissen.“ Cover: tools/kind_cover/szenen_kw01.js.
Aufruf (im Repo-Ordner): python3 tools/woche_kw01.py   -> posts/<id>/spec.json + post.json (approved: false)"""
import json, pathlib
KI = "ℹ️ Mit KI-Unterstützung erstellt."
# YouTube-Hinweis: Fassung der Person vom 18.12.2026
HIN = "Hinweis: Allgemeine Infos, ersetzt keine individuelle Beratung.\nDie Stimme in den Videos basiert auf der echten Stimme unserer Kita-Leitung und wird mit KI erzeugt. Die Texte entstehen mit KI-Unterstützung, unser pädagogisches Team prüft und gibt sie frei."
FOLG_FB = "👉 Folg der Seite für täglich neues Kita-Wissen"
FOLG = "Folg uns für mehr Kita-Wissen!"
FOLG_SAY = "Folg uns für mehr Kitawissen."
LI_ZEIT = {1: "08:30", 2: "16:30"}  # LinkedIn fest (Person 16.12.)
WOCHE = "2027-01-05"  # erster Tag dieses Pakets
R = pathlib.Path(__file__).resolve().parent.parent / "posts"
SER = [("wiki-wort", "Wiki-Wort"), ("eltern-fragen", "Eltern fragen"), ("5-minuten-idee", "5-Minuten-Idee"),
       ("alltags-tipp", "Alltags-Tipp"), ("musik-idee", "Musik-Idee"), ("freitagsfrage", "Freitagsfrage"), ("mythos", "Mythos oder Fakt")]


def cap(z1, nutzen, frage, speichern, schick, tags, folg=False):
    f = "\n👉 Folg uns für mehr Kita-Wissen" if folg else ""
    return f"{z1} 👇\n\n{nutzen}\n\n💬 {frage}\n📌 {speichern}\n➡️ {schick}{f}\n\n{KI}\n\n{tags}"


def yt(title, text, frage, tags, extra):
    return {"title": title, "description": f"{text}\n\n{frage}\n\n{HIN}\n\n{tags} #pädagogik #erzieher #shorts", "tags": extra}


def utc(datum, zeit):
    h, m = map(int, zeit.split(":")); return f"{datum}T{h-1:02d}:{m:02d}:00+00:00"  # Winter: Berlin minus 1 h


def li(titel, z1, absaetze, frage, tags, kommentar):
    text = z1 + "\n\n" + "\n\n".join(absaetze) + f"\n\n{frage}\n\nMit KI-Unterstützung erstellt.\n\n{tags}"
    return {"titel": titel, "text": text, "kommentar": kommentar}


def mel(say):  # Satzmelodie je Zeile (Person 16.12.): mehrere Sätze einer Zeile gehören zusammen und werden verbunden gesprochen
    return ["verbunden" if sum(s.count(c) for c in ".:?") > 1 else "einzeln" for s in say]


def serie(pid, earlier):
    slug = pid[11:]
    for pre, name in SER:
        if slug.startswith(pre):
            topics = {d.name[11:].removesuffix("-karussell").removesuffix("-reel") for d in R.iterdir()
                      if d.is_dir() and d.name[11:].startswith(pre) and d.name[:10] < WOCHE}
            n = len(topics) + sum(1 for e in earlier if e[11:].startswith(pre)) + 1
            return f"{name} · Folge {n}" if name in ("Mythos oder Fakt", "Eltern fragen") else f"{name} Nr. {n}"


P = {}
SKIN = {"hell": ("#F4C9A8", "#E3AE8C"), "mittel": ("#D9A274", "#BF8659"), "braun": ("#B57A50", "#9A623C"), "dunkel": ("#8D5A3B", "#744629")}


def kid(style, hair, haut, mood, pyjama=False, top="#F2B84B", top2="#E39E2E"):
    s, sh = SKIN[haut]
    return {"style": style, "hair": hair, "skin": s, "skinSh": sh, "mood": mood, "teddy": True, "pyjama": pyjama, "top": top, "top2": top2}


def reel(pid, datum, zeit, slot, acc, v2, cover, kd, caption, fc, ytd, tt, hv, linkedin, suchwort, teil2=False):
    v2 = {"hookstyle": "punch", **v2}
    v2["bar"][1] = serie(pid, list(P))
    v2["melodie"] = mel(v2["say"])
    scenes = [v2["hook"]] + [[it[1], it[0]] for it in v2["items"]] + [v2["end"]]
    P[pid] = dict(type="reel", publish_at=utc(datum, zeit), uhrzeit=zeit, slot=slot, linkedin_zeit=LI_ZEIT[slot], accent=acc,
                  suchwort=suchwort, teil2=teil2, hook_varianten=hv, cover_text=cover, kid=kd,
                  design={"series": v2["bar"][1].split(" ·")[0].split(" Nr.")[0], "scenes": scenes}, caption=caption,
                  first_comment=fc, youtube=ytd, tiktok=tt, v2=v2, linkedin=linkedin)




SAY = json.loads((pathlib.Path(__file__).with_name("woche_kw01_say.json")).read_text(encoding="utf-8"))
SUF = " #shorts #eltern #kita"  # Person 22.12.
FOLG_END = "Folg uns für mehr Kita-Wissen."
TIMES = {}


def r(pid, zeit, slot, acc, such, hook, bar, promise, items, why, endq, keys, cover, kd, z1, nutzen, frage, speichern, schick, tags, fc,
      yt_titel, yt_text, yttags, tt, hv, lit, story=None, teil2=False):
    datum = pid[:10]
    v2 = dict(hook=hook, bar=[bar, ""], promise=promise, items=items, why=why, end=[endq, FOLG_END], say=SAY[pid] + [FOLG_SAY], keys=[None, *keys, None])
    if story: v2["story"] = story
    reel(pid, datum, zeit, slot, acc, v2, cover, kd, cap(z1, nutzen, frage, speichern, schick, tags), fc,
         yt(yt_titel + SUF, yt_text, frage, " ".join(tags.split()[:3]), yttags + ["Elternsein"]), f"{tt} {tags}", hv, li(*lit), such, teil2)



# ================= Di 05.01. Eltern fragen
r("2027-01-05-eltern-fragen-kind-isst-nicht-teil-2", "13:00", 1, "#F6A620", "Kind isst nicht",
 ["Will dein Kind nur Nudeln essen?", "Kind isst nicht, Teil\u00a02"], "Kind isst nicht · Teil 2", ["Neues braucht<br>oft viele Anläufe.", "Drei Dinge helfen:"],
 [["Beim Kochen mithelfen lassen.", "Mithelfen"], ["Neues immer wieder anbieten.", "Anbieten"], ["Selbst mit Freude davon essen.", "Vorbild"]],
 "Viele Kinder brauchen dafür etwas Zeit.", "Was isst dein Kind immer?", ["Teil", None, "Kochen", "Neues", "Freude", "Zeit"],
 "Will dein Kind nur NUDELN essen?", None,
 "Kind isst nicht, nur Nudeln? Teil 2 für wählerische Esser",
 "Nudeln ohne Soße, jeden Tag. Viele Kleinkinder sind bei neuem Essen erst einmal vorsichtig. Bis zu 15 gute Erfahrungen kann es dauern, bis ein Kind etwas Neues mag, schreibt die AOK. Lass dein Kind beim Kochen helfen, stell Neues ohne Druck immer wieder dazu und iss selbst mit Freude davon. Nimmt dein Kind ab oder isst es kaum noch etwas, frag in der Kinderarztpraxis nach.",
 "Was isst dein Kind immer? Ein Wort reicht.", "Speichern für den nächsten Einkauf.", "Schick es an Eltern, die schon wieder Nudeln kochen.",
 "#kindisstnicht #kleinkind #familienessen #elternsein #kita",
 "Ein Löffel Neues neben den Nudeln reicht. Wer nur schauen oder riechen will, darf das auch. 🍝👇",
 "Kind isst nicht, nur Nudeln? Teil 2 mit 3 Tipps",
 "Kind isst nicht, Teil 2: Dein Kind will nur Nudeln essen?\n\nDrei Dinge helfen dabei: beim Kochen mithelfen lassen, Neues immer wieder anbieten und selbst mit Freude davon essen. Viele Kinder brauchen dafür etwas Zeit.",
 ["Kind isst nicht", "Kind isst nur Nudeln", "Wählerische Esser", "Kind probiert nichts Neues", "Eltern fragen"],
 "Kind isst nicht, Teil 2 🍝 Nur Nudeln, jeden Tag? Drei Dinge helfen. Was isst dein Kind immer?",
 ["Will dein Kind nur Nudeln essen?", "Kind isst nicht: Teil 2", "Schon wieder Nudeln ohne Soße?", "So probiert dein Kind Neues ohne Streit am Tisch", "3 Tipps für wählerische Kinder"],
 ("Kind isst nicht (Teil 2): Wenn nur Nudeln gehen", "Kind isst nicht, Teil 2: Was hilft, wenn nur noch Nudeln auf den Teller dürfen?",
  ["Viele Kleinkinder lehnen Unbekanntes erst einmal ab. Laut AOK können bis zu 15 positive Erfahrungen nötig sein, bis ein neues Lebensmittel angenommen wird.",
   "Zu Hause und in der Kita hilft: Kinder schneiden, rühren und auftun lassen, Neues in kleinen Mengen wieder anbieten und selbst mitessen.",
   "Druck und Belohnung mit Nachtisch machen das Essen eher zum Streitthema. Wenn ein Kind abnimmt oder kaum noch isst, gehört das in die Kinderarztpraxis."],
  "Wie geht ihr am Mittagstisch mit „Das mag ich nicht“ um?", "#Kita #Mittagessen #Elternarbeit #FrühkindlicheBildung",
  "Quelle: AOK-Magazin, „Picky Eater sind unter Kindern weit verbreitet“. Teil 1 zum Festessen findet ihr auf unserer Seite."), teil2=True,
 story=dict(frage="Gab es bei euch heute Nudeln?", ja="Ja, schon wieder", nein="Nein, heute nicht"))

r("2027-01-05-eltern-fragen-kind-haut", "20:00", 2, "#D81F4C", "Kind haut",
 ["Haut dein Kind andere Kinder?", "Das steckt oft dahinter."], "Kind haut andere Kinder", ["Kleine Kinder können<br>es oft noch nicht sagen.", "Drei Dinge helfen:"],
 [["Sofort ruhig dazwischengehen.", "Stoppen"], ["Kurz sagen: „Hauen tut weh.“", "Klar"], ["Später zusammen Worte üben.", "Üben"]],
 "Dein Kind muss das erst noch lernen.", "Wobei haut dein Kind am ehesten?", ["häufig", None, "ruhig", "wehtut", "Worte", "lernen"],
 "Haut dein Kind ANDERE Kinder?", None,
 "Kind haut andere Kinder: Was du jetzt tun kannst",
 "Auf dem Spielplatz, in der Kita, beim Geschwisterkind: Eben war noch alles gut, dann haut dein Kind. Bei Kleinkindern kommt das häufig vor, weil ihnen im Streit oft die Worte fehlen. Geh sofort ruhig dazwischen, sag kurz „Hauen tut weh“ und tröste zuerst das andere Kind. Später, wenn alle ruhig sind, übt ihr einen Satz wie „Stopp, das ist meins“.",
 "Wobei haut dein Kind am ehesten? Ein Wort reicht.", "Speichern für den nächsten Spielplatzbesuch.", "Schick es an Eltern, denen das gerade unangenehm ist.",
 "#kindhaut #kleinkind #gefühle #elternsein #kita",
 "Ein Satz zum Üben: „Stopp, das ist meins.“ Mit zwei Kuscheltieren nachgespielt, macht das vielen Kindern sogar Spaß. 🧸👇",
 "Kind haut andere Kinder? Das kannst du jetzt tun",
 "Kind haut andere Kinder? Oft fehlen ihm die Worte. Das kommt bei Kleinkindern häufig vor.\n\nDrei Dinge helfen dabei: sofort ruhig dazwischengehen, kurz sagen, dass Hauen wehtut, und später zusammen Worte üben. Dein Kind muss das erst noch lernen.",
 ["Kind haut", "Kind haut andere Kinder", "Kleinkind schlägt", "Kind haut in der Kita", "Eltern fragen"],
 "Kind haut andere Kinder? Oft fehlen ihm die Worte. Drei Dinge helfen 🧸 Wobei haut dein Kind am ehesten?",
 ["Haut dein Kind andere Kinder?", "Dein Kind haut? Ihm fehlen oft die Worte", "3 Dinge, wenn dein Kind haut", "Schimpfen allein hilft beim Hauen selten", "So lernt dein Kind Stopp zu sagen"],
 ("Kind haut: Was in der Situation hilft", "Kind haut: Hinter dem Schlag steckt bei Kleinkindern oft fehlende Sprache.",
  ["Im Streit um ein Auto sind Zweijährige schneller mit der Hand als mit einem Satz. Das ist anstrengend für alle, kommt in dem Alter aber häufig vor.",
   "In der Situation zählt: sofort ruhig dazwischengehen, kurz und klar benennen, dass Hauen wehtut, und das verletzte Kind trösten.",
   "Das Üben kommt später. Mit Handpuppen oder Kuscheltieren lässt sich „Stopp, das ist meins“ in Ruhe durchspielen."],
  "Welchen Satz übt ihr mit den Kindern für solche Momente?", "#Kita #Krippe #Konflikte #Erzieherin",
  "Hilfreich für das Team: ein paar Tage mitschreiben, wann und wo es passiert. Oft sind es enge Garderoben oder Übergänge."))

# ================= Mi 06.01. 5-Minuten-Idee
r("2027-01-06-5-minuten-idee-montessori-zu-hause", "12:00", 1, "#00A3C4", "Montessori zu Hause",
 ["Will dein Kind alles selbst machen?", "Montessori zu Hause"], "Montessori zu Hause", ["Ihr habt alles<br>schon im Haus.", "Drei Ideen:"],
 [["Wasser in ein Glas gießen.", "Gießen"], ["Passende Socken zusammenlegen.", "Sortieren"], ["Den Tisch selbst abwischen.", "Wischen"]],
 "Jeder kleine Schritt macht dein Kind stolz.", "Was macht dein Kind schon allein?", ["selbst", None, "Wasser", "Socken", "Tisch", "stolz"],
 "Will dein Kind alles SELBST machen?", None,
 "Montessori zu Hause: 3 Ideen ganz ohne Material",
 "„Hilf mir, es selbst zu tun“: Dieser Satz wird mit Maria Montessori verbunden, und dafür braucht ihr keine teuren Holztabletts. Lass dein Kind Wasser aus einem kleinen Krug ins Glas gießen, Socken zu Paaren legen oder nach dem Essen den Tisch abwischen. Geht etwas daneben, liegt ein Tuch bereit.",
 "Was macht dein Kind schon allein? Schreib es in die Kommentare.", "Speichern für einen Nachmittag drinnen.", "Schick es an Eltern, die ständig „Alleine!“ hören.",
 "#montessorizuhause #montessori #kleinkind #elternsein #kita",
 "Ein kleiner Krug, nur halb voll, und ein Tuch daneben. So klappt das Gießen auch bei Zweijährigen oft schon gut. 💧👇",
 "Montessori zu Hause: 3 Ideen ganz ohne Material",
 "Montessori zu Hause klappt auch ganz ohne Material. Dein Kind will vieles selbst machen.\n\nDrei Ideen für fünf Minuten: Wasser in ein Glas gießen, die Socken zu Paaren legen und den Tisch selbst abwischen. Jeder kleine Schritt macht dein Kind stolz.",
 ["Montessori zu Hause", "Montessori Kleinkind", "Kind selbstständig", "Kind will alles alleine machen", "5-Minuten-Idee"],
 "Montessori zu Hause, ganz ohne Material 💧 Drei Ideen für fünf Minuten. Was macht dein Kind schon allein?",
 ["Will dein Kind alles selbst machen?", "Montessori zu Hause für 0 Euro", "3 Montessori-Ideen für fünf Minuten", "So hilft dein Kind mit, ohne Holztablett", "Alleine! Und jetzt?"],
 ("Montessori zu Hause: Übungen mit dem, was da ist", "Montessori zu Hause: Für Übungen des täglichen Lebens reicht der eigene Haushalt.",
  ["Wasser gießen, Socken sortieren, Tisch wischen. Das sind echte Aufgaben mit einem Ergebnis, das Kinder selbst sehen können.",
   "Damit es klappt, braucht es passende Größen: ein kleiner Krug, ein leichtes Glas, ein Lappen, den Kinderhände auswringen können.",
   "In der Elternberatung nimmt das vielen den Druck, spezielles Material kaufen zu müssen."],
  "Welche Aufgaben übernehmen die Kinder bei euch rund ums Mittagessen?", "#Kita #Montessori #Selbstständigkeit #Erzieherin",
  "Praxis-Tipp: Das Tuch zum Aufwischen gehört von Anfang an dazu. Dann ist Verschütten kein Drama."),
 story=dict(frage="Sagt dein Kind auch ständig „Alleine“?", ja="Ja, den ganzen Tag", nein="Nein, noch nicht"))

r("2027-01-06-5-minuten-idee-wartezimmer", "18:00", 2, "#72B52B", "Wartezimmer mit Kind",
 ["Langweilt sich dein Kind im Wartezimmer?", "3 Spiele ohne Handy"], "Im Wartezimmer mit Kind", ["Ihr braucht nur<br>eure Tasche.", "Drei Ideen:"],
 [["Ich sehe was, was du nicht siehst.", "Schauen"], ["Mit dem Finger auf den Rücken malen.", "Spüren"], ["Dinge in der Tasche ertasten.", "Tasten"]],
 "Zusammen spielen verkürzt das Warten.", "Was spielt ihr im Wartezimmer?", ["Handy", None, "sehe", "Rücken", "Tasche", "Warten"],
 "Langweilt sich dein Kind beim WARTEN?", None,
 "Wartezimmer mit Kind: 3 Spiele ohne Handy",
 "Der Termin war um zehn, jetzt ist es halb elf, und dein Kind rutscht vom Stuhl. Diese Spiele gehen leise und im Sitzen: „Ich sehe was, was du nicht siehst“, mit dem Finger etwas auf den Rücken malen und raten lassen, oder mit geschlossenen Augen ertasten, was in deiner Tasche steckt.",
 "Was spielt ihr im Wartezimmer? Schreib es in die Kommentare.", "Speichern für den nächsten Arzttermin.", "Schick es an alle, die gerade öfter im Wartezimmer sitzen.",
 "#wartezimmer #spielideen #kleinkind #elternsein #kita",
 "Beim Rückenmalen klappen für den Anfang Sonne, Kreis und Haus gut. Danach darf dein Kind auf deinen Rücken malen. ☀️👇",
 "Wartezimmer mit Kind: 3 Spiele ohne Handy",
 "Im Wartezimmer mit Kind zieht sich jede Minute. Diese Spiele gehen ohne Handy.\n\nDrei Ideen zum Ausprobieren: Ich sehe was, was du nicht siehst, mit dem Finger auf den Rücken malen und Dinge in der Tasche ertasten. Zusammen spielen verkürzt das Warten.",
 ["Wartezimmer mit Kind", "Spiele ohne Handy", "Kind beschäftigen", "Spiele für unterwegs", "5-Minuten-Idee"],
 "Wartezimmer mit Kind ☀️ Drei Spiele ohne Handy, leise und im Sitzen. Was spielt ihr beim Warten?",
 ["Langweilt sich dein Kind im Wartezimmer?", "3 Spiele ohne Handy fürs Wartezimmer", "Noch 30 Minuten warten, und jetzt?", "So wartet dein Kind ohne Bildschirm", "Alles, was ihr braucht, ist eure Tasche"],
 ("Wartezimmer mit Kind: drei leise Spiele", "Wartezimmer mit Kind: Drei Spiele, die leise sind und kein Material brauchen.",
  ["„Ich sehe was, was du nicht siehst“, Rückenmalen und eine Tast-Runde mit der eigenen Tasche. Das geht im Sitzen und stört niemanden.",
   "Dieselben Spiele passen in der Kita in Wartezeiten vor dem Mittagessen, im Bus oder an der Garderobe.",
   "Ein schöner Nebeneffekt: Kinder üben, Dinge zu beschreiben und genau hinzuspüren."],
  "Welches Spiel rettet bei euch Wartezeiten?", "#Kita #Spielideen #Sprachförderung #Erzieherin",
  "Für Elternabende oder den Aushang: Diese drei Spiele passen auf einen kleinen Zettel an der Garderobe."))

# ================= Do 07.01. Wiki-Wort
r("2027-01-07-wiki-wort-wackelzahnpubertaet", "13:00", 1, "#C94B8F", "Wackelzahnpubertät",
 ["Ist dein Kind mit sechs plötzlich so launisch?", "Wiki-Wort: Wackelzahnpubertät"], "Wackelzahnpubertät", ["Meist beginnt es<br>mit etwa sechs.", "Drei Dinge helfen:"],
 [["Die Gefühle ernst nehmen.", "Zuhören"], ["Bei klaren Regeln bleiben.", "Halt"], ["Mehr kleine Aufgaben zutrauen.", "Zutrauen"]],
 "Dein Kind wird groß und braucht dich trotzdem.", "Wackelt bei euch schon ein Zahn?", ["sechs", None, "Gefühle", "Regeln", "Aufgaben", "groß"],
 "Ist dein Kind mit 6 so LAUNISCH?", None,
 "Wackelzahnpubertät: Warum dein Kind mit sechs so launisch ist",
 "Morgens kuscheln, mittags Türen knallen. Eltern nennen das Wackelzahnpubertät, weil es oft in die Zeit der ersten Wackelzähne und der Einschulung fällt. Das Wort ist keine Diagnose, es beschreibt eine Phase. Nimm die Gefühle ernst, bleib bei euren Regeln und trau deinem Kind mehr kleine Aufgaben zu.",
 "Wackelt bei euch schon ein Zahn? Schreib Ja oder Nein.", "Speichern für den nächsten Türenknaller.", "Schick es an Eltern von Vorschulkindern.",
 "#wackelzahnpubertät #vorschulkind #einschulung #elternsein #kita",
 "Eine Aufgabe zum Zutrauen: beim Bäcker selbst die Brötchen bestellen. Du stehst daneben und hilfst nur, wenn dein Kind dich fragt. 🦷👇",
 "Wackelzahnpubertät: Warum dein Kind mit 6 so launisch ist",
 "In der Wackelzahnpubertät schwankt die Laune oft. Das beginnt meist mit etwa sechs Jahren.\n\nDrei Dinge helfen dabei: die Gefühle ernst nehmen, bei klaren Regeln bleiben und mehr kleine Aufgaben zutrauen. Dein Kind wird groß und braucht dich trotzdem.",
 ["Wackelzahnpubertät", "Kind 6 Jahre launisch", "Vorschulkind Wut", "Kind 6 Jahre Stimmungsschwankungen", "Wiki-Wort"],
 "Wackelzahnpubertät 🦷 Mit sechs plötzlich so launisch? Drei Dinge helfen. Wackelt bei euch schon ein Zahn?",
 ["Ist dein Kind mit sechs plötzlich so launisch?", "Wackelzahnpubertät einfach erklärt", "Erst kuscheln, dann Türen knallen", "3 Dinge für die Wackelzahnpubertät", "Kein schlechtes Benehmen, eine Phase"],
 ("Wackelzahnpubertät: Was Vorschulkinder jetzt brauchen", "Wackelzahnpubertät: So nennen viele Eltern die Zeit rund um den sechsten Geburtstag.",
  ["Der Begriff stammt aus dem Alltag und ist keine Diagnose. Gemeint sind starke Stimmungswechsel zwischen etwa fünf und acht Jahren, oft rund um die Einschulung.",
   "In der Vorschulgruppe hilft beides zusammen: Gefühle ernst nehmen und verlässlich bei den Regeln bleiben.",
   "Dazu mehr Verantwortung im Kleinen, zum Beispiel ein Amt für die Woche oder die Begleitung eines jüngeren Kindes."],
  "Welche Aufgaben übernehmen bei euch die Vorschulkinder?", "#Kita #Vorschule #Übergang #Erzieherin",
  "Zum Nachlesen für Eltern: Die Barmer hat einen verständlichen Artikel zur Wackelzahnpubertät."),
 story=dict(frage="Wackelt bei euch schon ein Zahn?", ja="Ja, der erste", nein="Nein, noch nicht"))

r("2027-01-07-wiki-wort-warum-phase", "20:00", 2, "#F6A620", "Warum-Phase",
 ["Fragt dein Kind den ganzen Tag: Warum?", "Wiki-Wort: Warum-Phase"], "Warum-Phase", ["Dein Kind denkt<br>gerade viel nach.", "Drei Dinge helfen:"],
 [["Erst nach seiner Idee fragen.", "Zurückfragen"], ["Gemeinsam die Antwort suchen.", "Nachsehen"], ["Auch mal sagen: „Weiß ich nicht.“", "Ehrlich"]],
 "So bleibt dein Kind neugierig.", "Was war die schwerste Frage?", ["Zeichen", None, "Idee", "Antwort", "Antwort", "neugierig"],
 "Fragt dein Kind ständig WARUM?", None,
 "Warum-Phase: Was hinter den vielen Fragen steckt",
 "Warum ist der Mond noch da? Warum hat die Schnecke ein Haus? In der Warum-Phase wollen Kinder wissen, wie alles zusammenhängt. Du musst dafür kein Lexikon sein. Frag erst nach der Idee deines Kindes, sucht die Antwort gemeinsam und sag ruhig auch mal, dass du es nicht weißt.",
 "Was war die schwerste Frage deines Kindes? Schreib sie auf.", "Speichern für die nächste Fragerunde.", "Schick es an alle, die beim zehnten Warum müde werden.",
 "#warumphase #kleinkind #sprachentwicklung #elternsein #kita",
 "Gute Gegenfrage: „Was glaubst du denn?“ Die Antworten sind oft so schön, dass sich ein kleines Notizheft lohnt. 📒👇",
 "Warum-Phase: Fragt dein Kind den ganzen Tag?",
 "In der Warum-Phase fragt dein Kind den ganzen Tag. Das ist ein gutes Zeichen.\n\nDrei Dinge helfen dabei: erst nach seiner Idee fragen, gemeinsam die Antwort suchen und auch mal sagen, dass du es nicht weißt. So bleibt dein Kind neugierig.",
 ["Warum-Phase", "Kind fragt ständig warum", "Warum Fragen Kinder", "Fragealter", "Wiki-Wort"],
 "Warum-Phase 📒 Dein Kind fragt den ganzen Tag? Drei Dinge helfen. Was war die schwerste Frage?",
 ["Fragt dein Kind den ganzen Tag: Warum?", "Warum-Phase einfach erklärt", "Beim zehnten Warum bist du müde?", "3 Antworten auf jedes Warum", "Du musst nicht alles wissen"],
 ("Warum-Phase: Fragen ernst nehmen, ohne alles zu wissen", "Warum-Phase: Hundert Fragen am Tag, und was wir daraus machen können.",
  ["Kinder suchen Zusammenhänge. Eine fertige Antwort beendet das Nachdenken oft, eine Gegenfrage hält es in Gang.",
   "Im Kita-Alltag klappt das mit „Was denkst du?“, mit einem Sachbuch in Griffweite und mit dem Satz „Das weiß ich auch nicht, wir schauen nach“.",
   "Aus einer einzigen Warum-Frage wird so manchmal ein Projekt für die ganze Woche."],
  "Welche Kinderfrage hat euch zuletzt überrascht?", "#Kita #Sprachbildung #Forschen #Erzieherin",
  "Idee für den Gruppenraum: eine Wand mit den Fragen der Kinder, daneben ihre eigenen Erklärungen."))

# ================= Fr 08.01. Alltags-Tipp + Freitagsfrage
r("2027-01-08-alltags-tipp-geschwisterstreit", "12:00", 1, "#D81F4C", "Geschwisterstreit",
 ["Streiten deine Kinder ständig?", "Du musst kein Richter sein."], "Geschwisterstreit", ["Kein Richter,<br>eher Vermittler.", "Drei Dinge helfen:"],
 [["Erst einmal kurz abwarten.", "Warten"], ["Beide Seiten in Ruhe anhören.", "Zuhören"], ["Keinen Schuldigen suchen.", "Fair"]],
 "So lernen Kinder, selbst Lösungen zu finden.", "Worum streiten deine Kinder?", ["Richter", None, "abwarten", "Seiten", "Schuldigen", "Lösungen"],
 "Streiten deine Kinder STÄNDIG?", None,
 "Geschwisterstreit: 3 Tipps, damit du nicht immer Richter bist",
 "„Der hat angefangen!“ „Nein, die!“ Bei Geschwistern hörst du das oft mehrmals am Tag. Warte erst kurz ab, ob sie es allein schaffen. Wenn nicht, hör beide in Ruhe an und frag nach einer Lösung statt nach dem Schuldigen. Wird gehauen oder ist ein Kind klar unterlegen, geh sofort dazwischen.",
 "Worum streiten deine Kinder am meisten? Ein Wort reicht.", "Speichern für den nächsten Streit ums Auto.", "Schick es an Eltern mit zwei oder mehr Kindern.",
 "#geschwisterstreit #geschwister #streit #elternsein #kita",
 "Eine Frage, die oft weiterhilft: „Was braucht ihr, damit ihr beide weiterspielen könnt?“ 🤝👇",
 "Geschwisterstreit: Musst du immer eingreifen?",
 "Geschwisterstreit gehört in vielen Familien dazu. Du musst kein Richter sein.\n\nDrei Dinge helfen dabei: erst einmal kurz abwarten, beide Seiten in Ruhe anhören und keinen Schuldigen suchen. So lernen Kinder, selbst Lösungen zu finden.\n\nWird gehauen oder ist ein Kind klar unterlegen, geh sofort dazwischen.",
 ["Geschwisterstreit", "Geschwister streiten", "Kinder streiten ständig", "Streit unter Geschwistern", "Alltags-Tipp"],
 "Geschwisterstreit 🤝 Du musst kein Richter sein. Drei Dinge helfen. Wird gehauen, geh sofort dazwischen. Worum streiten deine Kinder?",
 ["Streiten deine Kinder ständig?", "Geschwisterstreit: Musst du eingreifen?", "Der hat angefangen! Und jetzt?", "3 Tipps gegen Dauerstreit", "Du musst kein Richter sein"],
 ("Geschwisterstreit: Begleiten statt urteilen", "Geschwisterstreit: Wer Schuld hat, lässt sich selten klären, und meistens hilft es auch nicht weiter.",
  ["Erst kurz abwarten, dann beide Seiten anhören und nach einer Lösung fragen. So bleiben die Kinder selbst zuständig.",
   "Klare Grenze: Sobald jemand verletzt wird oder deutlich unterlegen ist, greifen Erwachsene sofort ein.",
   "Dasselbe Vorgehen trägt auch in der Kitagruppe, wenn zwei Kinder dasselbe Fahrzeug wollen."],
  "Ab wann greift ihr bei Streit in der Gruppe ein?", "#Kita #Konflikte #Elternarbeit #Erzieherin",
  "Zum Ausprobieren im Team: eine Woche lang bei jedem Streit erst bis zehn zählen und danach erzählen, was passiert ist."),
 story=dict(frage="Haben deine Kinder heute schon gestritten?", ja="Ja, mehrmals", nein="Nein, ganz friedlich"))

r("2027-01-08-freitagsfrage-familienbett", "18:00", 2, "#00A3C4", "Familienbett",
 ["Schläft dein Kind bei euch im Bett?", "Unsere Freitagsfrage"], "Familienbett", ["Jede Familie<br>macht es anders.", "Zur Auswahl:"],
 [["Fast jede Nacht bei uns.", "Familienbett"], ["Nur manchmal, wenn es krank ist.", "Ausnahme"], ["Immer im eigenen Bett.", "Eigenes Bett"]],
 "Richtig ist, was zu eurer Familie passt.", "Und bei euch?<br>Schreib 1, 2 oder 3.", ["Freitagsfrage", None, "Nacht", "manchmal", "eigenen", "passt"],
 "Schläft dein Kind bei EUCH im Bett?", None,
 "Familienbett oder eigenes Bett: Wie schläft dein Kind?",
 "Um drei Uhr nachts kommt jemand mit Kuscheltier und kalten Füßen. Manche Familien schlafen immer zusammen, andere nur, wenn ein Kind krank ist, und bei manchen hat jeder sein eigenes Bett. Bei Kleinkindern entscheidet ihr das selbst. Für Babys im ersten Jahr wird das eigene Bettchen im Elternschlafzimmer empfohlen.",
 "Und bei euch? Schreib 1, 2 oder 3.", "Speichern und am Wochenende noch einmal abstimmen lassen.", "Schick es an Freunde mit Kindern und vergleicht.",
 "#familienbett #freitagsfrage #kleinkind #elternsein #kita",
 "1 = fast jede Nacht, 2 = nur manchmal, 3 = immer im eigenen Bett. Wer liegt bei euch quer? 🛏️👇",
 "Familienbett oder eigenes Bett? Stimm ab",
 "Familienbett oder eigenes Bett, wie schläft dein Kind? Das ist unsere Freitagsfrage.\n\nDrei Möglichkeiten zur Auswahl: 1. Fast jede Nacht bei uns. 2. Nur manchmal, wenn es krank ist. 3. Immer im eigenen Bett. Richtig ist, was zu eurer Familie passt. Für Babys im ersten Jahr wird das eigene Bettchen im Elternschlafzimmer empfohlen.",
 ["Familienbett", "Kind schläft im Elternbett", "Familienbett ja oder nein", "Kind eigenes Bett", "Freitagsfrage"],
 "Familienbett oder eigenes Bett? 🛏️ Schreib 1, 2 oder 3. Für Babys im ersten Jahr wird das eigene Bettchen im Elternzimmer empfohlen.",
 ["Schläft dein Kind bei euch im Bett?", "Familienbett: Ja oder nein?", "Drei Uhr nachts, kalte Füße im Rücken", "1, 2 oder 3: Wie schläft dein Kind?", "Wer schläft bei euch wo?"],
 ("Freitagsfrage: Familienbett oder eigenes Bett?", "Familienbett: Kaum ein Thema im Elterngespräch wird so vorsichtig angesprochen.",
  ["Viele Familien schlafen zusammen, manche nur bei Krankheit, andere gar nicht. Bei Kleinkindern gibt es dafür kein Richtig oder Falsch, solange alle erholt aufwachen.",
   "Eine Ausnahme sind Babys: Für das erste Lebensjahr wird das eigene Bettchen im Elternschlafzimmer empfohlen.",
   "Für Fachkräfte heißt das: nachfragen, zuhören und nicht bewerten."],
  "Sprechen Eltern das Thema bei euch von selbst an?", "#Kita #Elternarbeit #Schlaf #Erzieherin",
  "Quelle zum Babyschlaf: Bayerisches Landesamt für Gesundheit und Lebensmittelsicherheit, Sicherer Babyschlaf."))

# ================= Sa 09.01. Musik-Idee
r("2027-01-09-musik-idee-kopf-schulter-knie-und-fuss", "09:00", 1, "#72B52B", "Kopf, Schulter, Knie und Fuß",
 ["Kennt dein Kind dieses Lied schon?", "Kopf, Schulter, Knie und\u00a0Fuß"], "Kopf, Schulter, Knie und Fuß", ["Ein altes Lied,<br>drei neue Spiele.", "Drei Ideen:"],
 [["Erst ganz langsam singen.", "Langsam"], ["Danach richtig schnell singen.", "Schnell"], ["Ein Wort einfach weglassen.", "Stumm"]],
 "So übt dein Kind Bewegung und Sprache.", "Wie schnell schafft ihr es?", ["Lied", None, "langsam", "schnell", "weglassen", "Bewegung"],
 "Kennt dein Kind Kopf, SCHULTER, Knie?", None,
 "Kopf, Schulter, Knie und Fuß: 3 Ideen, damit es spannend bleibt",
 "Das Lied kennt fast jedes Kita-Kind. Singt es einmal ganz langsam, wie eine Schnecke, und danach so schnell, wie ihr könnt. In der dritten Runde lasst ihr ein Wort weg und zeigt nur auf die Stelle. Dabei wird viel gelacht, und dein Kind übt nebenbei Sprache und Bewegung.",
 "Wie schnell schafft ihr es? Schreib eine Schnecke 🐌 oder eine Rakete 🚀.", "Speichern für den nächsten Regentag.", "Schick es an Oma und Opa zum Mitsingen.",
 "#kopfschulterknieundfuß #kinderlieder #bewegungslied #elternsein #kita",
 "Für Fortgeschrittene: Lasst bei jeder Runde ein Wort mehr weg, bis am Ende alle nur noch zeigen. 🤫👇",
 "Kopf, Schulter, Knie und Fuß: 3 neue Spielideen",
 "Kopf, Schulter, Knie und Fuß kennt fast jedes Kind. So wird das Lied wieder spannend.\n\nDrei Ideen zum Ausprobieren: erst ganz langsam singen, danach richtig schnell singen und ein Wort einfach weglassen. So übt dein Kind Bewegung und Sprache.",
 ["Kopf Schulter Knie und Fuß", "Kinderlied mit Bewegung", "Bewegungslieder Kita", "Singen mit Kindern", "Musik-Idee"],
 "Kopf, Schulter, Knie und Fuß 🐌🚀 Drei Ideen, damit das Lied wieder spannend wird. Wie schnell schafft ihr es?",
 ["Kennt dein Kind Kopf, Schulter, Knie und Fuß?", "3 neue Ideen für ein altes Lied", "So schnell schafft ihr das nie", "Das Lied, bei dem alle durcheinanderkommen", "Kopf, Schulter, Knie: ohne ein Wort"],
 ("Kopf, Schulter, Knie und Fuß: drei Varianten für die Gruppe", "Kopf, Schulter, Knie und Fuß: Ein Lied, das jede Gruppe kennt, lässt sich leicht verändern.",
  ["Langsam wie eine Schnecke, danach so schnell es geht, danach ein Wort weglassen und nur zeigen.",
   "Tempo wechseln, abwarten und mitdenken: Das Weglassen ist für viele Kinder die schwerste Runde.",
   "Wer mehrere Sprachen in der Gruppe hat, singt eine Strophe in der Familiensprache eines Kindes."],
  "In welchen Sprachen singt ihr das Lied?", "#Kita #MusikInDerKita #Sprachbildung #Erzieherin",
  "Praxis-Tipp: Ein Kind darf ansagen, welches Wort in der nächsten Runde stumm bleibt."),
 story=dict(frage="Kann dein Kind das Lied auswendig?", ja="Ja, komplett", nein="Nein, noch nicht"))

r("2027-01-09-musik-idee-im-takt-klatschen", "20:00", 2, "#C94B8F", "Rhythmusgefühl",
 ["Klatscht dein Kind nie im Takt?", "Das ist normal."], "Rhythmusgefühl bei Kindern", ["Der Takt kommt<br>mit der Zeit.", "Drei Ideen:"],
 [["Den eigenen Namen klatschen.", "Klatschen"], ["Beim Gehen die Schritte zählen.", "Gehen"], ["Zur Musik hin und her schaukeln.", "Schaukeln"]],
 "So spürt dein Kind den Takt im Körper.", "Wie viele Klatscher hat euer Name?", ["schwer", None, "Namen", "Schritte", "Musik", "Takt"],
 "Klatscht dein Kind nie im TAKT?", None,
 "Rhythmusgefühl bei Kindern: Wenn Klatschen im Takt noch nicht klappt",
 "Beim Kinderkonzert klatschen alle, nur dein Kind klatscht irgendwo dazwischen. Das ist normal, im Takt zu bleiben ist für kleine Kinder noch schwer. Klatscht zusammen den eigenen Namen, zählt beim Gehen die Schritte oder schaukelt auf dem Schoß zur Musik. Dafür muss niemand musikalisch sein.",
 "Wie viele Klatscher hat der Name deines Kindes? Schreib nur die Zahl.", "Speichern für den nächsten Spaziergang.", "Schick es an alle, die sich für unmusikalisch halten.",
 "#rhythmusgefühl #musikmitkindern #kleinkind #elternsein #kita",
 "Pi-rat hat zwei Klatscher, Ba-na-ne drei. Damit könnt ihr schon beim Frühstück anfangen. 👏👇",
 "Rhythmusgefühl bei Kindern: Klatscht deins nie im Takt?",
 "Rhythmusgefühl bei Kindern: Rhythmusgefühl müssen Kinder erst entwickeln, Klatschen im Takt ist am Anfang schwer.\n\nDrei Ideen zum Ausprobieren: den eigenen Namen klatschen, beim Gehen die Schritte zählen und zur Musik hin und her schaukeln. So spürt dein Kind den Takt im Körper.",
 ["Rhythmusgefühl Kinder", "Im Takt klatschen", "Silben klatschen", "Musik mit Kindern", "Musik-Idee"],
 "Rhythmusgefühl bei Kindern 👏 Deins klatscht nie im Takt? Das ist normal. Wie viele Klatscher hat euer Name?",
 ["Klatscht dein Kind nie im Takt?", "Rhythmusgefühl wächst mit der Zeit", "Dein Kind ist nicht unmusikalisch", "3 Ideen für mehr Rhythmusgefühl", "Wie viele Klatscher hat dein Name?"],
 ("Rhythmusgefühl: Kleine Übungen ohne Instrument", "Rhythmusgefühl bei Kindern entwickelt sich, und zwar über den ganzen Körper.",
  ["Gleichmäßig mitzuklatschen ist für kleine Kinder schwer. Gehen, Schaukeln und Wippen gelingt oft früher.",
   "Namen klatschen passt in jeden Morgenkreis. Nebenbei hören Kinder, dass Wörter aus Silben bestehen, und das brauchen sie später beim Lesen und Schreiben.",
   "Dafür braucht im Team niemand ein Instrument zu spielen."],
  "Welches Klatschspiel läuft bei euch im Morgenkreis?", "#Kita #MusikInDerKita #Sprachbildung #Erzieherin",
  "Variante: Alle Kinder mit zwei Klatschern im Namen dürfen zuerst zur Garderobe, danach die mit drei."))

# ================= So 10.01. Mythos
r("2027-01-10-mythos-jungen-weinen-nicht", "09:00", 1, "#00A3C4", "Jungen weinen nicht",
 ["Darf dein Sohn weinen?", "Mythos oder Fakt?"], "Jungen weinen nicht", ["Den Satz hören<br>viele Jungen früh.", "Der Check:"],
 [["Weinen ist für alle Kinder normal.", "Fakt"], ["Trösten macht ein Kind nicht schwach.", "Fakt"], ["Gefühle zeigen braucht oft Mut.", "Fakt"]],
 "Jeder Junge darf traurig sein.", "Hast du den Satz schon gehört?", ["Mythos", None, "normal", "Trösten", "Mut", "traurig"],
 "Darf dein Sohn WEINEN?", None,
 "Jungen weinen nicht? Mythos oder Fakt",
 "„Reiß dich zusammen“, „Sei kein Mädchen“: Solche Sätze bekommen Jungen bis heute zu hören. Weinen gehört bei allen Kindern dazu, und Trösten verwöhnt nicht. Nimm deinen Sohn in den Arm und sag, was du siehst: „Das hat richtig wehgetan.“",
 "Hast du den Satz schon einmal gehört? Schreib Ja oder Nein.", "Speichern als Erinnerung für den nächsten Sturz.", "Schick es an Papas, Opas und Onkel.",
 "#jungenweinennicht #gefühle #jungs #elternsein #kita",
 "Statt „Ist doch nicht schlimm“ könnt ihr sagen: „Ich sehe, das tut weh. Komm her.“ 🤍👇",
 "Jungen weinen nicht? Der Mythos-Check",
 "Jungen weinen nicht: Das denken viele immer noch. Mythos oder Fakt?\n\nHier kommt der Check: Weinen ist für alle Kinder normal. Trösten macht ein Kind nicht schwach. Gefühle zeigen braucht oft Mut. Jeder Junge darf traurig sein.",
 ["Jungen weinen nicht", "Jungs dürfen weinen", "Gefühle Jungen", "Kind trösten", "Mythos oder Fakt"],
 "Jungen weinen nicht? 🤍 Mythos oder Fakt? Hast du den Satz schon einmal gehört?",
 ["Darf dein Sohn weinen?", "Jungen weinen nicht: Mythos oder Fakt?", "Diesen Satz braucht kein Junge", "Trösten macht nicht schwach", "Weinen braucht manchmal Mut"],
 ("„Jungen weinen nicht“: ein Satz mit Folgen", "Jungen weinen nicht: Der Satz fällt bis heute, zu Hause und manchmal auch in der Kita.",
  ["Weinen ist für alle Kinder normal. Wer getröstet wird, lernt, dass Gefühle Platz haben, und findet mit der Zeit eigene Worte dafür.",
   "Im Alltag lohnt ein ehrlicher Blick: Trösten wir Jungen genauso lange wie Mädchen? Welche Sätze rutschen uns heraus?",
   "Auch Bilderbücher helfen, in denen Jungen traurig oder ängstlich sein dürfen."],
  "Welche Sätze habt ihr im Team schon bewusst ersetzt?", "#Kita #Gefühle #Geschlechterrollen #Erzieherin",
  "Einstieg für die Teamsitzung: Jede Person schreibt einen Satz auf, den sie als Kind beim Weinen gehört hat."),
 story=dict(frage="Hast du „Jungen weinen nicht“ schon gehört?", ja="Ja, leider", nein="Nein, zum Glück"))

r("2027-01-10-mythos-linkshaender", "18:00", 2, "#F6A620", "Linkshänder Kind",
 ["Malt dein Kind mit links?", "Mythos oder Fakt?"], "Linkshänder umgewöhnen?", ["Früher hieß es:<br>Nimm die schöne Hand.", "Der Check:"],
 [["Umgewöhnen wird nicht mehr empfohlen.", "Fakt"], ["Manche testen lange beide Hände.", "Fakt"], ["Eine Linkshänderschere hilft.", "Tipp"]],
 "Dein Kind darf seine Hand selbst wählen.", "Links, rechts oder beides?", ["Mythos", None, "Umgewöhnen", "beide", "Linkshänderschere", "selbst"],
 "Malt dein Kind mit LINKS?", None,
 "Linkshänder umgewöhnen: Mythos oder Fakt?",
 "Viele Großeltern mussten noch mit rechts schreiben lernen. Heute wird davon klar abgeraten. Manche Kinder greifen früh mit links, andere wechseln bis etwa zum vierten Geburtstag. Leg Stift und Löffel in die Mitte und lass dein Kind wählen. Zum Basteln hilft eine echte Linkshänderschere.",
 "Links, rechts oder beides? Schreib L, R oder B.", "Speichern für den nächsten Schereneinkauf.", "Schick es an Linkshänder in deiner Familie.",
 "#linkshänder #linkshänderkind #kleinkind #elternsein #kita",
 "Schau beim Zähneputzen hin: Welche Hand greift zuerst nach der Zahnbürste, wenn sie genau in der Mitte liegt? ✋👇",
 "Linkshänder umgewöhnen? Der Mythos-Check",
 "Linkshänder umgewöhnen: Viele denken, das muss man. Mythos oder Fakt?\n\nHier kommt der Check: Umgewöhnen wird heute nicht mehr empfohlen. Manche Kinder testen lange beide Hände. Eine Linkshänderschere hilft beim Basteln. Dein Kind darf seine Hand selbst wählen.",
 ["Linkshänder Kind", "Linkshänder umgewöhnen", "Linkshänderschere", "Händigkeit Kinder", "Mythos oder Fakt"],
 "Linkshänder umgewöhnen? ✋ Mythos oder Fakt? Links, rechts oder beides: Wie malt dein Kind?",
 ["Malt dein Kind mit links?", "Linkshänder umgewöhnen: Mythos oder Fakt?", "Nimm die schöne Hand? Bitte nicht", "Links, rechts oder beides?", "Diese Schere fehlt in vielen Haushalten"],
 ("Linkshänder in der Kita: Beobachten, nicht umgewöhnen", "Linkshänder umgewöhnen: Was früher üblich war, wird heute nicht mehr empfohlen.",
  ["Manche Kinder zeigen ihre Hand früh, bei anderen dauert es laut Apotheken Umschau bis zum vierten Lebensjahr. Zur Einschulung sollte sie feststehen.",
   "In der Gruppe hilft: Material in die Mitte legen, die Kinder selbst greifen lassen und nie die „schöne Hand“ verlangen.",
   "Linkshänderscheren gehören in jeden Bastelschrank, gut erkennbar markiert."],
  "Habt ihr genug Linkshänderscheren für eure Gruppe?", "#Kita #Linkshänder #Feinmotorik #Erzieherin",
  "Quelle: Apotheken Umschau, „Mein Kind ist Linkshänder, was beachten?“. Wechselt ein Kind kurz vor der Schule noch ständig, hilft eine Beratung."))


if __name__ == "__main__":
    import sys
    for k, v in P.items():
        for i, w in enumerate(v["v2"]["keys"]):
            assert w is None or w in v["v2"]["say"][i], (k, w)
        assert len(v["v2"]["say"]) == 8 and len(v["v2"]["items"]) == 3
        assert not any("!" in s for s in v["v2"]["say"]), k
        assert all(len(s.split()) >= 4 for s in v["v2"]["say"] if s.endswith(":")), k  # Ankündigung mindestens 4 Wörter
        assert v["v2"]["say"][-1] == FOLG_SAY and v["youtube"]["title"].endswith(SUF) and len(v["youtube"]["title"]) <= 100, k
        assert "–" not in json.dumps(v, ensure_ascii=False) and "—" not in json.dumps(v, ensure_ascii=False), k  # keine Gedankenstriche  # Sprechregie: kein Ausrufezeichen
        assert "Kita-Wissen" not in " ".join(v["v2"]["say"]), k
        if "--nur-pruefen" in sys.argv:
            print(k, sum(len(s.split()) for s in v["v2"]["say"]), "Wörter |", v["v2"]["bar"][1]); continue
        d = R / k; d.mkdir(parents=True, exist_ok=True)
        v["platforms"] = ["instagram", "facebook", "youtube"]  # YouTube automatisch ab 21.12. (Entscheidung Person 17.12.)
        basis = ["Pädagogik-Wiki", "Kita", "Kleinkind", "Erziehung", "Elterntipps", "Pädagogik", "Erzieherin", "Kindheitspädagogik", "Shorts"]
        tags = list(dict.fromkeys(v["youtube"]["tags"] + basis))  # Person 17.12.: alle wichtigen Tags
        assert sum(len(t) + 1 for t in tags) < 450, k
        v["youtube"] = {**v["youtube"], "tags": tags, "thumbnail": "cover.jpg", "comment": v["first_comment"]}
        spec = {x: y for x, y in v.items() if x not in ("linkedin",)}
        old = d / "spec.json"
        old.write_text(json.dumps(spec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        cfb = v["caption"] if "Folg uns" in v["caption"] else v["caption"].replace(f"\n\n{KI}", f"\n{FOLG_FB}\n\n{KI}")
        post = {"type": "reel", "publish_at": v["publish_at"], "caption": v["caption"], "caption_facebook": cfb,
                "first_comment": v["first_comment"], "platforms": v["platforms"], "youtube": v["youtube"],
                "approved": False, "video": "video.mp4", "cover": "cover.jpg"}
        (d / "post.json").write_text(json.dumps(post, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("spec", d.name, v["uhrzeit"])
    print(len(P))
