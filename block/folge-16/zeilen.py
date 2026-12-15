# Folge 16 „Tunnel“ (eigenständig, #45/#47/#48; #52: freier Einstieg ohne „In meiner Stadt“; #51: Geschichte – Tunnel von Cu Chi, Vietnamkrieg,
# nur Bauweise und Tricks, keine Gewalt im Bild). aktuell.md 12.12.: Satz 1 Zahl + unmögliches Bild ≤ 12 Wörter, Satz 2 Geständnis mit Bild, 70–80 s.
# Unter meinem Bett beginnt ein Tunnel, 200 km lang. Geständnis/offene Frage: Ich habe darin eine Küche gefunden – der Ofen war noch warm (wer?).
# Drei Etagen (Schlafräume, Brunnen, Krankenzimmer), Eingänge so klein, dass nur Kinder durchpassen. Eskalation: ich (2 Minuten zur Schule) →
# Familie (Papa bleibt mit dem Bauch stecken) → Stadt (Tickets 5 €, 1.000 Kinder = 5.000 €) → Welt (Fernsehen: längster Kindertunnel der Welt).
# Opa erkennt die Bauweise: Vietnamkrieg, Cu Chi – über 200 km Gänge auf drei Etagen, Küchenrauch weit weg geleitet, oben wie Nebel (Fakten geprüft).
# Twist: Opa weiß, wer jeden Abend kocht – Mama, mit eigenem Eingang hinter dem Kühlschrank (dreht Zeile 1 und „nur Kinder passen durch“ um).
# Schluss: Seitdem kostet jede Fahrt zehn Euro – an Mama. Figurenstimmen: Papa (Orus), Opa (Gacrux), Mama (Kore).
Z = [
    ("Unter meinem Bett beginnt ein Tunnel. Zweihundert Kilometer lang.", "staunen"),                        # 0
    ("Und gestern habe ich darin eine Küche gefunden. Der Ofen war noch warm.", "geheimnis"),                # 1
    ("Drei Etagen. Schlafräume, ein Brunnen, sogar ein Krankenzimmer.", "spannung"),                         # 2
    ("Die Eingänge sind so klein, dass nur Kinder durchpassen.", "spannung"),                                # 3
    ("Also krieche ich nur noch unterirdisch zur Schule. Zwei Minuten statt zwanzig!", "action"),            # 4
    ("Dann will Papa auch mal. Er bleibt mit dem Bauch stecken.", "froh"),                                   # 5
    ("papa: Ich stecke fest! Holt mich hier raus!", "action"),                                               # 6
    ("Also verkaufe ich Tickets. Fünf Euro pro Fahrt.", "froh"),                                             # 7
    ("Am nächsten Morgen stehen tausend Kinder an. Fünftausend Euro!", "triumph"),                           # 8
    ("Sogar das Fernsehen kommt: längster Kindertunnel der Welt!", "spannung"),                              # 9
    ("Nur Opa wird ganz blass.", "geheimnis"),                                                               # 10
    ("opa: So haben sie im Vietnamkrieg gebaut. In Cu Chi.", "geheimnis"),                                   # 11
    ("Dort gruben Menschen über zweihundert Kilometer Gänge. Auf drei Etagen.", "staunen"),                  # 12
    ("Den Rauch der Küchen leiteten sie weit weg. Er sah aus wie Nebel.", "geheimnis"),                      # 13
    ("opa: Und ich weiß, wer da unten jeden Abend kocht.", "spannung"),                                      # 14
    ("Mama. Sie hat einen eigenen Eingang. Hinter dem Kühlschrank.", "spannung"),                            # 15
    ("mama: Zehn Jahre hatte ich da unten meine Ruhe!", "froh"),                                             # 16
    ("Seitdem kostet jede Fahrt zehn Euro. An Mama.", "triumph"),                                            # 17
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
