---
title: "Audio auswerten mit Whisper und GPT"
seotitel: "Audio transkribieren mit Power Automate, Whisper und GPT-5-nano"
description: "Sprachaufnahmen mit Power Automate transkribieren und auswerten: Whisper schreibt den Text, GPT-5-nano sucht die Kontaktdaten heraus, SharePoint speichert alles."
stufe: 3
---

> **Kurz gesagt:** Ein Flow schickt die Aufnahme an Whisper in Azure AI Foundry und bekommt den Text zurück. GPT-5-nano sucht daraus Name, Mail, Ort und Firma heraus. Das Ergebnis landet samt Transkript in deiner SharePoint-Liste.

Mein Beispiel ist ein Messestand: Jemand spricht seine Kontaktdaten in eine Power App, und niemand muss sie abtippen.

## Was brauchst du dafür?

- eine SharePoint-Liste mit der Aufnahme als Anhang, siehe [Dateien nach SharePoint bringen](/themen/dateien-nach-sharepoint/)
- Power Automate Premium
- Azure AI Foundry mit einem Whisper-Modell und GPT-5-nano
- eine Azure Container App mit Docker und FFmpeg

## Wie läuft es ab?

{{< video 9E-CrDE9-6c >}}

1. **Umwandeln:** Die Container App macht aus der Aufnahme eine WAV-Datei. Das ist nötig, weil iOS, Android und Web unterschiedliche Audioformate liefern.
2. **Transkribieren:** Whisper schreibt den gesprochenen Text auf.
3. **Auswerten:** GPT-5-nano sucht die Kontaktdaten heraus. Im System-Prompt steht, dass es eine 0 zurückgeben soll, wenn es nichts findet.
4. **Speichern:** Der Flow liest das JSON aus und schreibt die Daten in die Liste, mit dem Transkript zur Kontrolle.

## Was kostet das?

Whisper und GPT-5-nano lagen bei meinen Tests über drei Tage zusammen bei rund 2 €. Bei regelmäßiger Nutzung schätze ich 20 bis 30 € im Monat, plus Power Automate Premium. Die Container App läuft nur bei Bedarf und pausiert nach drei Minuten.

Das sind meine Werte vom August 2026, bei dir kann es anders aussehen.

## Was tun, wenn etwas klemmt?

- **Aufnahmen vom Handy funktionieren nicht, aus dem Browser schon:** Das liegt am Audioformat. Wandle jede Aufnahme vorher in WAV um.
- **Namen sind falsch geschrieben:** Das passiert, bei meinem Nachnamen auch. Speichere deshalb das Transkript mit, dann kannst du nachsehen.
- **Die KI soll nichts erfinden:** Gib ihr im Prompt vor, was sie zurückgeben soll, wenn eine Angabe fehlt.
