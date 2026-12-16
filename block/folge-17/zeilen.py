# Folge 17 „Der Tunnel“ – reine Geschichts-Folge (Test, Jonathan 15.12., verbindlich: taeglich/analyse/vorgabe-2026-12-16-tunnel.md; #51/#52).
# Kein „In meiner Stadt“, keine Regel, keine A/B/C-Frage. Ich (8) werde 1966 bei Cu Chi von Soldaten durch den Dschungel gesucht (keine Gewalt im Bild:
# nur Stiefel, Rufe, Taschenlampen, Hund, Hubschrauber in der Ferne), verstecke mich im Busch, finde eine getarnte Holzklappe, krieche hinein.
# Offene Frage: Wer hat das gebaut, wohin führt es? Bauweise im Detail (nur geprüfte Fakten aus der Vorgabe): eng, nur kriechen, bis 10 m tief,
# drei Etagen, Schlafräume, Brunnen, Krankenzimmer, Küche ohne Rauch (Kanäle, kommt weit weg wie Morgennebel heraus), Luftlöcher als Termitenhügel,
# über 200 km. Steigerung: Hund bellt, Licht fällt in den Eingang. Antwort: Eine Frau, die hier unten lebt (seit Wochen), führt mich zum Ausgang
# unter dem Fluss. Auftauchen im Saigon-Fluss. Twist: Das war vor sechzig Jahren – heute bin ich Opa (Gacrux), der Tunnel ist ein Museum und
# wurde für Touristen extra breiter gemacht. Figurenstimmen: Frau (Kore, Präfix mama:), ich heute (Opa, Gacrux).
THEMA = "geschichte"   # Jonathan 16.12.: Geschichts-Folgen → dramatischere Musik (musik/geschichte.wav, tonbib.bett_thema)
Z = [
    ("Ich war acht, als mich Soldaten durch den Dschungel gejagt haben.", "spannung"),                    # 0
    ("Stiefel, Rufe, Taschenlampen. Sie kommen immer näher.", "spannung"),                                 # 1
    ("Ich springe in einen Busch. Und meine Hand greift ins Leere.", "action"),                            # 2
    ("Unter den Blättern ist ein Loch. Mit einer Holzklappe.", "geheimnis"),                               # 3
    ("Ich krieche hinein und ziehe sie zu. Direkt über mir: Stiefel.", "spannung"),                        # 4
    ("Wer hat dieses Loch gebaut? Und wohin führt es?", "geheimnis"),                                      # 5
    ("Der Gang ist so eng, dass ich nur kriechen kann. Immer tiefer. Zehn Meter.", "spannung"),            # 6
    ("Drei Etagen. Schlafräume, ein Brunnen, sogar ein Krankenzimmer.", "staunen"),                        # 7
    ("Eine Küche mit Feuer. Aber wo ist der Rauch?", "geheimnis"),                                         # 8
    ("Er zieht durch lange Kanäle und kommt weit weg heraus. Wie Morgennebel.", "staunen"),                # 9
    ("Und die Luftlöcher oben sind als Termitenhügel getarnt.", "staunen"),                                # 10
    ("Über zweihundert Kilometer Gänge. Eine ganze Stadt unter der Erde.", "staunen"),                     # 11
    ("Doch dann bellt oben ein Hund. Licht fällt in den Eingang.", "spannung"),                            # 12
    ("Eine Frau packt meine Hand. Sie lebt hier unten. Seit Wochen.", "spannung"),                         # 13
    ("mama: Hier entlang. Schnell!", "action"),                                                            # 14
    ("Der letzte Gang endet im Wasser. Der Ausgang liegt unter dem Fluss.", "spannung"),                   # 15
    ("Luft anhalten. Und tauchen!", "action"),                                                             # 16
    ("Ich komme im Saigon-Fluss hoch. Die Soldaten sind nur noch kleine Lichter.", "triumph"),             # 17
    ("Das war vor sechzig Jahren.", "geheimnis"),                                                          # 18
    ("opa: Heute ist mein Tunnel ein Museum. Und für die Touristen wurde er extra breiter gemacht.", "froh"),  # 19
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
