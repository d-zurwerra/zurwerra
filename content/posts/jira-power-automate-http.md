---
title: 'Jira trifft Power Automate – wenn der Standard Connector nicht reicht'
date: '2026-03-24'
lastmod: 2026-12-23
draft: false
stufe: 3
seotitel: 'Jira Forms mit Power Automate auslesen'
description: 'Der Jira Connector in Power Automate kennt keine Forms. So liest du Formulare per HTTP Request über die REST API aus, mit Praxisbeispiel.'
tags: ['Power Automate', 'Jira', 'HTTP Request', 'Tutorial', 'API']
categories: ['Power Platform']
cover:
  image: 'https://the-raccoon-way.de/images/Artikel_Jira_Oskar.jpg'
  alt: 'Jira trifft Power Automate'
  hiddenInList: true
---

> **Kurz gesagt:** Der Jira Connector in Power Automate kennt keine Forms. Die Antworten aus einem Jira-Formular liest du deshalb per HTTP Request über die REST API aus: erst die ID der Form zum Ticket abrufen, dann mit dieser ID die Antworten. Für die Anmeldung reichen dein Jira-Username und ein API-Token.

Stell dir vor, du hast in deinem Unternehmen schon einen automatisierten Prozess, um ein Teams Team zu erstellen. Du füllst ein Jira-Ticket mit ein paar Angaben aus, jemand genehmigt den Vorgang per Approval, und wenig später steht das Teams Team bereit.

Wie cool ist das denn?

Bei meinem Kunden gab es genau das bereits. Dann kam eine erweiterte Anforderung dazu, die wir mit Power Automate und einer Azure Function umgesetzt haben.

# Was sollte der Flow können?

Wenn für das Team "Projektmanagement" als Vorlage ausgewählt wurde, sollen weitere Schritte folgen:

- SharePoint Site nach Vorlage erstellen
- Ordner und Dokumente in die neue SharePoint Site kopieren
- Planner und zugehörige Buckets erstellen
- Webparts auf die neuen Ordner bzw. Dokumente verweisen lassen

Bislang hat ein Admin diese Schritte erledigt, sobald das Team erstellt war. Das hat den Admin Zeit gekostet und den ganzen Prozess verzögert.

Auf Kundenseite gibt es jetzt eine Azure Function, die diese Schritte abdeckt. Ihr Trigger ist ein HTTP Request, über den der Flow die Group ID des neuen Teams mitgibt. Der Flow muss also nur noch erfahren, dass ein neues Ticket zur Bearbeitung vorliegt.

> **Hinweis:** Auf die Azure Function gehe ich in einem späteren Post genauer ein.

# Warum reicht der Jira Connector nicht?

Die Info zum Start (inkl. der GUID) muss von Jira kommen. Also habe ich mir angeschaut, wo die Info im Ticket steht und was Power Automate im Standard hergibt.

Jira kann eigene Formulare erstellen und mit diesen arbeiten. In Jira sieht das so aus:

![Jira Form, in dem Vorlage, Besitzer etc. abgefragt werden](/images/Pasted_image_20260324143213.png "Screenshot Jira Form")

Das ist grossartig für standardisierte Eingaben, aber hinderlich, wenn du die Informationen per Jira Connector in Power Automate auslesen willst. Der Connector kennt nämlich keine Forms.

Daher bin ich einen anderen Weg gegangen: Jira bietet eine REST API an, und die hat mir zur Lösung verholfen. Wenn auch nicht mit einem Klick, aber das wäre ja langweilig, oder?

# Welche Voraussetzungen brauchst du?

