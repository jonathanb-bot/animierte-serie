# Folge 07 „Handy-Zentimeter“ (eigenständig, #45/#47/#48): In meiner Stadt kostet dich jede Stunde am Handy zehn Zentimeter.
# Offene Frage: Warum ist Opa plötzlich der wichtigste Mensch der Stadt? Eskalation ich (Minecraft, kleiner als der Küchentisch)
# → Mama (Rezept) / Papa (Fußball, kleiner als der Hund) → ganze Stadt (keiner größer als ein Hydrant, Bus-Stufe) → Präsident auf
# dem Rednerpult, acht Milliarden Menschen geschrumpft. Auflösung: Opa hatte nie ein Handy – er ist der Riese, trägt die Familie,
# wird Bürgermeister. Twist: Wir schenken ihm sein erstes Handy – „Wie geht denn dieses Minecraft?“ – zwölf Stunden später sind
# wir endlich wieder alle gleich groß. Figurenstimmen: Mama (Kore), Papa (Orus), Opa (Gacrux).
Z = [
    ("In meiner Stadt kostet dich jede Stunde am Handy zehn Zentimeter.", "staunen"),   # 0
    ("Und ich habe gestern fünf Stunden Minecraft gespielt.", "spannung"),              # 1
    ("Heute Morgen ist der Küchentisch größer als ich.", "spannung"),                   # 2
    ("Aber mein Opa ist plötzlich der wichtigste Mensch der Stadt.", "geheimnis"),      # 3
    ("mama: Nur noch ein Rezept, dann leg ich es weg!", "froh"),                        # 4
    ("Zack. Mama ist zehn Zentimeter kleiner.", "froh"),                                # 5
    ("Papa schaut jeden Abend Fußball auf dem Handy.", "aufbau"),                       # 6
    ("papa: Nur noch ein Spiel, dann hör ich auf!", "froh"),                            # 7
    ("Jetzt ist unser Hund größer als Papa.", "froh"),                                  # 8
    ("Aber dann wurde es richtig schlimm.", "spannung"),                                # 9
    ("Die ganze Stadt starrt den ganzen Tag aufs Handy.", "aufbau"),                    # 10
    ("Nach einer Woche ist keiner mehr größer als ein Hydrant.", "spannung"),           # 11
    ("Der Bus hält, aber keiner kommt mehr die Stufe hoch.", "froh"),                   # 12
    ("Sogar der Präsident muss jetzt auf seinem Rednerpult stehen.", "froh"),           # 13
    ("Auf der ganzen Welt sind acht Milliarden Menschen geschrumpft.", "spannung"),     # 14
    ("Nur einer ist noch genauso groß wie früher.", "geheimnis"),                       # 15
    ("Mein Opa. Er hatte noch nie ein Handy.", "triumph"),                              # 16
    ("Jetzt trägt er die ganze Familie auf seinen Schultern.", "froh"),                 # 17
    ("Und die ganze Stadt wählt ihn zum Bürgermeister.", "triumph"),                    # 18
    ("Zu seinem Geburtstag schenken wir ihm etwas ganz Besonderes.", "geheimnis"),      # 19
    ("Sein allererstes Handy.", "spannung"),                                            # 20
    ("opa: Wie geht denn dieses Minecraft?", "froh"),                                   # 21
    ("Zwölf Stunden später.", "spannung"),                                              # 22
    ("Jetzt sind wir endlich wieder alle gleich groß.", "triumph"),                     # 23
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
