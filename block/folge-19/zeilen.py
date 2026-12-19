# Folge 19 „Mauerfall“ – Art Geschichte (3-Tage-Wechsel 15.12.; #51/#52): 9. November 1989, Berlin. Neutraler Erzähler Orus in der Du-Form
# (Jonathan 16.12.), Papa Charon, Opa Gacrux. Musik automatisch geschichte.wav (THEMA). Keine Gewalt im Bild: Grenzsoldaten ohne Waffen.
# Geprüfte Fakten: Mauer seit 13.08.1961 (28 Jahre), rund 155 km um West-Berlin; Pressekonferenz 9.11. live im DDR-Fernsehen, kurz vor 19 Uhr
# liest ein Politiker (Schabowski, nicht genannt) die neue Reiseregel von einem Zettel, auf „Ab wann?“ sagt er „sofort, unverzüglich“ – die
# Regel sollte erst am nächsten Morgen (10.11.) gelten. Tausende ziehen zum Grenzübergang Bornholmer Straße, rufen „Tor auf!“, die Soldaten
# haben keinen Befehl; gegen 23:30 Uhr lässt der leitende Offizier das Tor öffnen. In den Tagen danach hämmern „Mauerspechte“ Stücke heraus,
# jeder DDR-Bürger (auch Kinder) bekommt 100 D-Mark Begrüßungsgeld.
# Spannung: Hook mit Zahl + persönlichem Problem (Opa auf der anderen Seite), offene Frage „Machen sie auf?“, Uhr läuft, Twist (falsches Wort).
THEMA = "geschichte"
Z = [
    ("1989. Du bist zehn, und eine Mauer trennt dich von deinem Opa.", "spannung"),                     # 0
    ("Sie ist hundertfünfundfünfzig Kilometer lang. Seit achtundzwanzig Jahren darf fast niemand aus dem Osten hinüber.", "geheimnis"),  # 1
    ("Opa wohnt direkt gegenüber. Jeden Abend blinkt er dir mit seiner Taschenlampe.", "traurig"),        # 2
    ("Am neunten November, kurz vor sieben, läuft im Fernsehen eine langweilige Pressekonferenz.", "geheimnis"),  # 3
    ("Ein Mann liest von einem Zettel: Reisen in den Westen werden erlaubt.", "spannung"),               # 4
    ("Ein Reporter ruft: Ab wann?", "spannung"),                                                          # 5
    ("Der Mann blättert, zögert und sagt: Sofort. Unverzüglich.", "spannung"),                            # 6
    ("papa: Hat der gerade sofort gesagt?", "staunen"),                                                   # 7
    ("Am Abend stehen tausende Menschen am Grenzübergang Bornholmer Straße. Du mittendrin.", "aufbau"),   # 8
    ("Aber die Soldaten wissen von nichts. Niemand hat ihnen einen Befehl gegeben.", "spannung"),         # 9
    ("Zehn Uhr. Elf Uhr. Die Menge ruft: Tor auf! Tor auf!", "action"),                                   # 10
    ("Um halb zwölf gibt der Offizier nach. Er öffnet den Schlagbaum.", "triumph"),                       # 11
    ("Tausende rennen los. Und du rennst direkt zu dem Fenster mit der Taschenlampe.", "triumph"),        # 12
    ("opa: Achtundzwanzig Jahre habe ich jeden Abend geblinkt.", "traurig"),                              # 13
    ("In den Tagen danach klopfen Leute mit Hämmern Stücke aus der Mauer.", "froh"),                      # 14
    ("Und jeder aus dem Osten bekommt hundert Mark Begrüßungsgeld. Auch du.", "froh"),                    # 15
    ("Das Verrückteste: Die neue Regel sollte eigentlich erst am nächsten Morgen gelten.", "geheimnis"),  # 16
    ("Ein einziges Wort zu früh, und die Mauer war offen.", "staunen"),                                   # 17
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
