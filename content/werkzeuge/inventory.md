---
title: "Environment Inventory"
seotitel: "Power-Platform-Umgebungen inventarisieren und sichern"
description: "Kostenloses Tool: alle Power-Platform-Umgebungen und Solutions eines Tenants auflisten, in Azure DevOps sichern und wiederherstellen."
weight: 1
repo: https://github.com/TheRaccoonWay/powerplatform-environment-inventory
kann:
  - "Listet Umgebungen mit Typ, Managed-Status, Ersteller und Solutions"
  - "Findet lose Objekte außerhalb von Solutions"
  - "Sichert ausgewählte Solutions in ein Azure-DevOps-Repo"
  - "Stellt gesicherte Solutions wieder her"
braucht:
  - "Azure DevOps"
  - "App Registration als Power-Platform-Management-App"
  - "SharePoint-Site für die Listen"
  - "Einen Admin, der die App registriert und den Berechtigungen zustimmt"
videos: ["Q5FDbX8fue4", "X47vhIWzVwI"]
---

> **Kurz gesagt:** Eine Pipeline in Azure DevOps schreibt deine Power-Platform-Umgebungen und ihre Solutions in zwei SharePoint-Listen. Dort wählst du aus, welche Solutions du sichern willst. Zwei weitere Pipelines legen sie im Repo ab und spielen sie bei Bedarf zurück.

![Ablauf in fünf Schritten: Setup Lists legt die Listen an, Run Inventory füllt sie, du prüfst die Liste und wählst, was gesichert wird, Run Backup sichert ins Repo, Run Restore spielt zurück.](/images/Inventory_Ablauf.png)

## Wie startest du mit dem Inventar?

Für den ersten Blick auf deine Umgebungen brauchst du noch keine SharePoint-Listen. Nimm am besten einen Test-Tenant.

1. **App registrieren:** Lege in Entra ID eine App Registration mit Client Secret an. Ein Administrator macht sie zur Power-Platform-Management-App: `pac admin application register --application-id <ClientId>`
2. **Zugangsdaten ablegen:** Erstelle in Azure DevOps unter **Pipelines › Library** die Variable Group `Inventory-Secrets` mit `TenantId`, `ClientId` und `ClientSecret`. Das `ClientSecret` markierst du als Secret.
3. **Pipeline anlegen:** Kopiere die YAML-Dateien aus dem [GitHub-Repo](https://github.com/TheRaccoonWay/powerplatform-environment-inventory) in dein Azure-DevOps-Repo. Lege aus `/pipelines/inventory.yml` eine Pipeline an und nenne sie `Run Inventory`.
4. **Probelauf starten:** Schalte `dryRun` ein und starte die Pipeline. Deine Umgebungen stehen danach im Log und in der Datei `inventory.json`. In SharePoint schreibt die Pipeline dabei nichts.

## Wie kommen die Daten in die SharePoint-Listen?

1. **Berechtigungen ergänzen:** Gib der App in Microsoft Graph `Sites.Selected` und `User.Read.All`, beide als Application-Berechtigung mit Admin-Zustimmung. Auf der SharePoint-Site braucht sie die Rolle `manage`. Den passenden Aufruf für den Graph Explorer findest du in der [README](https://github.com/TheRaccoonWay/powerplatform-environment-inventory#voraussetzung-site-berechtigung-manage).
2. **Site eintragen:** Ergänze in der Variable Group die `SiteId` im Format `hostname,site-collection-guid,web-guid`.
3. **Listen anlegen:** Lege aus `/pipelines/setup-lists.yml` eine zweite Pipeline an. Starte sie erst mit `dryRun`, dann ohne.
4. **Inventar füllen:** Starte `Run Inventory` ohne `dryRun`. Danach stehen deine Umgebungen in der Liste `Environments` und die Solutions in der Liste `Solutions`.

Backup und Restore richtest du danach ein. Beide Pipelines brauchen eigene Rechte in Azure DevOps, die [README](https://github.com/TheRaccoonWay/powerplatform-environment-inventory#einrichtung) führt sie in Schritt 6 und 7 auf.

## Was tun, wenn etwas klemmt?

- **`Setup Lists` endet mit `403 accessDenied`:** Die App hat auf der Site nur `write`. Zum Anlegen der Listen braucht sie `manage`, danach reicht `write` wieder.
- **Eine Umgebung zeigt „Kein Zugriff“:** Setze in der Liste `Environments` die Zugriffsentscheidung auf „Freigeben“. Der nächste Lauf legt die App dort als Application User mit der Rolle System Administrator an.
- **Eine Solution springt von „Sichern“ auf „Nicht sichern“:** Sie ist managed und lässt sich nicht exportieren. Sichere die unmanaged Quelle in der Entwicklungsumgebung.
- **Nach dem Restore startet das Inventar nicht:** Die Pipeline heißt nicht `Run Inventory` oder dem Build Service fehlen Rechte. Einen anderen Namen trägst du als `InventoryPipeline` in die Variable Group ein.

> **Wichtig:** Im Backup stehen auch die Werte deiner Umgebungsvariablen. Gib das Repo nur Leuten frei, die auch in die Umgebungen dürfen.

## Was hat sich seit Teil 1 geändert?

Stand 4. Dezember 2026:

- Backup und Restore sind dazugekommen, beides zeige ich in Teil 2.
- In `inventory.yml` gibt es statt `writeToLists` jetzt `dryRun`. Eingeschaltet schreibt die Pipeline nichts in die Listen.
- Nutzt du schon eine ältere Version? Dann lass nach dem Update `Setup Lists` noch einmal laufen, damit fehlende Spalten dazukommen.
