---
title: "Custom Connector oder MCP Server?"
seotitel: "Custom Connector oder MCP Server? Der Unterschied für Copilot Studio"
description: "Was ist der Unterschied zwischen Custom Connector und MCP Server, und wann nimmst du was? Mit Vergleich für Power Automate, Power Apps und Copilot Studio."
stufe: 3
---

> **Kurz gesagt:** Ein Custom Connector macht eine API für Power Apps, Power Automate und Copilot Studio nutzbar. Du legst jede Aktion selbst fest. Ein MCP Server stellt einem KI-Agenten Werkzeuge bereit, die der Agent selbst erkennt und auswählt.

{{< video LCyUPY8bnFM >}}

## Was ist der Unterschied?

| | Custom Connector | MCP Server |
|---|---|---|
| **Wofür** | Flows, Apps und Agenten | KI-Agenten |
| **Wer wählt die Aktion aus?** | du im Flow oder in der App, in Copilot Studio der Agent | der Agent |
| **Updates** | neue Aktionen trägst du selbst nach | neue Werkzeuge erkennt der Agent automatisch |
| **Betrieb** | kein eigener Server nötig | muss irgendwo laufen, zum Beispiel in Azure Container Apps |

## Wann nimmst du was?

- **Es gibt schon einen fertigen Connector:** Nimm den.
- **Du willst eine API in einem Flow oder einer App nutzen:** Custom Connector.
- **Mehrere Agenten sollen dieselben Werkzeuge nutzen, oder die API ändert sich oft:** MCP Server.

Beides zusammen geht auch: Copilot Studio bindet MCP Server technisch über Connectors an. Deshalb gelten deine Datenrichtlinien für Connectors auch dort.

Die Empfehlungen decken sich mit denen von [Microsoft Learn](https://learn.microsoft.com/microsoft-copilot-studio/guidance/extend-with-model-context-protocol), Stand Dezember 2026.

## Wie baust du das selbst?

- **Custom Connector:** [LinkedIn-Posts mit Power Automate erstellen](/posts/linkedin-customconnector/)
- **MCP Server für Microsoft 365:** [M365 MCP Server selbst hosten](/posts/m365-mcp-server-oauth/)
- **MCP Server für GitHub:** [GitHub MCP Server selbst hosten](/posts/github-mcp-server/)
