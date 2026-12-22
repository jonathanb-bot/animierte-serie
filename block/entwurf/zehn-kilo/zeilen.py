# ENTWURF „Zehn Kilo“ – Art „In meiner Stadt …“ (Bauplan block/bauplan.md, Muster Last, die ein Geschenk ist). Noch nicht gesprochen.
# Regel: Ein offenes Versprechen = ein 10-Kilo-Stein. Ausnahme, die man SIEHT: Der Stein zerbröselt, wenn man es hält oder ehrlich absagt (Mamas Stein 1,5 s zeigen).
# Bild: Steine liegen im Handwagen (200 kg trägt keiner), der Bus sackt hinten durch. Schluss: Dem Bruder rutscht ein Versprechen heraus, ein Stein plumpst neben seinen Fuß.
Z = [
    ("In meiner Stadt wiegt jedes offene Versprechen zehn Kilo.", "staunen"),   # 0
    ("Und ich habe heute schon zwanzig gegeben. Zum Beispiel Opa: Um sechs bin ich da.", "froh"),   # 1
    ("Aber für ein Versprechen bekomme ich sofort etwas. Mamas Tablet, Papas Fahrrad, Bens Pizza.", "froh"),   # 2
    ("Also verspreche ich weiter. Bis der Bus mit mir nicht mehr losfährt.", "aufbau"),   # 3
    ("Mein kleiner Bruder lacht: Selber schuld! Ich verspreche nie etwas.", "froh"),   # 4
    ("Sogar Opa schleppt seit Jahren einen Stein im Rucksack. Welchen, verrät er nicht.", "geheimnis"),   # 5
    ("mama: Tut mir leid, der Zoo klappt heute nicht.", "traurig"),   # 6
    ("Na toll. Kein Zoo. Und ihr Stein zerbröselt einfach.", "traurig"),   # 7
    ("Halb sechs. Am Rathaus hängt ein Hammer: Alle Versprechen löschen!", "spannung"),   # 8
    ("Dann wäre ich frei. Aber mein Versprechen an Opa wäre auch weg.", "spannung"),   # 9
    ("Ich hebe den Hammer.", "stille"),   # 10
    ("Ich lege ihn wieder hin. Denn Mama hat gar nichts gelöscht. Sie war nur ehrlich.", "aufbau"),   # 11
    ("Also klingle ich an neunzehn Türen: Ich schaffe es nicht. Hier, dein Tablet.", "action"),   # 12
    ("Neunzehn Steine zerbröseln. Punkt sechs stehe ich bei Opa, mit leeren Händen.", "triumph"),   # 13
    ("Und was wiegt bei dir so schwer?", "geheimnis"),   # 14
    ("opa: Den trage ich, seit du geboren bist.", "traurig"),   # 15
    ("Auf dem Stein steht: Ich bin immer für dich da.", "traurig"),   # 16
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
# Bauteile: Zeilennummern, geprüft von block/drehbuch_pruefen.py
HANDLUNG = {
    "satz": 'Weil ich alles sofort haben will, verspreche ich zu viel, dadurch komme ich nicht mehr vom Fleck, also muss ich alles löschen oder jedem ehrlich absagen',
    "wunsch": 'um sechs bei Opa sein und trotzdem alles behalten',
    "gegner": 'der kleine Bruder, der dich auslacht, weil er nie etwas verspricht',
    "einsatz": 1,
    "saat": 5,
    "versuch": 3,
    "kippt": 8,
    "entscheidung": 11,
    "preis": 13,
    "ernte": 16,
}
