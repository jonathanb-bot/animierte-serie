# TEST „Was wäre, wenn heute ein Atomkrieg beginnt?“ (Auftrag Jonathan 22.12.: neue Welten ausprobieren). NICHT einplanen, nur für Jonathan.
# Sachlich, keine Verletzten, kein Grusel (#54). Neutraler Erzähler Orus + Musik geschichte.wav (THEMA). Du-Form (#31).
# Belegt (22.12. geprüft): ICBM Russland–USA ≈ 30 min (UCS, NTI) · mindestens 24 h drinnen bleiben, Keller/Hausmitte (ready.gov, FEMA) · großer Krieg USA–Russland:
#   150 Mio. t Ruß, Kalorien aus Ernten weltweit ≈ −90 % nach 3–4 Jahren (Xia u. a. 2022, Nature Food; Modellrechnung) · 26.9.1983 Stanislaw Petrow: 5 gemeldete
#   Raketen, Fehlalarm durch Sonnenlicht auf hohen Wolken (APS News, Wikipedia) · Venus ≈ 465 °C, Blei schmilzt bei 327 °C (Lehrbuchwissen).
THEMA = "geschichte"
Z = [
    ("Was wäre, wenn heute ein Atomkrieg beginnt?", "spannung"),   # 0 Großstadt
    ("Dein Handy schrillt. In der ganzen Stadt heulen Sirenen.", "action"),   # 1
    ("Von Kontinent zu Kontinent braucht eine Rakete nur etwa dreißig Minuten.", "spannung"),   # 2 Weltall
    ("mama: Weg vom Fenster! In den Keller!", "action"),   # 3 Wohnung
    ("Du schnappst dir den Hund und rennst.", "action"),   # 4 Straße/Treppe
    ("Dann wird der Himmel weiß.", "stille"),   # 5
    ("Eine Wolke steigt auf, höher als jeder Berg.", "staunen"),   # 6
    ("Strahlender Staub rieselt herunter. Mindestens einen Tag lang darf keiner raus.", "spannung"),   # 7 Keller
    ("Aber das Schlimmste kommt erst noch: der Ruß.", "geheimnis"),   # 8
    ("Er zieht um die ganze Erde und verdunkelt die Sonne.", "traurig"),   # 9 Weltall
    ("In der Wildnis fällt Schnee. Mitten im Sommer.", "traurig"),   # 10
    ("Forscher rechnen weltweit mit neunzig Prozent weniger Ernte.", "traurig"),   # 11 Bauernhof
    ("Also auf einen anderen Planeten fliehen?", "geheimnis"),   # 12
    ("Auf dem Mars kannst du nicht atmen. Auf der Venus schmilzt sogar Blei.", "spannung"),   # 13
    ("Wir haben nur diese eine Erde. Einen Atomkrieg gewinnt darauf niemand.", "aufbau"),   # 14
    ("1983 meldete ein Computer schon fünf Raketen. Ein einziger Mann glaubte ihm nicht.", "geheimnis"),   # 15
    ("Er hatte recht. Es war nur Sonnenlicht auf Wolken.", "triumph"),   # 16
    ("Deshalb kannst du heute mit deinem Hund rausgehen.", "froh"),   # 17
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
EXTRA = {0: 0.2, 1: 0.15, 2: 0.15, 4: 0.4, 5: 0.45, 6: 0.3, 7: 0.2, 8: 0.25, 9: 0.15, 10: 0.2, 11: 0.2, 12: 0.15, 13: 0.2, 14: 0.35, 15: 0.3, 16: 0.25}
