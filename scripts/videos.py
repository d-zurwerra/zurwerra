"""Holt neue Videos aus dem YouTube-Kanal nach data/videos.json.

Die Stufe kommt aus dem Link the-raccoon-way.de/#stufe-1 (bis 3) in der Videobeschreibung,
den der Skill raccoon-video-metadata einfügt. Ohne Link behalten vorhandene Einträge ihre
Stufe und neue bekommen eine per Titel-Regel. Von Hand ändern geht in der JSON-Datei.
Der Teaser sind die ersten Sätze der Videobeschreibung und wird bei jedem Abruf aktualisiert.
"""
import json, pathlib, re, time, urllib.error, urllib.request
import xml.etree.ElementTree as ET

DATEI = pathlib.Path(__file__).parent.parent / "data" / "videos.json"
FEED = "https://www.youtube.com/feeds/videos.xml?"
KANAL = "channel_id=UCR0h2BFTeTdLqaav7x2m8Tg"
PLAYLISTS = {"talk": "playlist_id=PLwu1AHxngUQAT9wjFWRSmJUT80ustVyJN"}
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015",
      "media": "http://search.yahoo.com/mrss/"}

# Erste passende Regel gewinnt, der Rest ist Stufe 1.
REGELN = [("news", r"^Rac?coon News"), ("talk", r"^Rac?coon Talk"),
          ("2", r"umgebung|environment|pipeline|devops|solution"),
          ("3", r"mcp|connector|gpt|\bKI\b|agent|github")]


def stufe(titel):
    return next((s for s, regel in REGELN if re.search(regel, titel, re.I)), "1")


def stufe_aus_text(text):
    treffer = re.search(r"the-raccoon-way\.de/?#stufe-([123])\b", text or "")
    return treffer and treffer[1]


def teaser(text, laenge=160):
    """Ganze Sätze aus dem ersten Absatz, mindestens einer."""
    absatz = " ".join((text or "").strip().split("\n\n")[0].split())
    saetze = re.split(r"(?<=\w\w[.!?]) (?=[A-ZÄÖÜ])", absatz)
    erg = saetze[0]
    for satz in saetze[1:]:
        if len(erg) + len(satz) >= laenge:
            break
        erg += " " + satz
    return erg


def feed(quelle):
    # shortcut: der Feed liefert nur die 15 neuesten Videos, reicht bei täglichem Abruf
    for versuch in range(5):  # YouTube antwortet hier zeitweise mit 404 oder 5xx
        try:
            with urllib.request.urlopen(FEED + quelle, timeout=30) as antwort:
                wurzel = ET.fromstring(antwort.read())
            break
        except urllib.error.URLError:
            if versuch == 4:
                raise
            time.sleep(2 ** versuch)
    return [{"id": e.findtext("yt:videoId", namespaces=NS), "teaser": teaser(e.findtext(".//media:description", namespaces=NS)), "titel": e.findtext("a:title", namespaces=NS),
             "datum": e.findtext("a:published", namespaces=NS)[:10],
             "stufe": stufe_aus_text(e.findtext(".//media:description", namespaces=NS))} for e in wurzel.findall("a:entry", NS)]


def zusammenfuehren(alt, neu, feste_stufen):
    bekannt = {v["id"]: v for v in alt}
    for v in neu:
        if v["id"] in bekannt:
            bekannt[v["id"]]["titel"] = v["titel"]
            if v.get("teaser"):
                bekannt[v["id"]]["teaser"] = v["teaser"]
            if v["stufe"]:
                bekannt[v["id"]]["stufe"] = v["stufe"]
        else:
            bekannt[v["id"]] = {**v, "stufe": v["stufe"] or feste_stufen.get(v["id"]) or stufe(v["titel"])}
    return sorted(bekannt.values(), key=lambda v: v["datum"], reverse=True)


def selbsttest():
    assert [stufe(t) for t in ("Raccoon News #3: Pipelines", "Backup der Umgebung", "MCP Server", "Forms")] == ["news", "2", "3", "1"]
    assert stufe_aus_text("Dein Weg: https://the-raccoon-way.de/#stufe-2\nBlog: https://the-raccoon-way.de") == "2"
    assert not stufe_aus_text("Blog: https://the-raccoon-way.de") and not stufe_aus_text(None)
    assert teaser("Das geht, z. B. Backup. Kurz.\n\nMehr") == "Das geht, z. B. Backup. Kurz." and teaser(None) == ""
    assert teaser("Erster Satz. Zweiter Satz.", 20) == "Erster Satz."
    alt = [{"id": i, "titel": "Alt", "datum": d, "stufe": "3"} for i, d in (("a", "2026-01-01"), ("c", "2025-01-01"))]
    neu = [{"id": "a", "titel": "Neu", "datum": "2026-01-01", "stufe": None},
           {"id": "b", "titel": "ECS", "datum": "2026-02-01", "stufe": None},
           {"id": "c", "titel": "Alt", "datum": "2025-01-01", "stufe": "1"},
           {"id": "d", "titel": "MCP Server", "datum": "2026-03-01", "stufe": "2"}]
    erg = zusammenfuehren(alt, neu, {"b": "talk"})
    assert [(v["id"], v["titel"], v["stufe"]) for v in erg] == [
        ("d", "MCP Server", "2"), ("b", "ECS", "talk"), ("a", "Neu", "3"), ("c", "Alt", "1")]


if __name__ == "__main__":
    selbsttest()
    alt = json.loads(DATEI.read_text(encoding="utf-8"))
    fest = {v["id"]: s for s, quelle in PLAYLISTS.items() for v in feed(quelle)}
    neu = zusammenfuehren(alt, feed(KANAL), fest)
    DATEI.write_text(json.dumps(neu, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(neu)} Videos, {len(neu) - len(alt)} neu")
