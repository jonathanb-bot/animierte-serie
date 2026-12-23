# b29 „Geldregen“ – Art „In meiner Stadt …“, 30.12. (Bauplan block/bauplan.md).
# Regel: Einmal im Jahr regnet es Geld. Auf dem Schild am Rathaus steht, was mit dem Rest passiert, aber ein Geldschein klebt über dem Verb.
# Saat: der Schein auf dem Schild (Z. 3, im Bild gut lesbar) und Omas Teetasse mit einem Schein (Z. 2 gehört, Z. 10 gesehen). Ernte: Der Schein weht weg: „BEKOMMST DU zehnfach zurück“.
ART = "lustig"
Z = [
    ("In meiner Stadt regnet es einmal im Jahr eine Stunde lang Geld.", "staunen"),   # 0
    ("Und ich stehe mit dem Planschbecken draußen. Eine Million Euro! Morgen kaufe ich mir ein Schloss.", "froh"),   # 1
    ("Oma hält nur ihre Teetasse raus. Ein einziger Schein.", "geheimnis"),   # 2
    ("Dann sehe ich das Schild am Rathaus. Ein Geldschein klebt drauf. Ich lese nur: Den Rest um Mitternacht, zehnfach zurück!", "spannung"),   # 3
    ("papa: Zehn Millionen Schulden?", "spannung"),   # 4
    ("Also muss alles weg! Ich kaufe ein Feuerwehrauto, zwei Ponys und tausend Pizzen.", "action"),   # 5
    ("Aber die ganze Stadt kauft. Um zehn sind alle Läden leer.", "spannung"),   # 6
    ("Und ich habe immer noch eine halbe Million!", "spannung"),   # 7
    ("Also werfe ich sie aus dem Fenster. Doch der Nachbar wirft sie wieder rein!", "action"),   # 8
    ("mama: Raus mit dem Geld! Sofort!", "action"),   # 9
    ("Aber Oma trinkt in Ruhe Tee. Ihr Schein liegt einfach auf dem Tisch.", "geheimnis"),   # 10
    ("Fünf vor zwölf. Jetzt hilft nur noch der Reißwolf.", "spannung"),   # 11
    ("Eine halbe Million. Mein Schloss.", "stille"),   # 12
    ("Ich drücke auf den Knopf.", "stille"),   # 13
    ("Mitternacht. Kein Cent mehr da. Geschafft!", "triumph"),   # 14
    ("Da weht der Wind den Geldschein vom Schild.", "geheimnis"),   # 15
    ("Und da steht: Den Rest bekommst du zehnfach zurück.", "stille"),   # 16
    ("Nur Oma hat das Schild zu Ende gelesen.", "froh"),   # 17
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
HANDLUNG = {
    "satz": "Weil ich ein Schloss will, fange ich eine Million, dadurch drohen mir zehnfache Schulden, also muss ich das Geld behalten oder alles vernichten",
    "wunsch": "morgen ein Schloss kaufen",
    "gegner": "Oma, die als Einzige ruhig bleibt und am Ende recht hat",
    "einsatz": 1, "saat": 3, "versuch": 8, "kippt": 7, "entscheidung": 13, "preis": 14, "ernte": 16,
}
EXTRA = {0: 0.15, 1: 0.15, 2: 0.2, 3: 0.2, 4: 0.15, 6: 0.15, 7: 0.15, 8: 0.15, 10: 0.25, 11: 0.2, 12: 0.45, 13: 0.45, 14: 0.35, 15: 0.3, 16: 0.45}