- Einen Jira-Account mit Zugriff auf die Tickets und ihre Formulare
- Ein API-Token für diesen Account (im Flow nenne ich es Secret, das Anlegen zeige ich in Schritt 2)
- Die URL eurer Jira-Instanz und die Cloud ID
- Power Automate mit einer Lizenz für Premium Connectors, denn die [HTTP-Aktion ist Premium](https://learn.microsoft.com/sharepoint/dev/business-apps/power-automate/guidance/migrate-from-classic-workflows-to-power-automate-flows)

# Schritt 1: Scheduled Flow anlegen

Zum Start erstelle ich einen scheduled Flow, der täglich um 9 Uhr losläuft.

# Schritt 2: API-Token in Jira erstellen

Wenn ich per REST API auf Jira zugreifen will, benötige ich ein Secret, in Jira heisst es API-Token. Dazu gehe ich in meine Accountsettings, wechsle in den Reiter **Security** und erstelle mir dort ein neues Token.

![Secret Erstellung über Jira, Accountsettings und Security](/images/Pasted_image_20260323192214.png "Screenshot Secret für Jira")

# Schritt 3: Variablen im Flow definieren

Username und Secret lege ich im Power Automate Flow als Variablen an, damit ich sie nicht an x Stellen eingeben und ggf. ändern muss.

Die URL der REST-Gegenseite (https://contoso.atlassian.net/rest/servicedeskapi) und die Cloud ID benötige ich ebenfalls häufiger, daher definiere ich sie gleich mit:

![Vier Variablen im Flow: vJiraSecret, vJiraUsername, vJiraURL und vJiraCloudID](/images/Pasted_image_20260323192333.png "Screenshot VariablenDefinition")

# Schritt 4: Alle offenen Tickets abrufen

Jedes Teams- (und damit Projektmanagement-) Ticket hat den gleichen Betreff und landet im gleichen Team. Ich rufe also alle Tickets in unserem Team ab, die den Betreff 'Microsoft Teams erstellen' haben und noch nicht auf dem Status 'done' sind.

![POST JiraURL/search/jql](/images/Pasted_image_20260323192709.png "Screenshot URI und Method zum Ticket Abruf")

![Body zum Ticketabruf](/images/Pasted_image_20260323192729.png "Screenshot Body zum Ticketabruf")

Die Authentifizierung läuft bei allen HTTP-Aktionen über Basic Auth:

![BasicAuthentifizierung mit Jira Usernamen und Secret](/images/Pasted_image_20260323192801.png "Screenshot Authentifizierung")

Die Antwort auf diese Aktion parse ich, damit die nachfolgenden Schritte einfacher werden:

![Parse Ergebnis aus dem HTTP Request](/images/Pasted_image_20260323192958.png "Screenshot Parse HTTP Body")

# Schritt 5: Wie liest du die Antworten aus einer Jira Form aus?

Ich benötige nur die Tickets, bei denen als Vorlage Projektmanagement ausgewählt ist. Diese Info steht in der Jira Form und nicht direkt im Ticket. Um an die Antworten zu kommen, brauche ich die ID der verwendeten Form. Das sind zwei Abfragen.

Zuerst rufe ich die ID der Form ab:

![URI auf Jira/forms/cloud/CloudID/issue/key/form](/images/Pasted_image_20260323193033.png "Screenshot Abruf Form ID")

Dann lese ich mit dieser ID die Antworten aus:

![GET auf Jira/forms/cloud/CloudID/issue/key/form/FormID/format/answers](/images/Pasted_image_20260323193112.png "Screenshot Get Forms Answer")

# Schritt 6: Auf die Vorlage Projektmanagement filtern

Die Antworten gehe ich nacheinander durch und prüfe, ob das Ticket die Vorlage "Projektmanagement" hat. Bei mir sieht das so aus:

![Condition, in der geprüft wird, ob als Antwort "Projektmanagement" steht](/images/Pasted_image_20260323193215.png "Screenshot Condition template = Projektmanagement")

```bash
body('Filter_array:_Answers')[0]['answer']
```

Falls ja, mache ich im Flow weiter. Alle anderen Tickets ignoriere ich.

# Schritt 7: Approval prüfen

Ein fester Personenkreis muss jedes Ticket erst approven, bevor das Team erstellt werden kann. Wenn kein Approval vorliegt, interessiert mich das Ticket also ebenfalls nicht.

Das Approval steht in meinem Fall in den Ticketinformationen, die ich so abrufe:

![Tickets abrufen mit GET JiraURL/issue/key](/images/Pasted_image_20260323194017.png "Screenshot Ticket Infos abrufen")

In der Antwort steht die Approval-Information in einem Customfield, bei mir `customfield_10045`. Welches es bei dir ist, kannst du vorab auslesen.

```bash
body('HTTP:_GET_Ticket_Infos')['fields']['customfield_10045'][0]['finalDecision']
```

Wenn hier 'approved' steht, darf das zugehörige Team erstellt werden. Das prüfe ich über eine Condition:

![Condition, ob Final Decision (Code oben) = approved ist](/images/Pasted_image_20260323194550.png "Screenshot Approval")

# Schritt 8: Die GUID des Teams aus den Kommentaren lesen

Nach dem Approval erstellt ein bereits vorhandener Prozess das Teams Team. Er arbeitet in drei Schritten und notiert jeden davon in Jira als Kommentar.

## Kommentar 1: Prüfung der Eingaben

Zuerst prüft der Prozess, ob die E-Mail-Adressen korrekt sind, ob die User interne User sind und ob Owner und Co-Owner unterschiedliche User sind. In Jira sieht das so aus:

![Rückinfo zur Auswertung der genannten Punkte in einem Kommentar gegliedert. Hinter jedem OK ist ein grüner Haken](/images/Pasted_image_20260324144948.png "Screenshot Formular Check")

## Kommentar 2: Das Team wird erstellt

Den Namen des Teams übernimmt der Prozess aus dem Formular und ergänzt ihn für die M365-Gruppe um das Standortkürzel. Der Kommentar dazu:

![Rückinfo, dass das Team erstellt wird](/images/Pasted_image_20260324145229.png "Screenshot Team wird erstellt")

## Kommentar 3: Das Team ist fertig

Wenn das Team bzw. die M365-Gruppe erstellt ist, kommt ein letzter Kommentar mit zwei wichtigen Punkten:

- die Info, dass der Prozess erfolgreich durchgelaufen ist
- die ID der M365-Gruppe

![Team erfolgreich erstellt. Inkl. Angaben zu ID, Displayname, Description etc.](/images/Pasted_image_20260324145605.png "Screenshot Team erstellt")

Diesen Kommentar brauche ich für das weitere Vorgehen.

## Den Kommentar in Power Automate auswerten

Die Kommentare stecken schon in den Ticket-Infos aus Schritt 7, ich muss sie nur noch aussortieren.

Zuerst prüfe ich, ob der Titel des Kommentars "PROCESSING SUCCESS: Finished to create team" lautet. Dann weiss ich, dass ich beim richtigen Kommentar bin.

![Condition, um zu prüfen, ob im Kommentartitel "Processing success, Finished to create team" enthalten ist](/images/Pasted_image_20260324150201.png "Screenshot Condition Finished to create team")

Danach ersetze ich überflüssige Zeichen:

![Ersetzen von Sonderzeichen, zum weiteren Verarbeiten](/images/Pasted_image_20260324150242.png "Screenshot Replace Sonderzeichen")

Zum Schluss parse ich das JSON (nicht zwingend notwendig):

![Parse Json aus dem letzten Schritt](/images/Pasted_image_20260324150329.png "Screenshot Parse Json")

Und schon habe ich die GUID aus dem Parse JSON und kann sie für alles Weitere verwenden.

# Typische Fehler und ihre Lösung

## Warum zeigt der Jira Connector die Formularantworten nicht an?

Der Connector kennt keine Forms. **Lösung:** Die Antworten per HTTP-Aktion über die REST API abrufen (Schritt 5).

## Warum finde ich die Antworten nicht im Ticket?

Sie liegen in der Form und nicht in den Ticketinformationen. **Lösung:** Zuerst die ID der Form zum Ticket abrufen und mit dieser ID die Antworten über `/form/FormID/format/answers` holen.

## Warum lässt sich der Kommentar nicht als JSON parsen?

Im Kommentar stecken überflüssige Zeichen. **Lösung:** Diese Zeichen vor dem Parsen ersetzen (Schritt 8).

## Warum klappt die Anmeldung plötzlich nicht mehr?

API-Tokens laufen bei Atlassian [nach 1 bis 365 Tagen ab](https://support.atlassian.com/atlassian-account/docs/manage-api-tokens-for-your-atlassian-account/), je nachdem, was du beim Anlegen einstellst. **Lösung:** Ein neues Token erstellen und in der Variable im Flow eintragen. Notier dir das Ablaufdatum am besten gleich.

# Wie geht es weiter?

Mit der GUID rufen wir eine Azure Function auf, die die weiteren Schritte übernimmt. Dieser Teil kommt in einem weiteren Blogartikel dran. Seid gespannt!

Auch LinkedIn hat eine API, die du aus Power Automate ansprechen kannst. Wie du dafür einen eigenen Connector baust, liest du unter [LinkedIn-Posts mit Power Automate erstellen](/posts/linkedin-customconnector/).

Und wie immer gilt: Wer Fragen, Anregungen oder Wünsche hat, gerne her damit!
