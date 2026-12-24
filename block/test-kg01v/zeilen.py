# test-kg01 „Langeweile“ – 1-Minuten-Test im Aufbau von Kurzgesagt (Auftrag Jonathan 24.12.), Querformat 16:9, Erklärer in Du-Form.
# Bauplan = erste Minute von Kurzgesagt „Fett ist das gefährlichste Organ“ (Analyse: reports/Vorbild Kurzgesagt – genaue Analyse und Vergleich.md),
# Inhalt, Figuren und Bilder sind unsere eigenen. Fakten: Wilson et al. 2014 (Science, „Just think“): 12 von 18 Männern (67 %) und
# 6 von 24 Frauen (25 %) gaben sich lieber einen Stromschlag, als 15 Minuten nur zu denken. Die Rolle der Langeweile für unsere Vorfahren ist eine Vermutung.
ART = "weltall"   # Sadaltager: begeisterter, kluger Wissenschafts-Erzähler (Kurzgesagt-Ton); Musik beim Mischen: MUSIK=lustig (hintergrund.wav)

Z = [
    ("Langeweile ist das nützlichste Gefühl, das du hast. Ja, Langeweile.", "geheimnis"),                                  # 0  Behauptung + „Ja, …“
    ("Sie gilt als nutzlos. Als Zeitverschwendung. Als das, was passiert, wenn auf dem Sofa einfach gar nichts passiert.", "froh"), # 1  Vorurteil als Bild
    ("Dabei ist sie ein Alarm. Sie sagt dir: Was du gerade tust, reicht nicht. Such dir was Neues.", "staunen"),             # 2  Begriff als Figur mit Requisit
    ("Nur kommt sie heute kaum noch zu Wort.", "spannung"),                                                                 # 3  „zu viel“: Flut von Bildschirmen
    ("In einem Versuch sollten Menschen fünfzehn Minuten allein mit ihren Gedanken sitzen. Oder sich selbst einen Stromschlag geben.", "spannung"), # 4  Zahl gegen Zahl
    ("Zwei Drittel der Männer und ein Viertel der Frauen drückten lieber den Knopf. Ein voller Erfolg.", "froh"),           # 5  Ironie: Konfetti
    ("Warum halten wir Langeweile so schlecht aus? Ablenkung. Gewohnheit. Und ein Gehirn, das Neues liebt.", "geheimnis"),  # 6  Dreiteilung mit Etiketten
    ("Für unsere Vorfahren war sie vermutlich überlebenswichtig. Wem in der Höhle langweilig war, der ging los. Und fand vielleicht etwas Neues.", "staunen"), # 7  Urzeit-Slapstick
    ("Heute muss niemand mehr losgehen. Die nächste Ablenkung liegt schon in deiner Hand.", "froh"),                       # 8  Bildreim: dieselbe Pose heute
    ("Und dein Gehirn findet das großartig.", "froh"),                                                                      # 9  Pointe, Riesengesicht
    ("Was passiert also in deinem Kopf, wenn dir langweilig ist? Und warum könnte genau das dich klüger machen?", "geheimnis"), # 10 offene Frage → Kapitel
]
EXTRA = {0: 0.45, 1: 0.3, 2: 0.3, 3: 0.35, 4: 0.3, 5: 0.45, 6: 0.3, 7: 0.3, 8: 0.25, 9: 0.4}
KAPITEL = [(0, "Langeweile")]
