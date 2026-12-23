---
title: "M365 MCP Server"
seotitel: "M365 MCP Server mit 26 Tools für Copilot Studio"
description: "MCP Server für Copilot Studio mit 26 Werkzeugen für Teams, SharePoint, Planner und Gruppen. Läuft in Azure Container Apps, Code auf GitHub."
weight: 3
repo: https://github.com/TheRaccoonWay/mcp-m365-graph-server
kann:
  - "Verbindet Copilot Studio per OAuth mit Microsoft 365"
  - "Meldet sich per Managed Identity an der Graph API an"
  - "Läuft in Azure Container Apps"
braucht:
  - "Microsoft-365-Tenant mit Global Admin"
  - "Azure Subscription"
  - "Copilot-Studio-Lizenz"
  - "GitHub-Account"
videos: ["1HfDlisvlsc"]
artikel: /posts/M365-MCP-Server-OAUTH
---

> **Kurz gesagt:** Der Server gibt deinem Copilot Studio Agent 26 Tools für Microsoft 365. Damit legt er Gruppen und Teams an, pflegt Planner-Aufgaben und füllt SharePoint-Listen. Du betreibst ihn selbst in Azure Container Apps.

![Die Tools des M365 MCP Servers in Copilot Studio, zum Beispiel get_m365_groups, add_group_member und find_user.](/images/M365MCP_Tools_Ausschnitt.png)

## Was kann dein Agent damit tun?

- **Gruppen und Personen:** Gruppen anlegen und auflisten, Owner und Mitglieder hinzufügen, Personen suchen
- **Teams:** eine Gruppe zum Team machen, Channels anlegen, Mitglieder verwalten, Chats starten und Nachrichten senden
- **Planner:** Pläne, Buckets und Aufgaben anlegen, Aufgaben lesen und ändern
- **SharePoint:** Sites finden, Listen anlegen, Einträge lesen und schreiben

> **Wichtig:** Der Server arbeitet mit eigenen Rechten im ganzen Tenant, nicht mit denen der Person im Chat. Gib den Agent nur Leuten frei, die Gruppen und Teams verwalten dürfen.

## Wo fängst du an?

Forke zuerst das [GitHub-Repo](https://github.com/TheRaccoonWay/mcp-m365-graph-server), denn das fertige Container-Image ist privat. GitHub Actions baut dir dein eigenes. Die Schritte danach stehen im Artikel, in der [Reihenfolge, die funktioniert](/posts/m365-mcp-server-oauth/#in-welcher-reihenfolge-geht-ihr-vor).

## Was musst du später erneuern?

- **Client Secret für Copilot Studio:** spätestens nach 24 Monaten
- **Classic PAT für das Container-Image:** je nachdem, welche Laufzeit du gewählt hast

Bei der Anmeldung an der Graph API läuft nichts ab, das übernimmt die Managed Identity. Hakt etwas, hilft die [Fehlerliste im Artikel](/posts/m365-mcp-server-oauth/#typische-fehler-und-ihre-lösung).
