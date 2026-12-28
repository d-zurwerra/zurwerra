---
title: "Dev-Umgebungen: vom Antrag bis Prod"
seotitel: "Power Platform Dev-Umgebungen automatisieren: vom Antrag bis Prod"
description: "Wie du Power-Platform-Entwicklungsumgebungen per Formular anfragen lässt, automatisch erstellst und Solutions per Azure-DevOps-Pipeline nach Test und Prod bringst."
stufe: 2
---

> **Kurz gesagt:** Ein Microsoft-Forms-Formular nimmt die Anfrage an, Power Automate prüft die Lizenz, und eine Azure-DevOps-Pipeline erstellt die Umgebung mit eigenem Publisher und Standard-Solution. Eine weitere Pipeline bringt die fertige Solution erst nach Test und dann nach Prod.

> **Achtung, Stand Dezember 2026:** Neue unmanaged Dev-Umgebungen lassen sich nicht mehr anlegen, Schritt 1 und 2 funktionieren so nicht mehr. [Was das für dich heißt](#was-hat-sich-seit-den-videos-geändert)

## Was brauchst du dafür?

- Microsoft Forms, Power Automate und eine SharePoint-Liste für die Anfragen
- eine M365-Gruppe, über die die Lizenz zugewiesen wird
- Azure DevOps mit einem Windows-Agent für die Pipelines
- eine App-Registrierung mit Secret

Eine Premium-Lizenz für Power Automate brauchst du nicht, weil die Pipeline die Umgebung erstellt und nicht der Flow.

## Wie läuft es ab?

### 1. Umgebung anfragen

{{< video FDDIJ4dEXkA >}}

- Das Formular fragt nur zwei Dinge ab: Verwendungszweck und geschätzte Nutzungsdauer.
- Jede Anfrage landet in der SharePoint-Liste, mit Status und Ablaufdatum.
- Fehlt die Lizenz, nimmt der Flow den User in die M365-Gruppe auf.

### 2. Umgebung erstellen

{{< video PxtiF7lweP0 >}}

- Die Pipeline startet nachts oder von Hand und nimmt nur Einträge mit dem Status `Ready for Provisioning`.
- `pac admin create` legt die Umgebung an, mit Namenskonvention und passender Region.
- Ablaufdatum und Environment-URL schreibt sie zurück in die Liste.

### 3. Publisher, Prefix und Standard-Solution setzen

{{< video 4W3kkFbptEo >}}

- Jeder User bekommt einen eigenen Publisher, der Prefix kommt aus der Personalnummer.
- Eine leere Solution wird als Preferred Solution gesetzt. So landet auch alles in einer exportierbaren Solution, wenn jemand nicht daran denkt.
- Die Umgebung wird automatisch einer Environment Group zugeordnet.

### 4. Solution nach Test und Prod bringen

{{< video X56HczbZ0_A >}}

- Die Pipeline zählt die Version hoch, exportiert die Solution und legt sie entpackt im Azure Repo ab.
- Test und Prod bekommen sie immer als Managed Solution.
- Nach Prod kommt nur, was in genau dieser Version schon in Test war.

## Was tun, wenn etwas klemmt?

- **Die Pipeline kann in Test oder Prod nichts importieren:** Die App-Registrierung muss dort als Application User hinterlegt sein.
- **Beim Anlegen der Umgebung wird die Sprache abgelehnt:** `German` funktioniert nicht, es muss `Deutsch` heißen.
- **Die Region lässt sich nicht richtig auswählen:** Das war ein Fehler in der Marketplace-Extension. Gelöst habe ich es mit der aktuellsten Version, direkt über die CLI installiert.
- **Die Lizenz ist noch nicht da, wenn es weitergeht:** Bau im Flow eine kurze Verzögerung ein.

## Was hat sich seit den Videos geändert?

Microsoft schafft die unmanaged Dev-Umgebungen ab. Das betrifft Schritt 1 und 2: So wie in den Videos gezeigt, bekommst du darüber keine neue Umgebung mehr.

Das ist der Stand vom 23. Dezember 2026, laut [Microsoft Learn](https://learn.microsoft.com/power-platform/important-changes-coming#deprecation-of-unmanaged-developer-environments-and-the-power-apps-developer-plan):

- **Seit 15. November 2026** lassen sich keine neuen unmanaged Dev-Umgebungen mehr anlegen, auch nicht über die CLI.
- **Seit 15. Dezember 2026** werden vorhandene als „Suspended“ markiert. Sie laufen vorerst weiter.
- **Ab 15. Januar 2027** werden sie gelöscht. Ein Admin kann sie noch 28 Tage lang wiederherstellen.
- Künftig kann jeder User nur noch **eine** Dev-Umgebung anlegen statt drei, und die muss managed sein. Dafür reicht der kostenlose Developer Plan nicht.

### Was kannst du stattdessen nutzen?

In den Raccoon News #1 erkläre ich, wen die Änderung trifft und welche Alternativen du hast: Managed Dev-Umgebungen, Sandboxes, Trials oder als Notbehelf die Default-Umgebung. Das Video ist vom 31. Oktober, bei den Terminen gilt die Liste oben.

{{< video E4-vmfiCn_k >}}

### Wie geht es mit der Reihe weiter?

Den Ablauf aus den Videos habe ich nicht umgebaut. Wegen der Änderung habe ich stattdessen das [Environment Inventory](/werkzeuge/inventory/) gestartet, das dir zeigt, welche Umgebungen und Solutions du überhaupt hast. Der Weg vom Antrag bis Prod kommt dort später wieder dazu.
