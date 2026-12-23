# b26 „Umtausch“ – Art „In meiner Stadt …“, 27.12. (Tage nach Weihnachten = echte Umtauschzeit). Bauplan block/bauplan.md.
# Regel: Am Schalter tauschst du alles gegen etwas anderes, nur bis 18 Uhr rückgängig. Ausgenutzt wird sie zuerst mit Omas Pulli.
# Saat: zerknüllter Zettel in Bruders Faust (Zeile 4 gehört, Zeile 5 gesehen) und sein Teddy im Regal des Ladens (nur Bild). Ernte: Der Zettel ist ein Kassenbon.
ART = "lustig"
Z = [
    ("In meiner Stadt kannst du alles umtauschen. Sogar Menschen.", "staunen"),   # 0
    ("Und heute tausche ich meinen kleinen Bruder um. Er hat meine Konsole in die Badewanne geworfen!", "froh"),   # 1
    ("Omas Kratzpulli habe ich schon getauscht. Gegen ein Fahrrad!", "froh"),   # 2
    ("papa: Kein Problem! Ich tausche meinen Chef.", "froh"),   # 3
    ("Mein Bruder steht im Karton und hält einen Zettel fest. Den zeigt er mir nicht.", "geheimnis"),   # 4
    ("Also Stempel drauf. Weg ist er.", "action"),   # 5
    ("Der neue Bruder ist perfekt. Er räumt auf und schenkt mir seinen Nachtisch.", "froh"),   # 6
    ("Aber er lacht nie. Kein einziges Mal.", "stille"),   # 7
    ("mama: Wo ist dein Bruder?", "spannung"),   # 8
    ("Es ist zehn vor sechs. Um sechs schließt der Laden, dann bleibt er für immer weg!", "spannung"),   # 9
    ("Also renne ich los. Aber die halbe Stadt steht Schlange.", "action"),   # 10
    ("Ich drängle mich vor. Doch da steht Papas Chef und schickt mich ganz nach hinten!", "action"),   # 11
    ("Eine Minute vor sechs. Zurücktauschen kostet alles, was ich habe.", "spannung"),   # 12
    ("Fahrrad, Handy, mein ganzes Geld. Ich schiebe alles über den Tisch.", "aufbau"),   # 13
    ("Der Karton geht auf. Und mein Bruder lacht.", "triumph"),   # 14
    ("Dann gibt er mir den Zettel. Es ist ein Kassenbon.", "traurig"),   # 15
    ("Er hat seinen Teddy umgetauscht. Gegen eine neue Konsole. Für mich.", "traurig"),   # 16
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
HANDLUNG = {
    "satz": "Weil ich meinen Bruder loswerden will, tausche ich ihn um, dadurch ist er bald für immer weg, also muss ich ihn verlieren oder alles hergeben, was ich habe",
    "wunsch": "heute den nervigen Bruder gegen einen besseren tauschen",
    "gegner": "Papas umgetauschter Chef, der mich in der Schlange nach hinten schickt",
    "einsatz": 1, "saat": 4, "versuch": 11, "kippt": 9, "entscheidung": 13, "preis": 13, "ernte": 16,
}
EXTRA = {0: 0.15, 1: 0.15, 3: 0.15, 4: 0.2, 5: 0.3, 7: 0.4, 8: 0.3, 9: 0.15, 11: 0.25, 12: 0.3, 13: 0.4, 14: 0.35, 15: 0.4}
