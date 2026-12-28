---
title: "Copilot Cowork aktivieren"
seotitel: "Copilot Cowork aktivieren: Was tun, wenn es nicht angezeigt wird?"
description: "Copilot Cowork wird nicht angezeigt? So schaltest du es im Microsoft 365 Admin Center frei, mit Abrechnung, Ausgabenrichtlinie und Anthropic-Modellen in der EU."
stufe: 1
---

> **Kurz gesagt:** Cowork taucht nicht von allein auf. Du brauchst eine Copilot-Lizenz, die nutzungsbasierte Abrechnung und eine Ausgabenrichtlinie, in der Cowork ausgewählt ist und in der du selbst enthalten bist.

> **Achtung, Stand Dezember 2026:** Das Video ist vom Juni und zeigt den Weg über das Frontier-Programm. Freigeschaltet wird Cowork inzwischen anders, die Schritte hier sind aktuell.

{{< video YFCJedK24vg >}}

Im Video siehst du außerdem, wie Cowork im Alltag arbeitet: Mails organisieren, Termine planen und wann es dich vorher um Erlaubnis fragt.

## Was brauchst du dafür?

- eine Microsoft-365-Copilot-Lizenz pro User
- ein Azure-Abonnement oder Copilot Credits für die Abrechnung
- für die Einrichtung die Rolle Global Administrator oder Billing Administrator

## Wie schaltest du Cowork frei?

1. Öffne im Microsoft 365 Admin Center **Copilot › Cost Management**.
2. Beim ersten Mal wählst du **Get Started**, legst die Abrechnung fest und setzt ein Limit pro Monat.
3. Lege unter **Configuration** mit **+ Add spending policy** eine Ausgabenrichtlinie an.
4. Wähle aus, für welche User oder Gruppen sie gilt.
5. Wähle bei den Diensten **Cowork** aus und speichere.

Cowork wird nach Verbrauch abgerechnet. Setz deshalb auch ein Limit pro User.

## Was ist in der EU anders?

Die Modelle von Anthropic sind in der EU, der EFTA und in Großbritannien standardmäßig aus. Du schaltest sie unter **Copilot › Settings › AI providers operating as Microsoft subprocessors** ein. Kläre das vorher mit eurem Datenschutz, denn die Verarbeitung liegt laut Microsoft außerhalb der EU-Datengrenze.

Für den Zugang zu Cowork selbst ist das nicht nötig. Ohne Anthropic nutzt Cowork die anderen Modelle, die ihr erlaubt habt.

## Was tun, wenn Cowork nicht auftaucht?

- **Du bist Admin und siehst es trotzdem nicht:** Dein eigener Account muss auch in der Ausgabenrichtlinie sein. Der gleiche Fehler ist im Video mit dem Frontier-Programm zu sehen.
- **Du kannst Cowork nur anfragen:** Dann ist es sichtbar, aber für dich gibt es noch keine Ausgabenrichtlinie.
- **Du hast den Eintrag „Cowork“ unter Agents › All Agents freigegeben:** Das hat keine Wirkung mehr. Es zählt nur noch die Ausgabenrichtlinie.

## Was hat sich seit dem Video geändert?

Stand 23. Dezember 2026, laut [Microsoft Learn](https://learn.microsoft.com/copilot/cowork/cowork-admin-governance):

- Cowork ist allgemein verfügbar, das Frontier-Programm brauchst du dafür nicht mehr.
- Den Zugang steuerst du über Ausgabenrichtlinien und nicht mehr über den Agenten-Eintrag.
- Ein niedriges Limit sperrt niemanden aus. Willst du jemandem den Zugang nehmen, muss die Person aus jeder Richtlinie mit Cowork raus.
