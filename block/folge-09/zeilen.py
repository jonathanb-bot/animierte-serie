# Folge 09 „Gehalt“ (eigenständig, #45/#47/#48): In meiner Stadt bekommen Kinder das Gehalt und Eltern nur fünf Euro Taschengeld.
# Offene Frage: Wem gehört am Ende alles – jemandem, der noch nicht mal sprechen kann? Eskalation ich (3.000 €, Achterbahn im Garten)
# → Papa (5 €, um acht ins Bett) → ganze Stadt (Zehnjähriger kauft die Einkaufsstraße, Eltern-Schlange 2 km) → Welt (Präsidentin ist
# neun, Schule weltweit verboten). Einsatz: Miete, Strom, Essen – nach einer Woche ist jedes Kind pleite. Twist: nur ein Konto ist
# nicht auf null – meine einjährige Schwester (hat nie etwas ausgegeben). Alle verkaufen ihr alles für 1 €, ihr gehört die Stadt.
# Zweiter Twist: ihr erstes Gesetz „Für alle nur noch Brei“ – Opa jubelt. Figurenstimmen: Papa (Orus), Mama (Kore), Opa (Gacrux).
Z = [
    ("In meiner Stadt bekommen Kinder das Gehalt und Eltern nur fünf Euro Taschengeld.", "staunen"),  # 0
    ("Und am Ende gehört alles jemandem, der noch nicht mal sprechen kann.", "geheimnis"),          # 1
    ("Heute ist Zahltag. Dreitausend Euro, nur für mich!", "triumph"),                              # 2
    ("Papa kriegt fünf Euro und muss um acht ins Bett.", "froh"),                                   # 3
    ("papa: Bitte! Nur noch zehn Minuten Fernsehen!", "froh"),                                      # 4
    ("Ich kaufe mir eine Achterbahn. Direkt in unseren Garten.", "triumph"),                        # 5
    ("Aber dann bekommen alle Kinder der Stadt ihr Gehalt.", "spannung"),                           # 6
    ("Ein Zehnjähriger kauft die ganze Einkaufsstraße.", "action"),                                 # 7
    ("Die Eltern stehen für ihr Taschengeld Schlange. Zwei Kilometer lang.", "froh"),               # 8
    ("Und die neue Präsidentin ist neun. Sie verbietet die Schule. Auf der ganzen Welt.", "aufbau"),# 9
    ("Doch dann kommt die erste Rechnung.", "geheimnis"),                                           # 10
    ("Miete, Strom, Essen. Und die Achterbahn ist kaputt.", "spannung"),                            # 11
    ("mama: Tja, Schatz. Willkommen im echten Leben.", "froh"),                                     # 12
    ("Nach einer Woche ist jedes Kind der Stadt pleite.", "spannung"),                              # 13
    ("Alle Konten stehen auf null. Bis auf eins.", "geheimnis"),                                    # 14
    ("Meine kleine Schwester. Sie ist ein Jahr alt.", "spannung"),                                  # 15
    ("Sie hat nie etwas ausgegeben. Sie kann ja noch nicht mal laufen.", "froh"),                   # 16
    ("Also verkauft ihr die ganze Stadt alles. Für einen Euro.", "aufbau"),                         # 17
    ("Die Achterbahn. Die Einkaufsstraße. Sogar das Rathaus.", "action"),                           # 18
    ("Jetzt gehört ihr die ganze Stadt.", "triumph"),                                               # 19
    ("Und ihr erstes Gesetz?", "spannung"),                                                         # 20
    ("Ab heute gibt es für alle nur noch Brei.", "froh"),                                           # 21
    ("opa: Endlich! Ich hab sowieso keine Zähne mehr!", "froh"),                                    # 22
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
