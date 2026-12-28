---
title: "KI-Agent als Lernpartner"
seotitel: "Lernassistent mit Copilot bauen: KI-Agent für die Prüfung"
description: "So baust du in Microsoft 365 Copilot einen Lernassistenten, der dich mit deinen eigenen Unterlagen abfragt und jede Antwort begründet. Mit Aufbau und Stolpersteinen."
stufe: 1
---

> **Kurz gesagt:** Du legst direkt in Copilot einen Agenten an, lädst deine Schulungsunterlagen hoch und beschreibst, wie er dich abfragen soll. Meiner für die PRINCE2-Foundation-Prüfung war in rund einer halben Stunde fertig, mit Testen.

{{< video DJ8GEC1cYsc >}}

Nur Lerninhalte durchackern und Probeprüfungen machen, das reicht mir nicht. Nach ein paar Runden weiß ich auswendig, welche Antwort zu welcher Frage gehört. Der Agent stellt mir deshalb auch eigene Fragen aus den Unterlagen.

## Was brauchst du dafür?

- Microsoft 365 Copilot mit der Möglichkeit, eigene Agenten anzulegen
- deine Lernunterlagen als Dateien
- eine Idee, wie du abgefragt werden willst

## Was kann der Agent?

- **Quiz:** Er stellt eine Multiple-Choice-Frage nach der anderen und wartet auf deine Antwort. Danach erklärt er, warum sie richtig ist und warum die anderen falsch sind.
- **Erklären:** Du fragst nach einem Begriff, zum Beispiel „Was ist ein Business Case?“. Er erklärt ihn aus den Unterlagen.
- **Freie Fragen:** Du fragst einfach drauflos, zum Beispiel zur Prüfung.

## Wie baust du ihn?

1. Lege in Copilot einen neuen Agenten an und gib ihm einen Namen, den andere leicht finden.
2. Schreib die Anweisungen. Wenn dir das nicht liegt, lass dir von einer KI helfen. Ich habe meine mit Claude erstellt.
3. Lade deine Unterlagen als Wissensquelle hoch.
4. Gib ein paar Startfragen vor.
5. Teste ihn, passe die Anweisungen an und teste nochmal.

Diese Regeln haben bei mir den Unterschied gemacht:

- Immer nur eine Frage stellen und auf die Antwort warten.
- Vorher nach dem Schwierigkeitsgrad fragen: einfach, mittel, schwer oder gemischt.
- Keine Hinweise geben.
- Offizielle Fragen und selbst ausgedachte Übungsfragen kennzeichnen.
- Sagen, wenn in den Unterlagen nichts dazu steht.

## Was tun, wenn etwas klemmt?

- **Der Agent verrät die Lösung:** Bei mir war die richtige Antwort plötzlich fett gedruckt. Schreib in die Anweisungen, dass alle Antworten gleich formatiert sein sollen.
- **Die erste Frage dauert ewig:** Mit verlinkten Dateien aus SharePoint war meiner deutlich langsamer. Hochgeladen ging es schneller.
- **Er antwortet aus allgemeinem Wissen:** Schalte in den Einstellungen „Only use specified sources“ ein. Ganz abstellen lässt sich allgemeines Wissen dort laut [Microsoft Learn](https://learn.microsoft.com/microsoft-365/copilot/extensibility/agent-builder-add-knowledge) nicht.

> **Vor dem Teilen:** Wer den Agenten nutzen darf, bekommt auch Antworten aus deinen hochgeladenen Dateien. Meinen habe ich deshalb nur für die Leute aus dem Kurs freigegeben, die die Unterlagen ohnehin hatten.
