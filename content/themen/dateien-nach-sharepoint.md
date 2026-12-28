---
title: "Dateien nach SharePoint bringen"
seotitel: "Dateien nach SharePoint bringen: Dateianforderung und Power Apps"
description: "Zwei Wege, wie Dateien automatisch in SharePoint landen: von Externen ohne Gastzugang per Dateianforderung und aus Power Apps als Anhang per Flow."
stufe: 1
---

> **Kurz gesagt:** Sollen Externe dir etwas schicken, nimm „Dateien anfordern“ in SharePoint. Den Link dafür kann ein Flow automatisch erstellen und verschicken. Kommt die Datei aus einer Power App, legst du erst den Listeneintrag an und reichst den Anhang danach per Flow nach.

## Wie bekommst du Dateien von Externen, ohne Gastzugang?

{{< video M4-AMqKbygM >}}

Microsoft Forms hilft hier nicht weiter: Sobald ein Formular für nicht angemeldete User offen ist, gibt es keinen Dateiupload mehr. „Dateien anfordern“ ist dagegen ein Standard-Feature von OneDrive und SharePoint. Wer den Link hat, kann hochladen, sieht aber nicht, was sonst im Ordner liegt.

**Von Hand**

1. Lege einen Transferordner an.
2. Wähle für den Ordner „Dateien anfordern“ und kopiere den Link.
3. Teste ihn in einem Inkognito-Fenster.

**Automatisch**

1. Jemand füllt ein Microsoft-Forms-Formular aus.
2. Ein Flow holt die Antworten mit „Get response details“.
3. Ein HTTP-Request erstellt den Link, mit dem Typ „Create Only“ und dem Scope „Anonymous“.
4. Der Flow verschickt den Link per Mail.

Für den automatischen Weg brauchst du Power Automate Premium.

> **Wichtig:** Der Link-Typ im HTTP-Request ist nicht offiziell dokumentiert. Bei mir funktioniert er, Microsoft kann ihn aber jederzeit ändern.

## Wie kommt ein Anhang aus Power Apps nach SharePoint?

{{< video Zr7Jym2LM2Y >}}

Normalerweise bindest du das Attachment-Control in ein Formular ein und schickst es mit ab. Willst du mit der Datei später noch mehr machen, gehst du besser in zwei Schritten vor. Im Video zeige ich das mit einer Audioaufnahme:

1. Nimm das Audio in der Canvas App mit dem Mikrofon-Control auf.
2. Lege zuerst den Eintrag in der SharePoint-Liste an und merke dir seine ID.
3. Wandle die Datei in Base64 um.
4. Übergib sie an einen Flow, der sie als Anhang am Eintrag speichert.

Wie du die Aufnahme danach auswertest, zeige ich in [einem eigenen Video](https://www.youtube.com/watch?v=9E-CrDE9-6c).

## Was tun, wenn etwas klemmt?

- **„Dateien anfordern“ fehlt oder Externe können nichts hochladen:** Im SharePoint Admin Center müssen unter **Policies › Sharing** Links vom Typ „Jeder“ erlaubt sein, und zwar für Ordner mit Rechten zum Hochladen. Details stehen bei [Microsoft Learn](https://learn.microsoft.com/sharepoint/enable-file-requests).
- **„Anonymous“ klingt nach anonymem Upload:** Das ist nur die technische Bezeichnung. Es heißt, dass sich niemand anmelden muss.
- **In der Power App verschwinden Formeln oder die Connection References stellen sich quer:** Das ist mir in der Demo auch passiert. Ich habe es im Video gelassen, damit du siehst, wie ich es wieder repariere.
