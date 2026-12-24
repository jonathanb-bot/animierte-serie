# Beispiel „Gleich!“ (24.12.) – Format aus Jonathans Vorbild-Video (YouTube -fgNFJCQZGk, Tutorial über „Rick's Clips“):
# kurze „Was wäre, wenn …“-Geschichte (~30 s), 2D-Figuren spielen in einer 3D-Kulisse GENAU das, was der Erzähler sagt.
# Eigene Geschichte (Handlung des Vorbilds nicht 1:1 übernommen): Regel = jedes „Gleich!“ macht dich 20 Jahre älter.
# Aufbau wie im Vorbild: Frage als Hook → Regel sofort zeigen → 3 Steigerungen → gefährlicher Moment → Ausweg → trockene Pointe.
# Runde Zahlen 10 → 30 → 50 → 70 (Gemini sprach „zweiundsiebzig“ teils wie „dreiundsiebzig“). Saat: Der Bart wächst schon bei 30 (Z. 2) → Ernte Z. 11 „Nur der Bart ist geblieben.“
ART = "lustig"
Z = [
    ("Was wäre, wenn du bei jedem „Gleich!“ zwanzig Jahre älter wirst?", "staunen"),   # 0 Hook: mein Gesicht groß, Handy
    ("mama: Bring sofort den Müll raus!", "froh"),                                       # 1 Mama zeigt auf den vollen Müllsack
    ("Ich sag: „Gleich!“ Zack. Dreißig.", "staunen"),                                   # 2 Plopp → ich mit 30 (Bart!)
    ("mama: Müll! Jetzt!", "action"),                                                    # 3 Mama wütend
    ("papa: Jaja, gleich!", "froh"),                                                     # 4 ich (30) mit tiefer Stimme → Plopp
    ("Fünfzig. Graue Haare. Rücken kaputt.", "staunen"),                                 # 5 Hand am Rücken
    ("opa: Gleich, Mama …", "traurig"),                                                  # 6 ich (50) mit Opa-Stimme → Plopp
    ("Siebzig. Jetzt ist meine Mama jünger als ich.", "staunen"),                        # 7 Mama baff, ich mit Stock
    ("Aber noch ein einziges „Gleich“, und es gibt mich nicht mehr.", "spannung"),             # 8 Hand vor dem Mund, Schweiß
    ("Also schlepp ich den Müll raus. Ganz langsam. Sogar eine Schnecke überholt mich.", "action"),   # 9 draußen, Turbo zischt vorbei
    ("Deckel zu. Und ich bin wieder zehn.", "froh"),                                     # 10 Deckel knallt → Plopp → 10
    ("Nur der Bart ist geblieben.", "froh"),                                             # 11 Kind mit langem weißem Bart
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
HANDLUNG = {
    "satz": "Weil ich weiterzocken will, sage ich bei jedem Befehl „Gleich“, dadurch werde ich jedes Mal zwanzig Jahre älter, bis ein einziges Gleich mich auslöschen würde, also schleppe ich als alter Mann den Müll raus und werde wieder zehn, aber der Bart bleibt",
    "wunsch": "weiter am Handy zocken statt den Müll rausbringen",
    "gegner": "Mama, die den Müll sofort draußen haben will",
    "einsatz": 2, "saat": 2, "versuch": 4, "kippt": 7, "entscheidung": 9, "preis": 9, "ernte": 11,
}
# Kurze Pausen wie im Vorbild (Sätze 1,5–3 s, kaum Luft); nach jedem Plopp ein Hauch Platz für das Bild
EXTRA = {1: 0.1, 2: 0.25, 3: 0.05, 4: 0.3, 5: 0.15, 6: 0.3, 7: 0.25, 8: 0.3, 9: 0.2, 10: 0.6}   # vor der Pointe eine echte Pause
