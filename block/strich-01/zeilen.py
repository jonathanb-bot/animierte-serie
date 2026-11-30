# strich-01 „Die Verdoppel-Maschine“ – privater Test (Jonathan 29.11.): Strichmännchen-Look wie im Vorbild-Video, Thema Erfindung.
Z = [
    ("Ich hab in unserer Küche eine Maschine gebaut, die alles verdoppelt.", "staunen"),       # 0
    ("Erster Test: ein Keks. Pling! Zwei Kekse.", "froh"),                                      # 1
    ("Zweiter Test: mein Taschengeld. Aus fünf Euro wurden zehn. Dann zwanzig. Dann vierzig.", "triumph"),  # 2
    ("Dann kam Mama in die Küche.", "spannung"),                                                # 3
    ("mama: Was ist das denn für ein Krach hier?", "spannung"),                                 # 4
    ("Sie ist genau in den Strahl gelaufen. Pling!", "spannung"),                               # 5
    ("Jetzt habe ich zwei Mamas. Und beide rufen gleichzeitig: Zimmer aufräumen!", "froh"),    # 6
    ("Ich habe schnell Papa geholt.", "spannung"),                                              # 7
    ("papa: Lass mich mal ran. Ich bin Ingenieur.", "froh"),                                    # 8
    ("Papa hat auf den großen roten Knopf gedrückt. Pling! Pling! Pling!", "triumph"),          # 9
    ("Jetzt stehen sieben Papas in unserer Küche und streiten, wer der echte ist.", "froh"),   # 10
    ("Dann kam Opa rein und hat sich die Maschine ganz ruhig angeschaut.", "geheimnis"),        # 11
    ("opa: Ach, die gute alte Maschine. Die habe ich vor fünfzig Jahren gebaut.", "geheimnis"), # 12
    ("Er hat den Stecker gezogen und mir zugezwinkert.", "geheimnis"),                          # 13
    ("opa: Was glaubst du, warum du zwei Omas hast?", "staunen"),                               # 14
    ("In der Tür standen beide Omas. Und haben gleichzeitig gewunken.", "staunen"),             # 15
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
