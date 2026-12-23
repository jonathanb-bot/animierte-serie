# b32 „Das Meme-Gesetz“ – Art „In meiner Stadt …“, 02.01. ENTWURF (Meme-Folge, Bauplan block/bauplan.md). Vor der Stimme `python3 block/memes.py 2027-01-02`: Ist „Huss“ vorbei, nur das Wort in Z. 1/2 gegen das neueste Meme tauschen.
# Regel: Wer das Meme des Tages ist, bekommt 100.000 Euro, und die ganze Stadt muss alles nachmachen, was er im Video tut und SAGT (wörtlich).
# Saat: Z. 4 (Hugo Hops hört nie, wenn ich rufe) und Z. 5 (der Bruder filmt immer alles, auch das). Ernte: Mein Hilferuf „Bitte komm zurück“ holt die ganze Stadt zurück, nur Hugo nicht.
# Neue Figuren: Hugo Hops, Fritz Fritte (Hintergrund). Leute: feuerwehrfrau, postbote, koechin, trainer. Ort: Rathausplatz, kiosk. Bruder stumm (keine geprüfte Stimme).
ART = "lustig"
Z = [
    ("In meiner Stadt muss jeder das neueste Meme nachmachen.", "staunen"),   # 0
    ("Gestern hat einer beim Basketball geschnauft. Also machen heute alle: Huss!", "froh"),   # 1
    ("mama: Huss! Huss! Zähne putzen!", "froh"),   # 2
    ("Wer das nächste Meme wird, bekommt hunderttausend Euro. Das will ich sein, heute noch!", "froh"),   # 3
    ("Also rufe ich meinen Hasen. Aber Hugo hört nie auf mich. Er geht einfach.", "geheimnis"),   # 4
    ("Mein Bruder filmt alles. Nur lacht leider keiner.", "geheimnis"),   # 5
    ("Also stecke ich mir Pommes in die Nase und schreie: Ich will nach Hause!", "action"),   # 6
    ("Zack, hunderttausend Euro! Ich bin das Meme!", "triumph"),   # 7
    ("Doch am Morgen schreit die ganze Stadt: Ich will nach Hause!", "spannung"),   # 8
    ("Und alle gehen wirklich. Der Busfahrer. Die Ärztin. Sogar die Feuerwehr!", "spannung"),   # 9
    ("opa: Junge, der Kiosk brennt!", "spannung"),   # 10
    ("Aber die Feuerwehr liegt mit Pommes in der Nase im Bett.", "action"),   # 11
    ("Nur ein neues Meme kann das stoppen. Mein Bruder hat noch ein Video.", "geheimnis"),   # 12
    ("Ich weine nachts um Hugo. Dann ist das Geld futsch, und alle lachen.", "stille"),   # 13
    ("Ich drücke auf Senden.", "stille"),   # 14
    ("Da weint die ganze Stadt: Bitte komm zurück!", "staunen"),   # 15
    ("Und alle kommen wirklich zurück. Sogar die Feuerwehr, gerade noch rechtzeitig!", "triumph"),   # 16
    ("Nur mein Hugo schaut mich an, dreht sich um und geht.", "froh"),   # 17
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
HANDLUNG = {
    "satz": "Weil ich das nächste Meme sein will, schreie ich Unsinn in die Kamera, dadurch geht die ganze Stadt nach Hause, also muss ich den Kiosk brennen lassen oder mein peinlichstes Video senden",
    "wunsch": "heute noch das Meme sein und hunderttausend Euro bekommen",
    "gegner": "mein Bruder, der jedes peinliche Video von mir aufhebt",
    "einsatz": 3, "saat": 4, "versuch": 5, "kippt": 8, "entscheidung": 14, "preis": 15, "ernte": 17,
}
EXTRA = {0: 0.15, 1: 0.2, 4: 0.3, 5: 0.25, 7: 0.2, 8: 0.2, 9: 0.2, 11: 0.2, 12: 0.2, 13: 0.4, 14: 0.45, 15: 0.3, 16: 0.35, 17: 0.4}
