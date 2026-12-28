---
title: "PowerApps Personalisierung"
seotitel: "Power Apps Theme: Farben und Schrift zentral festlegen"
description: "Theme für Canvas Apps im Browser erstellen: Farben, Schrift und Radius einmal festlegen, für klassische und moderne Controls, mit Kontrastprüfung."
weight: 2
repo: https://github.com/TheRaccoonWay/PowerApps-Personalization
kann:
  - "Stellt klassische und moderne Controls auf deine Marke ein"
  - "Erzeugt Theme und OnStart-Block zum Einfügen"
  - "Prüft Kontraste nach WCAG"
  - "Speichert eigene Marken im Browser"
braucht:
  - "Einen Browser, keine Installation"
  - "Eine Canvas-App"
videos: ["TsaqKEyQJiM"]
---

> **Kurz gesagt:** Du gibst Farben, Schrift und Eckenradius deiner Marke im Browser ein. Das Tool erzeugt daraus ein Theme für die modernen Controls und einen OnStart-Block für die klassischen. Deine Eingaben bleiben auf deinem Rechner.

![Schritt „Deine Marke“ im Tool: Name, Schrift, Eckenradius und fünf Farben, darunter der Hinweis zum Kontrast.](/images/Personalisierung_Marke.png)

## Welcher Weg passt zu deiner App?

- **Marke eingeben:** Du kopierst zwei Texte in Power Apps Studio. Das reicht für moderne Controls. Klassische Controls folgen nur, wenn sie schon auf `defaults` verweisen, zum Beispiel aus dem [Power Apps Design Toolkit](https://github.com/pnp/powerapps-designtoolkit).
- **Marke in eine App-Datei einbauen:** Das Tool passt deinen App-Export an, damit auch die klassischen Controls deiner Marke folgen. Dafür brauchst du das Recht, Pakete oder Solutions zu importieren.

## Wie bringst du deine Marke in die App?

1. **Tool öffnen:** Lade das [GitHub-Repo](https://github.com/TheRaccoonWay/PowerApps-Personalization) als ZIP herunter, entpacke es und öffne `tool/PowerApps-Personalisierung.html` mit einem Doppelklick.
2. **Marke festlegen:** Wähle „Marke eingeben und Text für den App-Start bekommen“. Trage Name, Schrift, Eckenradius und Farben ein. Zeigt das Tool einen Kontrast-Hinweis, prüfe, ob er deine App betrifft.
3. **Theme einfügen:** Den Schritt mit den Firmenfarben aus SharePoint kannst du überspringen. Kopiere danach das Theme und füge es in Studio ein: **Themes › Add a theme › Paste theme**
4. **OnStart-Block einfügen:** Stelle im Tool die Sprache deiner Power-Apps-Oberfläche ein. Kopiere den Block an den Anfang von `App.OnStart` und führe OnStart einmal aus.

Bei einer neuen Marke ersetzt du nur den Teil zwischen `BEGIN Branding` und `END Branding` und fügst das neue Theme ein.

## Wie baust du die Marke in eine App-Datei ein?

1. **App exportieren:** Exportiere die App in make.powerapps.com als Paket oder Solution. Behalte diese ZIP-Datei als Sicherung.
2. **Datei anpassen:** Wähle im Tool „Marke direkt in eine App-Datei einbauen“, lege deine Marke fest und lade die ZIP-Datei. Klicke auf „Datei erzeugen“.
3. **App importieren:** Importiere die Datei mit der Endung `_marke.zip`, mit „Aktualisieren“ oder als neue App.
4. **OnStart-Block einfügen:** Auch hier kopierst du den Block selbst an den Anfang von `App.OnStart`. Das Tool schreibt ihn nicht in die App.

## Was tun, wenn etwas klemmt?

- **Klassische Controls bleiben grau oder zeigen Fehler:** `defaults` fehlt, weil OnStart noch nicht gelaufen ist. Füge den Block ein und starte die App neu.
- **Studio meldet einen Syntaxfehler im Block:** Die Sprache passt nicht zu deiner Oberfläche. Für eine deutsche Oberfläche wählst du im Tool „Deutsch“, dann trennt es mit Semikolon.
- **Klassische Controls zeigen `App.Theme.Colors`:** Jemand hat in Studio ein Theme angeklickt. Die Aufgabe „Classic-Themes zurücksetzen“ stellt die Verknüpfung wieder her.
- **Eine Farbe kommt nicht an:** Das Control trägt noch einen festen Wert. Lösche es und füge es neu ein.
- **Der Import meldet einen Namenskonflikt:** Wähle „Aktualisieren“ oder trage im Tool unter „Weitere Optionen“ einen neuen Namen ein. Das geht nur bei Paketen.

Die Firmenfarben kannst du auch aus einer SharePoint-Liste laden. Wie du die Liste aufbaust, steht in der [README](https://github.com/TheRaccoonWay/PowerApps-Personalization#schritt-firmenfarben-aus-sharepoint-optional).

Ein riesiges Danke an Luise Freese und Robin Rosengrün: Ihre Material-Design-Vorlage steckt im OnStart-Block, ich habe sie nur etwas abgewandelt.
