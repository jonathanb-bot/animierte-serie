# Folge 06 „Nein“ (eigenständig, #45/#47/#48): In meiner Stadt bekommst du zehn Euro für jedes Nein – jedes Ja kostet fünfzig.
# Offene Frage: Ich habe eine Million, kann mir aber kein Eis kaufen – warum? Eskalation ich → Mama/Opa → Papa + 2.000 Leute am Bäcker
# → Präsident im Fernsehen, weltweit kein Brot. Twist: Ich nicke nur (kein Ja = kein Geld weg). Zweiter Twist: neue Regel „Nicken kostet
# hundert Euro“ – und Opa nickt beim Fernsehen jeden Abend ein. Figurenstimmen: Mama (Kore), Opa (Gacrux), Papa (Orus).
Z = [
    ("In meiner Stadt bekommst du zehn Euro für jedes Nein.", "staunen"),             # 0
    ("Aber jedes Ja kostet dich fünfzig Euro.", "spannung"),                          # 1
    ("Ich habe schon eine Million auf dem Konto.", "triumph"),                        # 2
    ("Und trotzdem kann ich mir kein einziges Eis kaufen.", "spannung"),              # 3
    ("mama: Willst du Frühstück?", "froh"),                                           # 4
    ("Nein! Zehn Euro.", "froh"),                                                     # 5
    ("Opa sagt seit drei Wochen nur noch Nein.", "froh"),                             # 6
    ("opa: Nein! Nein! Nein! Nein!", "froh"),                                         # 7
    ("Er hat jetzt mehr Geld als die Bank.", "triumph"),                              # 8
    ("Aber dann kam das große Problem.", "spannung"),                                 # 9
    ("Beim Bäcker fragt man dich: Möchten Sie bezahlen?", "spannung"),                # 10
    ("papa: Nein! Natürlich nicht!", "froh"),                                         # 11
    ("Und hinter ihm sagen zweitausend Leute dasselbe.", "aufbau"),                   # 12
    ("Die ganze Stadt ist Millionär. Und hat Hunger.", "spannung"),                   # 13
    ("Sogar der Präsident sagt im Fernsehen nur noch Nein.", "froh"),                 # 14
    ("Seit Montag wurde auf der ganzen Welt kein Brot verkauft.", "spannung"),        # 15
    ("Mein Bauch knurrt lauter als Opas Fernseher.", "froh"),                         # 16
    ("Dann hatte ich eine Idee.", "geheimnis"),                                       # 17
    ("Die Eisverkäuferin fragt: Möchtest du ein Eis?", "spannung"),                   # 18
    ("Ich sage nichts. Ich nicke nur.", "geheimnis"),                                 # 19
    ("Null Euro weg. Und ein Eis in meiner Hand.", "triumph"),                        # 20
    ("Eine Stunde später nickt die ganze Stadt.", "triumph"),                         # 21
    ("Am nächsten Morgen gab es eine neue Regel.", "spannung"),                       # 22
    ("Jedes Nicken kostet hundert Euro.", "spannung"),                                # 23
    ("Und Opa nickt beim Fernsehen jeden Abend ein.", "froh"),                        # 24
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
