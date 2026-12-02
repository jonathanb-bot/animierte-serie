# Folge 08 „Mitternacht“ (eigenständig, #45/#47/#48): In meiner Stadt wird alles, was du um Mitternacht sagst, eine Stunde lang wahr.
# Offene Frage: Was hat Opa im Schlaf gesagt, das alles verändert? Eskalation ich (eine Million Euro im Zimmer) → Mama (Pool im
# Vorgarten) / Papa (roter Sportwagen) → ganze Stadt (Torte so groß wie ein Haus, Hund so groß wie ein Hochhaus) → Präsident fliegt
# zum Mond (Zähler: drei Milliarden Wünsche). Einsatz: um ein Uhr verschwindet alles – auch die Rakete, mit dem Präsidenten auf dem Mond.
# Twist: Opa murmelt um 0:59 „Ich wünschte, diese Stunde würde nie enden“ – die Uhr bleibt stehen, alles bleibt. Zweiter Twist:
# jetzt ist immer Mitternacht, alles, was irgendwer sagt, wird wahr – Mama: „Jetzt aber sofort ins Bett!“ – Zack. Gute Nacht.
# Figurenstimmen: Papa (Orus), Opa (Gacrux), Mama (Kore).
Z = [
    ("In meiner Stadt wird alles, was du um Mitternacht sagst, eine Stunde lang wahr.", "staunen"), # 0
    ("Und heute Nacht hat mein Opa im Schlaf etwas gesagt, das alles verändert.", "geheimnis"),     # 1
    ("Drei, zwei, eins, Mitternacht!", "spannung"),                                                 # 2
    ("Ich rufe: Ich will eine Million Euro!", "spannung"),                                          # 3
    ("Zack. Mein ganzes Zimmer ist voller Geld.", "triumph"),                                       # 4
    ("Mama will einen Pool. Zack, im Vorgarten.", "froh"),                                          # 5
    ("papa: Und ich will einen roten Sportwagen!", "froh"),                                         # 6
    ("Zack. Er steht schon vor der Tür.", "froh"),                                                  # 7
    ("Aber dann hat die ganze Stadt gleichzeitig gerufen.", "spannung"),                            # 8
    ("Der Bäcker will eine Torte, so groß wie ein Haus.", "froh"),                                  # 9
    ("Mein Nachbar will einen Hund, so groß wie ein Hochhaus.", "froh"),                            # 10
    ("Und der Präsident ruft im Fernsehen: Ich will auf den Mond!", "aufbau"),                      # 11
    ("Zehn Sekunden später fliegt seine Rakete los.", "action"),                                    # 12
    ("Doch um ein Uhr verschwindet alles wieder.", "geheimnis"),                                    # 13
    ("Auch die Rakete. Mit dem Präsidenten auf dem Mond.", "spannung"),                             # 14
    ("Noch eine Minute. Alle starren auf die Uhr.", "spannung"),                                    # 15
    ("Nur mein Opa schläft im Sessel und murmelt etwas.", "geheimnis"),                             # 16
    ("opa: Ich wünschte, diese Stunde würde nie enden.", "geheimnis"),                              # 17
    ("Die Uhr bleibt stehen. Für immer null Uhr neunundfünfzig.", "triumph"),                       # 18
    ("Das Geld bleibt. Der Pool bleibt. Der Riesenhund bleibt.", "triumph"),                        # 19
    ("Und der Präsident bleibt für immer auf dem Mond.", "froh"),                                   # 20
    ("Aber jetzt wird für immer wahr, was irgendwer sagt.", "spannung"),                             # 21
    ("mama: Jetzt aber sofort ins Bett!", "froh"),                                                  # 22
    ("Zack. Gute Nacht.", "stille"),                                                                # 23
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
