# Folge 14 „Kinder-Bürgermeister“ (eigenständig, #45/#47/#48; aktuell.md 12.12.: Wunsch-/Rollentausch-Regel zuerst, Satz 1 nur Regel + Zahl
# ≤ 12 Wörter, Satz 2 Geständnis mit Bild, 70–80 s; Regel Nr. 1 der neuen Liste).
# In meiner Stadt ist jeden Montag das jüngste Kind 24 Stunden Bürgermeister. Geständnis: ich habe heute Nacht schon 100 Gesetze geschrieben.
# Eskalation: ich (Lehrer machen unsere Hausaufgaben) → Familie (Papa: „Jawohl, Herr Bürgermeister!“) → Stadt (1.000 € pro Kind und Tag, 12.000 Kinder =
# 12 Mio. € am Tag) → Welt (Kinder in 190 Ländern wollen einen Kinder-Montag). Offene Frage (Opa): „Vor sechzig Jahren hat ein Kind nicht
# mehr aufgehört.“ Einsatz: Stadtkasse leer, um Mitternacht muss ich alles zurückzahlen, sonst nimmt die Stadt unser Haus (Mama).
# Wendung: 23:59 Gesetz 100 „Ab heute ist jeden Tag Montag!“ → Mitternacht, immer noch Montag. Twist: Opa hat genau das vor 60 Jahren
# auch gemacht – seit 22.000 Tagen ist Montag. Schluss-Twist: mein Gesetz drei gilt jetzt auch jeden Tag – jeden Tag 12 Mio. € mehr Schulden.
# Figurenstimmen: Papa (Orus), Opa (Gacrux), Mama (Kore).
Z = [
    ("In meiner Stadt ist jeden Montag das jüngste Kind vierundzwanzig Stunden Bürgermeister.", "staunen"),  # 0
    ("Und heute bin ich dran. Ich habe heute Nacht schon hundert Gesetze geschrieben.", "spannung"),         # 1
    ("Gesetz eins: Ab heute machen die Lehrer unsere Hausaufgaben!", "triumph"),                                              # 2
    ("Gesetz zwei: Papa muss mich Herr Bürgermeister nennen.", "froh"),                                       # 3
    ("papa: Jawohl, Herr Bürgermeister!", "froh"),                                                            # 4
    ("Gesetz drei: Jedes Kind bekommt tausend Euro. Jeden Tag!", "triumph"),                                  # 5
    ("Zwölftausend Kinder. Das sind zwölf Millionen Euro am Tag!", "action"),                                 # 6
    ("Und im Fernsehen: Kinder in hundertneunzig Ländern wollen auch einen Kinder-Montag.", "spannung"),       # 7
    ("Nur Opa wird ganz blass.", "geheimnis"),                                                                # 8
    ("opa: Vor sechzig Jahren hat ein Kind nicht mehr aufgehört.", "geheimnis"),                              # 9
    ("Dann zeigt mir der echte Bürgermeister die Stadtkasse. Sie ist leer.", "spannung"),                     # 10
    ("Um Mitternacht muss ich alles zurückzahlen. Sonst nimmt die Stadt unser Haus.", "spannung"),            # 11
    ("mama: Zwölf Millionen Euro? Bist du verrückt?", "spannung"),                                            # 12
    ("Es ist dreiundzwanzig Uhr neunundfünfzig. Ich habe noch ein Gesetz.", "spannung"),                     # 13
    ("Gesetz hundert: Ab heute ist jeden Tag Montag!", "triumph"),                                            # 14
    ("Mitternacht. Und es ist immer noch Montag. Ich muss nie zurückzahlen!", "triumph"),                    # 15
    ("Nur Opa grinst.", "geheimnis"),                                                                         # 16
    ("opa: Genau das habe ich vor sechzig Jahren auch gemacht.", "froh"),                                     # 17
    ("Darum ist bei uns seit zweiundzwanzigtausend Tagen Montag.", "staunen"),                                # 18
    ("Aber mein Gesetz drei gilt jetzt auch jeden Tag.", "spannung"),                                               # 19
    ("Jeden Tag zwölf Millionen Euro mehr Schulden. Für immer.", "spannung"),                        # 20
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
