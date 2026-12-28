"""Holt die Termine aus dem Sessionize-Profil nach data/termine.json.

Neue Termine, auch externe Events, pflegt Daniela in Sessionize. Zusätze wie Slides oder ein
abweichendes Datum stehen in data/startseite.yaml unter termin_zusatz.
"""
import datetime, json, pathlib, re, urllib.request

DATEI = pathlib.Path(__file__).parent.parent / "data" / "termine.json"
QUELLE = "https://sessionize.com/api/speaker/json/8smzgxxuc2"
MONATE = "Januar Februar März April Mai Juni Juli August September Oktober November Dezember".split()


def wann(von, bis):
    a, b = (datetime.date.fromisoformat(t) for t in (von, bis))
    ende = f"{b.day}. {MONATE[b.month - 1]} {b.year}"
    if a == b:
        return ende
    if a.year != b.year:
        return f"{a.day}. {MONATE[a.month - 1]} {a.year} bis {ende}"
    if a.month != b.month:
        return f"{a.day}. {MONATE[a.month - 1]} bis {ende}"
    return f"{a.day}. {'und' if (b - a).days == 1 else 'bis'} {ende}"


def kurzname(name):
    """Datum oder Jahr am Ende weglassen, das steht schon daneben."""
    return re.sub(r"\s*[-–]?\s*(\d{1,2}\.[\d.\s–-]*[^\W\d]+\s+)?20\d\d$", "", name.strip()) or name


def termin(e):
    von, bis = e["eventStartDate"][:10], e["eventEndDate"][:10]
    url = e.get("website") or ""
    return {"id": str(e["id"]), "name": kurzname(e["name"]), "von": von, "bis": bis, "wann": wann(von, bis),
            "ort": (e.get("location") or "").split(",")[0], "url": url if url.startswith("https://") else ""}


def selbsttest():
    assert wann("2026-11-24", "2026-11-24") == "24. November 2026"
    assert wann("2026-07-14", "2026-07-15") == "14. und 15. Juli 2026"
    assert wann("2027-06-21", "2027-06-23") == "21. bis 23. Juni 2027"
    assert wann("2027-06-30", "2027-07-01") == "30. Juni bis 1. Juli 2027"
    assert wann("2027-12-31", "2028-01-01") == "31. Dezember 2027 bis 1. Januar 2028"
    assert [kurzname(n) for n in ("SmartCloud 365 - 2026", "Power Summit 14. - 15. Juli 2026", "Infinity 365", "2027")] == [
        "SmartCloud 365", "Power Summit", "Infinity 365", "2027"]


if __name__ == "__main__":
    selbsttest()
    with urllib.request.urlopen(QUELLE, timeout=30) as antwort:
        termine = [termin(e) for e in json.load(antwort)["events"]]
    assert termine, "Sessionize liefert keine Termine, die alten bleiben stehen"
    termine.sort(key=lambda t: (t["von"], t["id"]))
    DATEI.write_text(json.dumps(termine, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(termine)} Termine")
