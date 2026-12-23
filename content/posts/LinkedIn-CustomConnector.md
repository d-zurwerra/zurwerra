---
title: 'LinkedIn-Posts mit Power Automate erstellen: Custom Connector selbst bauen'
date: 2026-03-04
lastmod: 2026-12-23
draft: false
stufe: 3
seotitel: 'LinkedIn-Posts mit Power Automate erstellen'
description: 'LinkedIn-Posts aus Power Automate veröffentlichen: Custom Connector Schritt für Schritt bauen, von der LinkedIn-App bis zum fertigen Flow.'
tags: ['Power Automate', 'Custom Connector', 'LinkedIn', 'API', 'SharePoint', 'Tutorial']
categories: ['Power Platform']
cover:
  image: 'https://the-raccoon-way.de/images/Artikel_CustomConnector_LinkedIn.png'
  alt: 'LinkedIn Custom Connector'
  hiddenInList: true
---

> **Kurz gesagt:** LinkedIn-Posts erstellt ihr aus Power Automate mit einem Custom Connector, der die LinkedIn API anspricht. Dafür braucht ihr eine Unternehmensseite und eine registrierte App bei LinkedIn. Der Connector bringt drei Aktionen mit, eine davon kommt ohne JSON aus.

Mit diesem Custom Connector könnt ihr ganz normale LinkedIn-Posts erstellen. Das ist praktisch, wenn ihr den Content zum Beispiel in einer SharePoint-Liste vorbereitet und nur noch hochpushen wollt.

