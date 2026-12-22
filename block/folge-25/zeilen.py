# b25 (26.12.) „Was wäre, wenn heute ein Atomkrieg beginnt?“ (Auftrag Jonathan 22.12.: neue Welten ausprobieren). Jonathan 22.12.: Explosion ausführlicher, „direkt einplanen“.
# Sachlich, keine Verletzten, kein Grusel (#54). Neutraler Erzähler Orus + Musik geschichte.wav (THEMA). Du-Form (#31).
# Belegt (22.12. geprüft): ICBM Russland–USA ≈ 30 min (UCS, NTI) · mindestens 24 h drinnen bleiben, Keller/Hausmitte (ready.gov, FEMA) · großer Krieg USA–Russland:
# Feuerball Trinity: nach 2 s 2.000 Fuß ≈ 600 m breit (OSTI, Manhattan Project) · Licht vor Druckwelle, Druckwelle anfangs Überschall, Pilz = aufsteigender Feuerball zieht Staub nach (Glasstone & Dolan, FM 8-9)
#   150 Mio. t Ruß, Kalorien aus Ernten weltweit ≈ −90 % nach 3–4 Jahren (Xia u. a. 2022, Nature Food; Modellrechnung) · 26.9.1983 Stanislaw Petrow: 5 gemeldete
#   Raketen, Fehlalarm durch Sonnenlicht auf hohen Wolken (APS News, Wikipedia) · Venus ≈ 465 °C, Blei schmilzt bei 327 °C (Lehrbuchwissen).
ART = "ernst"   # Musik + Erzähler nach Videoart (Jonathan 22.12.)
Z = [
    ("Was wäre, wenn heute ein Atomkrieg beginnt?", "spannung"),   # 0 Großstadt
    ("Dein Handy schrillt. In der ganzen Stadt heulen Sirenen.", "action"),   # 1
    ("Von Kontinent zu Kontinent braucht eine Rakete nur etwa dreißig Minuten.", "spannung"),   # 2 Weltall
    ("mama: Weg vom Fenster! In den Keller!", "action"),   # 3 Wohnung
    ("Du schnappst dir den Hund und rennst.", "action"),   # 4 Straße/Treppe
    ("Dann wird der Himmel weiß. Noch hört man nichts.", "stille"),   # 5
    ("Der Feuerball des allerersten Tests war nach zwei Sekunden sechshundert Meter breit.", "staunen"),   # 6
    ("Handys, Licht, Internet: Alles fällt aus.", "spannung"),   # 7
    ("Dann kommt die Druckwelle, anfangs schneller als der Schall.", "action"),   # 8
    ("Sie biegt Bäume um. Kilometer weiter zerspringen Fenster.", "action"),   # 9
    ("Im Keller wackeln die Dosen. Jetzt erst hörst du den Knall.", "stille"),   # 10
    ("Der Feuerball steigt auf und saugt Staub mit hoch. So entsteht der Pilz.", "staunen"),   # 11
    ("Nach wenigen Minuten ist er höher als jeder Berg.", "staunen"),   # 12
    ("Strahlender Staub rieselt herunter. Mindestens einen Tag lang darf keiner raus.", "spannung"),   # 7 Keller
    ("Aber das Schlimmste kommt erst noch: der Ruß.", "geheimnis"),   # 8
    ("Er zieht um die ganze Erde und verdunkelt die Sonne.", "traurig"),   # 9 Weltall
    ("In der Wildnis fällt Schnee. Mitten im Sommer.", "traurig"),   # 10
    ("Forscher rechnen weltweit mit neunzig Prozent weniger Ernte.", "traurig"),   # 11 Bauernhof
    ("Also auf einen anderen Planeten fliehen?", "geheimnis"),   # 12
    ("Auf dem Mars kannst du nicht atmen. Auf der Venus schmilzt sogar Blei.", "spannung"),   # 13
    ("Wir haben nur diese eine Erde. Einen Atomkrieg gewinnt niemand.", "aufbau"),   # 14
    ("1983 meldete ein Computer fünf Raketen. Ein einziger Mann glaubte ihm nicht.", "geheimnis"),   # 15
    ("Er hatte recht. Es war nur Sonnenlicht auf Wolken.", "triumph"),   # 16
    ("Deshalb kannst du heute mit deinem Hund rausgehen.", "froh"),   # 17
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
EXTRA = {4: 0.3, 5: 0.45, 10: 0.3, 12: 0.15, 20: 0.25, 22: 0.1}
