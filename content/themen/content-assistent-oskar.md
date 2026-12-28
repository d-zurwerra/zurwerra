---
title: "Content-Assistent „Oskar“"
seotitel: "Von der Idee zum GitHub Issue mit Teams, Power Automate und KI"
description: "Eine Nachricht in Teams wird zum fertigen GitHub Issue: Power Automate fängt die Idee ab, ein Sprachmodell sortiert sie ein und prüft auf Duplikate, du bestätigst."
stufe: 3
---

> **Kurz gesagt:** Ich schreibe eine Idee in einen Teams-Kanal. Ein Flow lässt sie von einem Sprachmodell einordnen und fragt per Adaptive Card nach, ob alles passt. Danach steht sie als Issue mit den richtigen Labels in GitHub.

{{< video a55w1p-bTMc >}}

Ideen sammeln kann ich überall, Notizbücher habe ich genug. Sobald ich sie aber ordentlich einsortieren soll, ist mein Kopf schon bei der nächsten. Das übernimmt jetzt Oskar, benannt nach meinem Maskottchen.

## Was brauchst du dafür?

- einen Teams-Kanal für deine Ideen
- Power Automate, bei mir mit Premium-Lizenz
- ein Sprachmodell in Azure AI Foundry, im Video GPT-4.1 mini
- ein GitHub-Repository mit Labels

## Wie läuft es ab?

1. **Idee schreiben:** Eine neue Nachricht im Kanal startet den Flow.
2. **Prüfen, wer schreibt:** Der Flow holt sich die Details der Nachricht und macht nur weiter, wenn sie von mir ist.
3. **Vorhandene Issues holen:** So kann Oskar erkennen, ob es die Idee schon gibt.
4. **Einordnen:** Das Sprachmodell schlägt Titel, Art, Kanal und Format vor.
5. **Nachfragen:** In Teams kommt eine Adaptive Card. Ich kann das Issue erstellen, vorher anpassen oder abbrechen.
6. **Issue anlegen:** Der Flow erstellt es, weist es mir zu und setzt die Labels.

## Wie sortiere ich meine Ideen?

- **Art:** Content, Umsetzung oder beides. Muss ich etwas erst bauen, bevor ich darüber ein Video mache, ist es beides.
- **Kanal:** YouTube, Blog, LinkedIn oder Community.
- **Format:** Tutorial, Showcase oder Opinion.

Such dir deine eigenen Kategorien aus. Sie sollten zu den Labels in deinem Repository passen.

## Was tun, wenn etwas klemmt?

- **Der Trigger liefert nicht alles:** Hol dir die Details der Nachricht in einem eigenen Schritt.
- **Andere schreiben auch im Kanal:** Prüfe gleich am Anfang, von wem die Nachricht kommt. Sonst landen fremde Ideen in deinem GitHub.
- **Dieselbe Idee taucht mehrfach auf:** Gib dem Sprachmodell die vorhandenen Issues mit und ein Beispiel, woran es ein Duplikat erkennt.

## Was hat sich seit dem Video geändert?

Das Video ist vom April 2026. GPT-4.1 mini wird laut [Microsoft Learn](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) am 14. April 2027 abgeschaltet, Stand 28. Dezember 2026. Wenn du neu startest, nimm gleich ein neueres Modell.