> **Hinweis:** Wer den Custom Connector nicht selbst erstellen möchte, findet ihn im [LinkedIn CustomConnector Repository](https://github.com/TheRaccoonWay/LinkedIn-CustomConnector "LinkedIn CustomConnector Repository") zum Herunterladen, eine Übersicht dazu gibt es in der [Werkzeugkiste](/werkzeuge/linkedin/). Die Voraussetzungen müsst ihr trotzdem schaffen, da sonst die Gegenseite fehlt.

# Welche Voraussetzungen braucht ihr?

Wir benötigen auf Seiten von LinkedIn eine registrierte App mit den passenden Berechtigungen. Dazu gehen wir wie folgt vor:

1. **Company Site:** Wir benötigen Zugang zu einer LinkedIn-Unternehmensseite. Wer noch keine hat, kann bei LinkedIn eine erstellen.
2. **App registrieren:** Auf der Seite [LinkedIn Developer](https://developer.linkedin.com "LinkedIn Developer Seite") gehen wir auf **My Apps** und erstellen eine neue App. Dort verlinken wir das Unternehmen aus Punkt 1. Ausserdem benötigt ihr einen Namen und ein Icon.
3. **Client ID und Secret:** Beides findet ihr im Reiter **Auth**. Bitte speichern, wir brauchen die Werte gleich.
4. **Berechtigungen:** Unter **Products** fügt ihr **Share on LinkedIn** und **Sign In with LinkedIn using OpenID Connect** hinzu.

Damit sind die Voraussetzungen auf der LinkedIn-Seite erledigt.

# Schritt 1: Custom Connector anlegen

Als Grundlage nutzen wir eine Solution. Darin erstellen wir einen neuen Custom Connector.

![Screenshot vom Erstellen eines Custom Connectors. New, dann Automation und dann Custom Connector auswählen](/images/CustomConnector_erstellen.png "Screenshot Custom Connector erstellen")

# Schritt 2: Host und Base URL eintragen (General)

Auf der ersten Seite füllen wir Host und Base aus:

| Feld | Wert |
|---|---|
|Host|api.linkedin.com|
|Base|/v2|

![Screenshot von der General Seite des Custom Connectors. Man sieht einen Waschbären als Icon, darunter die Description "Custom Connector for posting to LinkedIn via API" und unten drunter die Felder Host und Base, die mit den oben genannten Werten ausgefüllt sind.](/images/CustomConnector_General.png "Screenshot Custom Connector General Reiter")

# Schritt 3: OAuth 2.0 einrichten (Security)

Im Reiter **Security** wählen wir **OAuth 2.0** als **Authentication Type**. Die folgenden Felder füllen wir so:

| Feld | Wert |
|---|---|
|Identity Provider|Generic OAuth 2|
|Client ID| *Wert aus der registrierten App*|
|Client Secret|*Wert aus der registrierten App*|
|Authorization URL|https://www.linkedin.com/oauth/v2/authorization|
|Token URL|https://www.linkedin.com/oauth/v2/accessToken|
|Refresh URL|https://www.linkedin.com/oauth/v2/accessToken|
|Scope|openid profile w_member_social|

Danach erstellen wir den Custom Connector per **Create Connector**. Erst dann erscheint am unteren Ende die Redirect URL.

![Screenshot von der erstellten CustomConnector Redirect URL](/images/CustomConnector_RedirectURL.png "Screenshot Custom Connector Redirect URL")

Diese URL bitte kopieren und in der LinkedIn App als Redirect URL hinzufügen.

![Screenshot von der eingetragenen Redirect URL in der LinkedIn App](/images/LinkedIn_RedirectURL.png "Screenshot LinkedIn App Redirect URL")

# Schritt 4: Aktionen definieren (Definition)

Jetzt legen wir fest, welche Aktionen und/oder Trigger wir zur Verfügung stellen. In unserem Fall sind es 3 Aktionen:

- **GetUserInfo**: Fragt den aktuellen User ab. So erfahren wir unter anderem die User-ID, die wir zum Posten benötigen
- **CreatePost**: Erstellt einen LinkedIn-Post mit einem mitgeschickten JSON
- **CreatePostSimple**: Erstellt ebenfalls einen LinkedIn-Post, aber die Informationen füllt ihr direkt in Power Automate aus. In diesem Schritt ist die Aktion noch genau die gleiche, die "Magie" passiert über den Code

![Screenshot von der Aktion GetUserInfo](/images/CustomConnector_GetUserInfo.png "Screenshot GetUserInfo")

![Screenshot von der Aktion CreatePost](/images/CustomConnector_CreatePost.png "Screenshot CreatePost")

![Screenshot von der Aktion CreatePostSimple](/images/CustomConnector_CreatePost_Simple.png "Screenshot CreatePostSimple")

> **Hinweis:** Die einzelnen Aktionen könnt ihr über den Swagger-Editor mit den nachfolgenden Zeilen einfügen. Hierzu den Punkt Path mit dem Code ersetzen. Den kompletten Swagger-Eintrag gibt es ebenfalls im Repository auf GitHub.

```yaml
paths:
  /userinfo:
    get:
      summary: Get User Info
      description: Retrieve user profile information including person ID
      operationId: GetUserInfo
      parameters: []
      responses:
        '200':
          description: Success
          schema:
            type: object
            properties:
              sub:
                type: string
                description: User ID (Person ID)
                x-ms-summary: Person ID
              name:
                type: string
                description: Full name
                x-ms-summary: Name
              email:
                type: string
                description: Email address
                x-ms-summary: Email
              given_name:
                type: string
                description: First name
                x-ms-summary: First Name
              family_name:
                type: string
                description: Last name
                x-ms-summary: Last Name
              picture:
                type: string
                description: Profile picture URL
                x-ms-summary: Picture
        default:
          description: Error
          schema:
            type: object
  /ugcPosts:
    post:
      summary: Create LinkedIn Post
      description: Post content to LinkedIn. Provide the complete JSON body for the post.
      operationId: CreatePost
      consumes:
        - application/json
      produces:
        - application/json
      parameters:
        - name: Content-Type
          in: header
          required: true
          type: string
          default: application/json
          x-ms-visibility: internal
        - name: X-Restli-Protocol-Version
          in: header
          required: true
          type: string
          default: 2.0.0
          x-ms-visibility: internal
        - name: body
          in: body
          required: true
          schema:
            type: object
            x-ms-visibility: important
            description: LinkedIn post JSON body
            example:
              author: urn:li:person:YOUR_PERSON_ID
              lifecycleState: PUBLISHED
              specificContent:
                com.linkedin.ugc.ShareContent:
                  shareCommentary:
                    text: Your post text here
                  shareMediaCategory: NONE
              visibility:
                com.linkedin.ugc.MemberNetworkVisibility: PUBLIC
      responses:
        '201':
          description: Post created successfully
          schema:
            type: object
            properties:
              id:
                type: string
                description: The URN of the created post
                x-ms-summary: Post ID
        default:
          description: Error
          schema:
            type: object
            properties:
              message:
                type: string
                description: Error message
              status:
                type: integer
                description: HTTP status code
      x-ms-visibility: important
  /ugcPosts/simple:
    post:
      summary: Create LinkedIn Post (Simple)
      description: >-
        Post to LinkedIn with simple input fields - ideal for non-technical
        users. Supports text posts and link sharing with preview cards.
      operationId: CreatePostSimple
      consumes:
        - application/json
      produces:
        - application/json
      parameters:
        - name: Content-Type
          in: header
          required: true
          type: string
          default: application/json
          x-ms-visibility: internal
        - name: X-Restli-Protocol-Version
          in: header
          required: true
          type: string
          default: 2.0.0
          x-ms-visibility: internal
        - name: personId
          in: query
          required: true
          type: string
          description: Your Person ID (the "sub" value from Get User Info, e.g., abc123xyz)
          x-ms-summary: Person ID
        - name: postText
          in: query
          required: true
          type: string
          description: >-
            The text content of your LinkedIn post. URLs in text are
            automatically clickable (e.g., "Check this out:
            https://example.com"). For link preview cards, use Article URL
            below.
          x-ms-summary: Post Text
        - name: articleUrl
          in: query
          required: false
          type: string
          description: >-
            Optional: URL to share with a preview card (image, title,
            description). Leave empty for text-only posts.
            Example: https://example.com/my-article
          x-ms-summary: Article URL (optional)
          x-ms-visibility: advanced
        - name: articleTitle
          in: query
          required: false
          type: string
          description: >-
            Optional: Title for the article preview card. Only used if Article
            URL is provided. Example: "The Future of AI in Business"
          x-ms-summary: Article Title (optional)
          x-ms-visibility: advanced
        - name: articleDescription
          in: query
          required: false
          type: string
          description: >-
            Optional: Description for the article preview card. Only used if
            Article URL is provided.
          x-ms-summary: Article Description (optional)
          x-ms-visibility: advanced
        - name: thumbnailUrl
          in: query
          required: false
          type: string
          description: >-
            Optional: URL des Vorschaubildes für den Post.
            Beispiel: https://beispiel.de/images/bild.png
          x-ms-summary: Thumbnail URL (optional)
          x-ms-visibility: advanced
        - name: visibility
          in: query
          required: false
          type: string
          default: PUBLIC
          enum:
            - PUBLIC
            - CONNECTIONS
          description: Who can see this post
          x-ms-summary: Visibility
        - name: lifecycleState
          in: query
          required: false
          type: string
          default: PUBLISHED
          enum:
            - PUBLISHED
            - DRAFT
          description: Post state
          x-ms-summary: Lifecycle State
          x-ms-visibility: advanced
      responses:
        '201':
          description: Post created successfully
          schema:
            type: object
            properties:
              id:
                type: string
                description: The URN of the created post
                x-ms-summary: Post ID
        default:
          description: Error
          schema:
            type: object
            properties:
              message:
                type: string
                description: Error message
              status:
                type: integer
                description: HTTP status code
      x-ms-visibility: important
```

# Schritt 5: Code für die einfache Aktion einfügen

Claude war mir hier eine Hilfe, da ich nicht der Coder bin. Vereinfacht gesagt bildet der Code die Felder ab, die sonst im JSON stehen. So könnt ihr sie ausfüllen, ohne ein JSON zu schreiben. Hier also die "Magie":

```csharp
using System;
using System.Net;
using System.Net.Http;
using System.Text;
using System.Threading.Tasks;
using System.Web;
using Newtonsoft.Json;
using Newtonsoft.Json.Linq;

public class Script : ScriptBase
{
    public override async Task<HttpResponseMessage> ExecuteAsync()
    {
        try
        {
            if (this.Context.OperationId == "CreatePostSimple")
            {
                return await this.HandleCreatePostSimple().ConfigureAwait(false);
            }

            return await this.Context.SendAsync(this.Context.Request, this.CancellationToken).ConfigureAwait(false);
        }
        catch (Exception ex)
        {
            var errorResponse = new HttpResponseMessage(HttpStatusCode.InternalServerError)
            {
                Content = new StringContent(
                    JsonConvert.SerializeObject(new { error = "Connector error", message = ex.Message }),
                    Encoding.UTF8,
                    "application/json"
                )
            };
            return errorResponse;
        }
    }

    private async Task<HttpResponseMessage> HandleCreatePostSimple()
    {
        // Query-Parameter auslesen
        var query = HttpUtility.ParseQueryString(this.Context.Request.RequestUri.Query);
        var personId = query.Get("personId");
        var postText = query.Get("postText");
        var articleUrl = query.Get("articleUrl");
        var articleTitle = query.Get("articleTitle");
        var articleDescription = query.Get("articleDescription");
        var thumbnailUrl = query.Get("thumbnailUrl");
        var visibility = query.Get("visibility") ?? "PUBLIC";
        var lifecycleState = query.Get("lifecycleState") ?? "PUBLISHED";

        // Input-Validierung
        if (string.IsNullOrWhiteSpace(personId))
            return CreateErrorResponse(HttpStatusCode.BadRequest, "Person ID is required");

        if (string.IsNullOrWhiteSpace(postText))
            return CreateErrorResponse(HttpStatusCode.BadRequest, "Post text is required");

        if (!System.Text.RegularExpressions.Regex.IsMatch(personId, @"^[a-zA-Z0-9\-_]+$"))
            return CreateErrorResponse(HttpStatusCode.BadRequest, "Invalid Person ID format");

        if (postText.Length > 3000)
            return CreateErrorResponse(HttpStatusCode.BadRequest, "Post text exceeds 3000 character limit");

        if (visibility != "PUBLIC" && visibility != "CONNECTIONS")
            return CreateErrorResponse(HttpStatusCode.BadRequest, "Visibility must be PUBLIC or CONNECTIONS");

        if (lifecycleState != "PUBLISHED" && lifecycleState != "DRAFT")
            return CreateErrorResponse(HttpStatusCode.BadRequest, "Lifecycle state must be PUBLISHED or DRAFT");

        // ShareContent aufbauen
        var shareContent = new JObject
        {
            ["shareCommentary"] = new JObject
            {
                ["text"] = postText
            }
        };

        // Artikel-Link einbauen falls vorhanden
        if (!string.IsNullOrWhiteSpace(articleUrl))
        {
            shareContent["shareMediaCategory"] = "ARTICLE";

            var mediaItem = new JObject
            {
                ["status"] = "READY",
                ["originalUrl"] = articleUrl,
                ["title"] = new JObject { ["text"] = articleTitle ?? "" },
                ["description"] = new JObject { ["text"] = articleDescription ?? "" }
            };

            // Thumbnail einbauen falls vorhanden
            if (!string.IsNullOrWhiteSpace(thumbnailUrl))
            {
                mediaItem["thumbnails"] = new JArray
                {
                    new JObject { ["url"] = thumbnailUrl }
                };
            }

            shareContent["media"] = new JArray { mediaItem };
        }
        else
        {
            shareContent["shareMediaCategory"] = "NONE";
        }

        // Vollständigen Request-Body aufbauen
        var requestBody = new JObject
        {
            ["author"] = $"urn:li:person:{personId}",
            ["lifecycleState"] = lifecycleState,
            ["specificContent"] = new JObject
            {
                ["com.linkedin.ugc.ShareContent"] = shareContent
            },
            ["visibility"] = new JObject
            {
                ["com.linkedin.ugc.MemberNetworkVisibility"] = visibility
            }
        };

        var jsonBody = requestBody.ToString(Newtonsoft.Json.Formatting.None);

        // Request URI anpassen
        var originalUri = this.Context.Request.RequestUri.ToString();
        var baseUri = originalUri.Split('?')[0].Replace("/simple", "");

        try
        {
            this.Context.Request.RequestUri = new Uri(baseUri);
        }
        catch (UriFormatException)
        {
            return CreateErrorResponse(HttpStatusCode.InternalServerError, "Invalid URI format");
        }

        this.Context.Request.Content = new StringContent(jsonBody, Encoding.UTF8, "application/json");

        HttpResponseMessage response;
        try
        {
            response = await this.Context.SendAsync(this.Context.Request, this.CancellationToken).ConfigureAwait(false);
        }
        catch (TaskCanceledException)
        {
            return CreateErrorResponse(HttpStatusCode.RequestTimeout, "Request timed out");
        }
        catch (HttpRequestException ex)
        {
            return CreateErrorResponse(HttpStatusCode.BadGateway, $"LinkedIn API error: {ex.Message}");
        }

        return response;
    }

    private HttpResponseMessage CreateErrorResponse(HttpStatusCode statusCode, string message)
    {
        var errorObject = new JObject
        {
            ["error"] = true,
            ["message"] = message,
            ["status"] = (int)statusCode
        };

        return new HttpResponseMessage(statusCode)
        {
            Content = new StringContent(
                errorObject.ToString(Newtonsoft.Json.Formatting.None),
                Encoding.UTF8,
                "application/json"
            )
        };
    }
}
```

Nun speichern wir den Custom Connector, und schon können wir in Power Automate testen.

# Schritt 6: Flow anlegen und Person ID abrufen

In der Solution erstellen wir einen neuen Flow. Der Trigger kann zum Test gern auf "Manually trigger flow" stehen. Später könnt ihr zum Beispiel täglich prüfen, ob in einer SharePoint-Liste vorbereiteter Content für heute liegt.

Bevor wir posten können, benötigen wir die **Person ID**. Diese erhalten wir über die Aktion **Get User Info** aus unserem Custom Connector.

Um die Aktion hinzuzufügen, klicken wir auf das Plus und wählen als Connector "Custom":

![Bereich Custom auswählen, um den neuen Custom Connector zu finden](/images/PowerAutomate_CustomConnector_Auswahl.png "Screenshot Auswahl Custom Connector")

Dann wählen wir die Aktion **Get User Info**:

![Es werden die drei erstellten Aktionen angezeigt. Hier dann die Aktion Get User Info auswählen](/images/PowerAutomate_CustomConnector_Aktionen.png "Screenshot Aktionen Custom Connector")

Beim ersten Mal gibt es noch keine Connection, deshalb müssen wir uns anmelden.

![Aufforderung, eine Connection zu erstellen (oder auszuwählen)](/images/PowerAutomate_CustomConnector_Connection.png "Screenshot Connection erstellen")

![LinkedIn Loginfenster, mit dem die Connection erstellt wird](/images/PowerAutomate_LinkedIn_Login.png "Screenshot LinkedIn LoginFenster")

Für die Aktion "Get User Info" sind keine weiteren Einträge notwendig.

# Schritt 7: LinkedIn-Post erstellen

Für den Post haben wir zwei Möglichkeiten: die Aktion mit JSON und die vereinfachte Oberfläche.

## Mit JSON: Create LinkedIn Post

Wenn wir einen Post per JSON erstellen wollen, nutzen wir die Aktion **Create LinkedIn Post**. Diese wie gewohnt hinzufügen und das JSON ausfüllen:

![Screenshot der CreatePost Aktion](/images/PowerAutomate_CreatePost.png "Screenshot CreatePost")

Ein mögliches JSON:

```JSON
{
  "author": "urn:li:person:{DEINE_SUB_ID}",
  "lifecycleState": "PUBLISHED",
  "specificContent": {
    "com.linkedin.ugc.ShareContent": {
      "shareCommentary": {
        "text": "Dein Post-Text hier! 🚀"
      },
      "shareMediaCategory": "NONE"
    }
  },
  "visibility": {
    "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
  }
}
```

Anschliessend abschicken, und schon ist euer Post erstellt.

## Ohne JSON: Create LinkedIn Post (simple)

Für alle, die kein JSON schreiben wollen, gibt es die Aktion **Create LinkedIn Post (simple)**:

![Screenshot der Aktion CreatePost Simple.](/images/PowerAutomate_CustomConnector_PostSimple.png "Screenshot CreatePost (Simple)")

Zugegeben, es sind viele Optionen. Jede davon hat eine eigene Description, die erklärt, was hier reingehört.

**Person ID:** Sie ist Pflicht und verweist auf die Person, die den Post erstellen soll. Die ID bekommen wir über die Aktion "Get User Info".

![Ausgefüllte Person ID. Information kommt aus der Aktion Get User Info und wird hier nur eingefügt](/images/PowerAutomate_PersonID.png "Screenshot Option Person ID")

**Text:** Auch das ist ein Pflichtfeld. Ihr gebt den Text so ein, wie er nachher erscheinen soll, Emojis sind also erlaubt.

![Ausgefülltes Textfeld mit einem Text, der genau auf diesen Artikel verweist](/images/PowerAutomate_LinkedIn-Text.png "Screenshot Option Text")

**Artikel:** Aus diesen Angaben macht LinkedIn einen Link inkl. Vorschau. Wer nur einen normalen Post erstellen will, lässt diese vier Felder leer.

![Ausgefüllte Artikelfelder. Einmal mit dem Link zum Artikel, dann einem kurzen Artikel-Titel und einer Beschreibung zum Artikel](/images/PowerAutomate_ArtikelFelder.png "Screenshot Optionen Artikel")

**Lifecycle:** Hier bestimmt ihr, ob der Post direkt online geht oder erst mal als Entwurf. Der Entwurf ist sinnvoll, wenn ihr nochmal nachprüfen oder den Post in LinkedIn vorplanen möchtet.

![Lifecycle Informationen zum Post wie direkt Publishen oder Entwurf können per Dropdown ausgewählt werden](/images/PowerAutomate_CustomConnector_Lifecylcle.png "Screenshot Optionen Lifecycle")

**Visibility:** Damit legt ihr fest, ob der Post öffentlich ist oder ob ihn nur eure Kontakte sehen.

![Visibility Informationen, um den Post Public oder auf Connections zu setzen](/images/PowerAutomate_CustomConnector_Visibility.png "Screenshot Optionen Visibility")

**FERTIG**

Mehr braucht es nicht. Einmal abschicken und sich über den veröffentlichten Post freuen.

# Typische Fehler und ihre Lösung

Diese Meldungen gibt der Code aus Schritt 5 zurück, wenn bei der einfachen Aktion etwas fehlt:

## Was bedeutet „Person ID is required“?

Das Feld Person ID ist leer. **Lösung:** Vorher die Aktion **Get User Info** ausführen und die ID daraus einfügen.

## Was bedeutet „Post text is required“?

Der Text fehlt. **Lösung:** Das Textfeld ausfüllen. Wenn der Text aus einer SharePoint-Liste kommt, prüft, ob das Feld im Eintrag gefüllt ist.

## Was bedeutet „Post text exceeds 3000 character limit“?

Der Text ist länger als 3000 Zeichen. **Lösung:** Den Text kürzen.

## Wo finde ich die Redirect URL?

Sie erscheint erst, wenn der Connector erstellt ist. **Lösung:** Im Reiter **Security** auf **Create Connector** klicken, die URL kopieren und in der LinkedIn App eintragen (Schritt 3).

# Weitere Punkte für eine nächste Version

- **Bilder:** In normalen Posts habe ich noch keine Bilder integriert. Das erfordert einen vorherigen Upload, also eine neue Aktion. Sie kommt in der nächsten Version rein.
- **Personen taggen:** Das ist noch nicht getestet und kommt ggf. ebenfalls in Version zwei.
- **Zugriffstoken erneuern:** Das Zugriffstoken läuft LinkedIn-seitig [nach 60 Tagen ab](https://learn.microsoft.com/linkedin/shared/authentication/authorization-code-flow). Auch hier wird es noch eine Erweiterung geben, um das Token einfacher zu erneuern.

Ihr wollt eine API ohne eigenen Connector ansprechen? Wie das per HTTP-Aktion geht, zeige ich am Beispiel [Jira Forms mit Power Automate auslesen](/posts/jira-power-automate-http/).
