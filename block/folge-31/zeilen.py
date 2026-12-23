# b31 „Zehn Sekunden zurück“ – Art „Was wäre, wenn …“, 01.01. (Bauplan block/bauplan.md). Neue Figuren: Oma Blitz (Gegnerin), Toni Toast (Helfer), Ruby (hat die Taste gebaut). Ort: Supermarkt.
# Regel: Die rote Taste spult zehn Sekunden zurück. Nur wer so eine Taste hat, merkt etwas davon.
# Saat: Z. 2 (Regel gehört) und Z. 4 (Oma Blitz weicht den Dosen aus, BEVOR sie fallen; an ihrem Gürtel blitzt etwas Rotes, nur im Bild). Ernte: Sie hat dieselbe Taste – deshalb weiß nur sie, dass ich Toni statt den Sieg genommen habe.
ART = "lustig"
Z = [
    ("Was wäre, wenn du zehn Sekunden zurückspulen könntest?", "staunen"),   # 0
    ("Ich kann das seit heute. Mamas Vase zerbricht, ich drücke die Taste, und sie ist wieder ganz!", "froh"),   # 1
    ("Und nur wer so eine Taste hat, merkt überhaupt etwas davon.", "geheimnis"),   # 2
    ("Damit schlage ich heute Oma Blitz. Einmal quer durch den Supermarkt. Der Preis: ein Jahr Eis!", "froh"),   # 3
    ("Sie hat noch nie verloren. Sie weicht sogar Dosen aus, die noch gar nicht fallen.", "geheimnis"),   # 4
    ("blitz: Zu langsam, Kindchen!", "froh"),   # 5
    ("Ich rutsche auf einer Banane aus. Also: Taste!", "action"),   # 6
    ("Dann kracht der Dosenturm auf mich. Taste!", "action"),   # 7
    ("Jetzt kenne ich jede Falle. Toni Toast sitzt vorn in meinem Wagen und jubelt. Wir führen!", "froh"),   # 8
    ("Aber ich nehme die letzte Kurve viel zu schnell. Toni fliegt in hohem Bogen raus!", "spannung"),   # 9
    ("Und auf meiner Taste steht: nur noch einmal.", "spannung"),   # 10
    ("Drei Meter bis zum Ziel. Ein ganzes Jahr Eis.", "stille"),   # 11
    ("Aber hinter mir liegt Toni und macht kein Pling mehr.", "stille"),   # 12
    ("Ich drücke.", "stille"),   # 13
    ("toni: Pling! Haben wir gewonnen?", "froh"),   # 14
    ("Nein. Oma Blitz gewinnt. Alle jubeln, nur sie schaut mich lange an.", "geheimnis"),   # 15
    ("Dann drückt sie mir das Eis in die Hand.", "froh"),   # 16
    ("Und an ihrem Gürtel hängt die gleiche rote Taste.", "staunen"),   # 17
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
HANDLUNG = {
    "satz": "Weil ich Oma Blitz schlagen will, spule ich jede Panne zurück, dadurch werde ich zu schnell und Toni fliegt aus dem Wagen, also muss ich den Sieg nehmen oder mit dem letzten Druck Toni retten",
    "wunsch": "heute Oma Blitz schlagen und ein Jahr lang Eis gewinnen",
    "gegner": "Oma Blitz, die noch nie verloren hat und selbst eine Taste benutzt",
    "einsatz": 3, "saat": 2, "versuch": 6, "kippt": 9, "entscheidung": 13, "preis": 15, "ernte": 17,
}
EXTRA = {0: 0.15, 1: 0.15, 2: 0.2, 3: 0.15, 4: 0.15, 5: 0.15, 6: 0.15, 7: 0.15, 8: 0.1, 9: 0.25, 10: 0.25, 11: 0.35, 12: 0.45, 13: 0.45, 14: 0.25, 15: 0.35, 16: 0.35}
