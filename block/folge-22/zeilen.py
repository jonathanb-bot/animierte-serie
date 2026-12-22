# ENTWURF „Briefkasten MORGEN“ – Art „Was wäre, wenn du …“ (Bauplan block/bauplan.md). Noch nicht gesprochen.
# Eine einzige Regel: Was hineinkommt, kommt am nächsten Tag DOPPELT zurück. „Aber doppelt“ fällt zweimal: einmal als Drohung, einmal als Belohnung.
# Bild: Pakete stapeln sich auf der Straße bis übers Fenster, keins steckt im Haus. Pause 0,8 s vor der Entscheidung. Eis bei Saat und Ernte gleich zeigen. Schluss: Kanzler im Schlafanzug mit seinem Paket.
Z = [
    ("Was wäre, wenn du jedes Problem einfach auf morgen verschieben könntest?", "staunen"),   # 0
    ("Vor meinem Haus steht ein Briefkasten. Darauf steht: MORGEN.", "geheimnis"),   # 1
    ("Ich werfe die Mathearbeit rein. Und in der Schule weiß keiner mehr davon.", "froh"),   # 2
    ("Also werfe ich den Zahnarzttermin hinterher. Dabei rutscht mir mein Eis in den Schlitz. Mist!", "froh"),   # 3
    ("papa: Passt da auch meine Steuer rein?", "froh"),   # 4
    ("Papa wirft, die ganze Stadt wirft, am Abend sogar der Bundeskanzler.", "aufbau"),   # 5
    ("opa: Und wer holt das morgen alles ab?", "spannung"),   # 6
    ("Um Mitternacht klingelt es. Vor der Tür liegt meine Mathearbeit. Aber doppelt.", "spannung"),   # 7
    ("Dahinter zwanzigtausend Pakete, höher als unser Haus.", "action"),   # 8
    ("Um sieben muss die Straße frei sein, sonst kommt kein Krankenwagen durch.", "spannung"),   # 9
    ("Also wecke ich Papa: Hol dein Paket ab!", "action"),   # 10
    ("papa: Welches Paket? Das hab ich doch weggeworfen!", "froh"),   # 11
    ("Ich könnte alles zurückwerfen. Dann ist heute Ruhe, aber morgen kommt noch mehr.", "spannung"),   # 12
    ("Oder ich schraube den Kasten ab. Dann muss ich da heute durch.", "stille"),   # 13
    ("Ich nehme den Schraubenzieher. Und klingle an jeder Tür: Das hier gehört dir!", "aufbau"),   # 14
    ("Um sieben ist die Straße frei. Und ich schreibe zwei Mathearbeiten.", "triumph"),   # 15
    ("Nur ein kleines Paket liegt noch da.", "geheimnis"),   # 16
    ("Es ist mein Eis. Aber doppelt.", "triumph"),   # 17
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
# Bauteile: Zeilennummern, geprüft von block/drehbuch_pruefen.py
HANDLUNG = {
    "satz": 'Weil ich unangenehme Dinge loswerden will, werfe ich sie in den Kasten, dadurch kommt alles doppelt zurück, also muss ich weiterschieben oder heute alles erledigen',
    "wunsch": 'die Mathearbeit und alles Unangenehme sofort los sein',
    "gegner": 'Papa, der sein Paket nicht zurückhaben will und es leugnet',
    "einsatz": 6,
    "saat": 3,
    "versuch": 11,
    "kippt": 7,
    "entscheidung": 14,
    "preis": 15,
    "ernte": 17,
}
EXTRA = {1: 0.15, 3: 0.2, 5: 0.15, 6: 0.3, 7: 0.3, 8: 0.2, 9: 0.15, 11: 0.2, 12: 0.2, 13: 0.45, 14: 0.15, 15: 0.3, 16: 0.4}
