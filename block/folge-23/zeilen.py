# ENTWURF „Zehn Kilo“ – Art „In meiner Stadt …“ (Bauplan block/bauplan.md). Noch nicht gesprochen.
# Regel: Ein offenes Versprechen = ein 10-Kilo-Stein. Ausnahme, die man SIEHT: Der Stein zerbröselt, wenn man es hält oder ehrlich absagt (Papas Stein 1,5 s zeigen).
# Bild: Steine liegen im Handwagen (200 kg trägt keiner). Boot sinkt im flachen Wasser. Pause 0,8 s nach „Ich hebe den Hammer“. Schluss ohne Text: Opa murmelt ein Versprechen, ein Stein plumpst neben seinen Fuß.
Z = [
    ("In meiner Stadt wiegt jedes offene Versprechen zehn Kilo.", "staunen"),   # 0
    ("Und ich habe heute schon zwanzig gegeben. Auch Mama: Um sechs bin ich auf deinem Geburtstag!", "froh"),   # 1
    ("Denn dafür bekomme ich sofort etwas: Papas Fahrrad, Bens Pizza, Omas Handy.", "froh"),   # 2
    ("opa: Selber schuld! Ich verspreche nie etwas.", "froh"),   # 3
    ("Sogar Mama schleppt seit Jahren einen Stein in der Handtasche. Welchen, verrät sie nicht.", "geheimnis"),   # 4
    ("papa: Tut mir leid, der Zoo klappt morgen nicht.", "traurig"),   # 5
    ("Na toll. Kein Zoo. Aber sein Stein zerbröselt einfach.", "traurig"),   # 6
    ("Dann kommt der Präsident. Unter seinen Versprechen bricht die Brücke ein. Meine Brücke nach Hause!", "action"),   # 7
    ("Also nehme ich das Ruderboot. Mit zweihundert Kilo geht es sofort unter.", "action"),   # 8
    ("Halb sechs. Am Rathaus hängt ein Hammer: Alle Versprechen löschen!", "spannung"),   # 9
    ("Dann wäre ich frei. Aber Mamas Geburtstag wäre auch weg.", "spannung"),   # 10
    ("Ich hebe den Hammer.", "stille"),   # 11
    ("Ich lege ihn wieder hin. Papa war doch einfach nur ehrlich.", "aufbau"),   # 12
    ("Also klingle ich an neunzehn Türen: Ich schaffe es nicht. Hier, dein Fahrrad.", "aufbau"),   # 13
    ("Neunzehn Steine zerbröseln. Das Boot schwimmt. Punkt sechs bin ich bei Mama.", "triumph"),   # 14
    ("mama: Und meinen Stein trage ich, seit du geboren bist.", "traurig"),   # 15
    ("Darauf steht: Ich bin immer für dich da.", "traurig"),   # 16
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
# Bauteile: Zeilennummern, geprüft von block/drehbuch_pruefen.py
HANDLUNG = {
    "satz": 'Weil ich alles sofort haben will, verspreche ich zu viel, dadurch komme ich nicht mehr nach Hause, also muss ich alles löschen oder jedem ehrlich absagen',
    "wunsch": 'um sechs auf Mamas Geburtstag sein und trotzdem alles behalten',
    "gegner": 'Opa, der dich auslacht, weil er nie etwas verspricht, und am Ende selbst einen Stein bekommt',
    "einsatz": 1,
    "saat": 4,
    "versuch": 8,
    "kippt": 8,
    "entscheidung": 12,
    "preis": 13,
    "ernte": 16,
}
EXTRA = {0: 0.15, 1: 0.15, 3: 0.15, 4: 0.25, 5: 0.2, 6: 0.2, 7: 0.25, 8: 0.35, 10: 0.3, 11: 0.45, 12: 0.25, 13: 0.15, 14: 0.4, 15: 0.3}
