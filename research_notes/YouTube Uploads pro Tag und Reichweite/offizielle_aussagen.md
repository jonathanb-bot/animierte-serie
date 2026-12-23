# YouTube: offizielle Upload-Limits und Aussagen zur Upload-Häufigkeit (Stand 23.12.2026)

Hinweis: Seiten wurden über ein Abruf-Werkzeug gelesen, das Auszüge liefert; Zitate vor wörtlicher Weiterverwendung kurz gegenprüfen. "Nur Suchauszug" = Seite selbst nicht geöffnet.

## Hartes Upload-Limit pro 24 Stunden

### Takeaway
Es gibt ein Tageslimit pro Kanal, aber YouTube veröffentlicht keine Zahl. Es gilt gemeinsam für Desktop, Handy und API und zählt Videos und Shorts zusammen.

### Cited Findings
- Meldung: "Daily upload limit reached. You can upload more videos in 24 hours." Das Limit gilt "across desktop, mobile, and YouTube API". — [YouTube Help, Common uploading errors](https://support.google.com/youtube/answer/10383400?hl=en)
- "Limits may vary by country/region or channel history." Urheberrechts-Strikes können, Community-Strikes werden die Menge beeinflussen. — [YouTube Help](https://support.google.com/youtube/answer/10383400?hl=en)
- "Upload videos and Shorts" ist eine gemeinsame Funktion; erweiterter Zugang kann höhere Tageslimits haben. Freischaltung über Kanalverlauf oder Verifizierung per Ausweis/Video; wer ihn schon hat, wartet 24 h. — [YouTube Help, Feature access](https://support.google.com/youtube/answer/9890437?hl=en)
- API: `videos.insert` hat ein eigenes Kontingent, standardmäßig 100 Aufrufe pro Tag je API-Projekt, getrennt von den 10.000 Einheiten für andere Endpunkte. — [Google Developers](https://developers.google.com/youtube/v3/determine_quota_cost)

### Inferences
- Das API-Kontingent gehört zum Projekt des Planungsdienstes, nicht zum Kanal. Zusätzlich gilt immer das Kanal-Limit.
- 1 bis 5 Uploads am Tag dürften weit unter dem Limit liegen (Einschätzung, keine offizielle Zahl).

### Gaps
- Keine offizielle Zahl für neue oder verifizierte Kanäle. Zahlen in Blogs sind Schätzungen.

## Schadet häufiges Hochladen der Empfehlung?

### Takeaway
Es wurde keine offizielle Aussage gefunden, dass viele Uploads bestraft werden, und keine offizielle Obergrenze. Die beste direkte Aussage (Shorts-Chef, 2023) nennt keine magische Zahl und rät zu besseren statt mehr Videos.

### Cited Findings
- Todd Sherman (Shorts-Produktchef), Aug. 2023: "There is nothing in our systems that's like, when you hit the five video or ten short threshold per day, that you somehow unlock a secret." — [Benzinga](https://benzinga.com/z/34020532) (nur Suchauszug, Seite gab 403). Überschrift dort: 10 Videos am Tag beeinflussen die Leistung nicht.
- Dasselbe Gespräch, umschrieben: keine Anzahl garantiert Erfolg; Zeit lieber in bessere Inhalte als in viele schwache stecken (28.08.2023). — [Search Engine Journal](https://www.searchenginejournal.com/youtube-explains-how-shorts-algorithm-works/494953/)
- Todd Beaupré, Interview auf YouTubes eigenem Kanal, 1.9.2026: laut einem Drittblog rankt das System je Zuschauer und berücksichtigt nicht, wie oft ein Kanal in der Woche gepostet hat. NUR ZWEITE HAND. — [aituber.app](https://aituber.app/blog/how-many-youtube-shorts-to-post-a-day/); Original: [YouTube](https://www.youtube.com/watch?v=rHLjxrbXmmY) (Titel und Kanal bestätigt, Inhalt nicht geprüft)
- Derselbe Beaupré: "even your best videos, 90% of the time, your subscribed audience isn't deciding to watch"; es sei normal, dass Zuschauer nicht jeder Upload interessiert; Entscheidungen beruhen nicht nur auf den ersten Momenten. — [ppc.land](https://ppc.land/subscribers-skip-90-of-uploads-in-their-feed-youtube-director-says/)
- "Our system has no opinion about what type of video you make, and doesn't favor any particular format." Impressionen können sinken, wenn Videos anderer Kanäle besser laufen. Zur Häufigkeit steht auf der Seite nichts. — [YouTube Help](https://support.google.com/youtube/answer/11914225?hl=en)

### Inferences
- "Der Algorithmus gönnt ab X Videos nicht mehr" ist offiziell nicht belegt. Das Risiko liegt in sinkender Qualität und Ähnlichkeit, nicht in der Anzahl.

### Gaps
- Keine offizielle Primärquelle zu Upload-Pausen gefunden.
- Keine wörtliche offizielle Aussage "jedes Video wird einzeln bewertet" gefunden. Auf Kanalebene wirken jedenfalls Strikes, Monetarisierung und die Herabstufung von Re-Uploads.
- Transkripte der Originalvideos nicht verfügbar (YouTube-Bot-Sperre; vidIQ-Transkript kostet 5 Credits, nicht genutzt).

## Benachrichtigungen

### Takeaway
Das ist die einzige gefundene offizielle Zahl: höchstens 3 Benachrichtigungen je Kanal und Zuschauer in 24 Stunden.

### Cited Findings
- "Viewers can get a maximum of 3 new video notifications from each channel in a 24 hour period" (Uploads, Livestreams, Premieren zusammen). — [YouTube Help](https://support.google.com/youtube/answer/7389684?hl=en)
- "If you publish more than 3 videos in a short time period, we may temporarily stop sending notifications for 24 hours." Rat: privat hochladen, zeitversetzt veröffentlichen. — [YouTube Help](https://support.google.com/youtube/answer/7389684?hl=en)

### Inferences
- Das betrifft die Glocke, nicht die Empfehlungen.

### Gaps
- Die Seite sagt nicht, ob Shorts genauso zählen.

## Spam, "inauthentic content" und Änderungen 2026

### Takeaway
Gefährlich ist Masse aus gleichförmigen Videos, nicht KI an sich und nicht die Zahl allein. Monetarisierung, Spam-Strikes und Shorts-Reichweite sind drei getrennte Regeln.

### Cited Findings
- 15.7.2025: "repetitious content" wurde in "inauthentic content" umbenannt und präzisiert; war vorher schon nicht monetarisierbar. — [YouTube Help](https://support.google.com/youtube/answer/1311392?hl=en)
- Nicht monetarisierbar: Inhalte, die nach Schablone aussehen, immer gleiche Situation mit gleichem Ausgang, KI-Inhalte aus generischen Vorlagen ohne eigene Perspektive. Erlaubt: gleiches Intro/Outro und Serien, wenn jedes Video eigene Handlung oder eigenen Schwerpunkt hat. — [YouTube Help](https://support.google.com/youtube/answer/1311392?hl=en)
- 16.7.2026: Klarstellung mit drei Gruppen: generisch/repetitiv/Vorlage; abstoßend oder verstörend; KI-Personas zu sensiblen Themen. Betrifft die Monetarisierung (YPP); keine Upload-Zahl genannt. Matt Halprin (Trust & Safety): "AI can actually allow people to make a lot of videos"; "Sometimes those videos are great." — [TechCrunch, 20.7.2026](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/)
- Spam-Regel verbietet: "Using automated tools or AI to churn out high volumes of similar content with minimal changes." Folgen: Löschung, Strike, Verlust der Monetarisierung oder Kündigung; 3 Strikes in 90 Tagen können zur Kündigung führen. "posting a few variations of a video is ok." — [YouTube Help](https://support.google.com/youtube/answer/2801973?hl=en)
- KI-Offenlegung: "Creators should disclose when content is generated or meaningfully altered with AI." — [YouTube Help](https://support.google.com/youtube/answer/2801973?hl=en)
- 1.10.2026: Kanäle, die vor allem Videos anderer Creator sammeln oder neu hochladen, "will likely see less distribution within the Shorts feed". Kein Startdatum, keine Schwelle genannt. — [ppc.land](https://ppc.land/re-uploaded-shorts-lose-reach-as-youtube-favours-original-clips/)
- Januar 2026: 16 Kanäle mit zusammen 35 Mio. Abonnenten gelöscht oder geleert, laut Presse; nur Suchauszug, nicht geprüft. — [The Next Web](https://thenextweb.com/news/youtube-ai-slop-crackdown-faceless-creators-collateral-damage) (Zuordnung zur Quelle unsicher)

### Inferences
- Eigene Folgen mit jeweils neuer Handlung passen zum erlaubten Serien-Beispiel. Risikoreicher sind viele Folgen mit gleichem Aufbau, gleichem Text und gleichem Ausgang.
- Die Regel vom 1.10.2026 zielt auf fremdes Material, nicht auf eigene Videos.

### Gaps
- Keine Schwelle, ab wann Inhalte als "Masse" gelten.
