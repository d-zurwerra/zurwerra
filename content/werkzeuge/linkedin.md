---
title: "LinkedIn Custom Connector"
seotitel: "LinkedIn Custom Connector für Power Automate"
description: "Fertige Solution für Power Automate: LinkedIn-Posts und Artikel-Links mit Vorschaukarte erstellen, mit einfacher Aktion ohne JSON."
weight: 4
repo: https://github.com/TheRaccoonWay/LinkedIn-CustomConnector
kann:
  - "Erstellt normale Posts und Artikel-Links mit Vorschaukarte"
  - "Hat eine einfache Aktion ohne JSON"
  - "Kommt als fertige Solution zum Importieren"
braucht:
  - "Power-Platform-Umgebung"
  - "LinkedIn Developer Account mit eigener App"
  - "LinkedIn-Unternehmensseite"
videos: []
artikel: /posts/LinkedIn-CustomConnector
---

> **Kurz gesagt:** Mit diesem Custom Connector veröffentlichst du LinkedIn-Posts aus Power Automate. Du importierst die fertige Solution und trägst Client ID und Secret deiner eigenen LinkedIn-App ein.

![Die drei Aktionen des Connectors in Power Automate: Create LinkedIn Post, Create LinkedIn Post (Simple) und Get User Info.](/images/PowerAutomate_CustomConnector_Aktionen.png)

## Wie richtest du die fertige Solution ein?

1. **LinkedIn-App registrieren:** Du brauchst die Produkte **Share on LinkedIn** und **Sign In with LinkedIn using OpenID Connect**. Wie das geht, steht im [Artikel](/posts/linkedin-customconnector/#welche-voraussetzungen-braucht-ihr).
2. **Solution importieren:** Lade die ZIP-Datei aus dem Ordner `solution` im [GitHub-Repo](https://github.com/TheRaccoonWay/LinkedIn-CustomConnector) und importiere sie in Power Apps.
3. **Zugangsdaten eintragen:** Öffne den Connector und trage im Reiter **Security** Client ID und Secret ein.
4. **Redirect URL übernehmen:** Kopiere die Redirect URL aus demselben Reiter in deine LinkedIn-App.
5. **Testen:** In der Solution liegt der Beispiel-Flow `LinkedInPostDemo`. Er holt die Person ID und postet öffentlich. Ändere vor dem Start den Text und den Artikel-Link und stelle **Lifecycle State** auf `DRAFT`.

## Welche Aktion nimmst du wofür?

- **Create LinkedIn Post (Simple):** Du füllst Felder aus, ohne JSON. Mit einer Artikel-URL entsteht eine Vorschaukarte.
- **Create LinkedIn Post:** Du schickst das JSON selbst mit und bestimmst den ganzen Aufbau.
- **Get User Info:** Liefert die Person ID.

## Was solltest du vorher wissen?

- **Doppelte Posts:** LinkedIn erkennt denselben Text auch dann, wenn du den ersten Post gelöscht hast. Ändere beim erneuten Senden den Text ein wenig.
- **Bilder:** Eigene Bilder kannst du noch nicht hochladen, nur Artikel-Links mit Vorschaukarte.
- **Vorschau prüfen:** Der [LinkedIn Post Inspector](https://www.linkedin.com/post-inspector/) zeigt dir, wie dein Link aussehen wird.
- **Anmeldung:** Das Zugriffstoken läuft [nach 60 Tagen](https://learn.microsoft.com/linkedin/shared/authentication/authorization-code-flow) ab. Dann meldest du die Connection neu an.
