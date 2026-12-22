# ENTWURF „Briefkasten MORGEN“ – Art „Was wäre, wenn du …“ (Bauplan block/bauplan.md, Muster Wunsch-Gegenstand). Noch nicht gesprochen.
# Eine einzige Regel: Was hineinkommt, kommt am nächsten Tag DOPPELT zurück. „Aber doppelt“ fällt zweimal: einmal als Drohung, einmal als Belohnung.
# Bild: Pakete stapeln sich auf der Straße bis übers Fenster, keins steckt im Haus. Pause 0,8 s vor der Entscheidung. Farbe/Kamera des Eises bei Saat und Ernte gleich.
Z = [
    ("Was wäre, wenn du jedes Problem einfach auf morgen verschieben könntest?", "staunen"),   # 0
    ("Vor meinem Haus steht seit gestern ein Briefkasten. Darauf steht: MORGEN.", "geheimnis"),   # 1
    ("Ich werfe die Mathearbeit rein. In der Schule weiß keiner mehr davon.", "froh"),   # 2
    ("Also werfe ich auch den Zahnarzttermin und den Müll hinterher.", "froh"),   # 3
    ("Dabei rutscht mir das Eis aus der Hand, genau in den Schlitz. Mist!", "froh"),   # 4
    ("opa: Und wer holt das morgen alles ab?", "spannung"),   # 5
    ("papa: Passt da auch meine Steuer rein?", "froh"),   # 6
    ("Papa wirft, die Nachbarn werfen, bald steht die ganze Stadt Schlange.", "aufbau"),   # 7
    ("Um Mitternacht klingelt es. Vor der Tür liegt meine Mathearbeit. Aber doppelt.", "spannung"),   # 8
    ("Dahinter zwanzigtausend Pakete, höher als unser Haus. Alle bei mir.", "action"),   # 9
    ("Um sieben muss die Straße frei sein, sonst kommt kein Krankenwagen durch.", "spannung"),   # 10
    ("Ich könnte alles zurückwerfen. Dann ist heute Ruhe, aber morgen kommt noch mehr.", "spannung"),   # 11
    ("Oder ich schraube den Kasten ab. Dann muss ich da heute durch.", "stille"),   # 12
    ("Ich nehme den Schraubenzieher. Und klingle an jeder Tür: Das hier gehört dir.", "aufbau"),   # 13
    ("Um sieben ist die Straße frei. Und ich schreibe zwei Mathearbeiten.", "triumph"),   # 14
    ("mama: Zweimal Fünf?!", "froh"),   # 15
    ("Nur ein kleines Paket liegt noch da. Für mich.", "geheimnis"),   # 16
    ("Es ist mein Eis. Aber doppelt.", "triumph"),   # 17
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
# Bauteile: Zeilennummern, geprüft von block/drehbuch_pruefen.py
HANDLUNG = {
    "satz": 'Weil ich unangenehme Dinge loswerden will, werfe ich sie in den Kasten, dadurch kommt alles doppelt zurück, also muss ich weiterschieben oder heute alles erledigen',
    "wunsch": 'die Mathearbeit und alles Unangenehme sofort los sein',
    "gegner": 'Opa: Er will den Kasten weghaben, weil Liegengebliebenes wächst. Papa hält dagegen und macht es schlimmer',
    "einsatz": 5,
    "saat": 4,
    "versuch": 8,
    "kippt": 9,
    "entscheidung": 13,
    "preis": 14,
    "ernte": 17,
}
