# Folge 15 „Goldener Stift“ (eigenständig, #45/#47/#48; aktuell.md 12.12.: Wunsch-Regel mit Geld für dich als Kind, Satz 1 nur Regel + Zahl
# ≤ 12 Wörter, Satz 2 Geständnis mit Bild, 70–80 s; Regel „Für jede Eins tausend Euro“ aus der Liste der nächsten Regeln).
# In meiner Stadt bekommst du für jede Eins tausend Euro. Geständnis: ich habe einen goldenen Stift gefunden, der nur Einsen schreibt.
# Eskalation: ich (10 Arbeiten, 10 Einsen = 10.000 €) → Familie (Papa: erste Eins seines Lebens, Führerschein) → Stadt (Schlange vor dem Haus,
# 50.000 Einsen, 100 € pro Eins = 5 Mio. € für mich) → Welt (Fernsehen: klügste Stadt der Welt). Offene Frage (Opa): „Den habe ich vor fünfzig
# Jahren weggeworfen. Aus gutem Grund.“ Wendung: Eilmeldung – ab sofort kostet jede Eins tausend Euro, auch die von heute → alle wollen
# 50 Mio. € von mir (Mama: „Wirf das Ding weg!“). Twist: Ich werfe den Stift weg – am nächsten Morgen liegt er wieder auf meinem Tisch.
# Schluss: „Und heute schreibe ich zehn Arbeiten.“ Figurenstimmen: Papa (Orus), Opa (Gacrux), Mama (Kore).
Z = [
    ("In meiner Stadt bekommst du für jede Eins tausend Euro.", "staunen"),                                   # 0
    ("Und ich habe gestern einen goldenen Stift gefunden. Er schreibt nur Einsen.", "spannung"),              # 1
    ("Mathe: Eins! Deutsch: Eins! Englisch: Eins!", "triumph"),                                               # 2
    ("Zehn Arbeiten, zehn Einsen. Zehntausend Euro an einem Tag!", "action"),                                 # 3
    ("Dann leiht sich Papa den Stift. Für seine Führerscheinprüfung.", "froh"),                               # 4
    ("papa: Eine Eins! Zum ersten Mal in meinem Leben!", "triumph"),                                          # 5
    ("Am nächsten Morgen steht die halbe Stadt vor unserem Haus.", "spannung"),                               # 6
    ("Jeder will den Stift. Ich verleihe ihn. Hundert Euro pro Eins.", "froh"),                               # 7
    ("Fünfzigtausend Einsen. Fünf Millionen Euro für mich!", "action"),                                       # 8
    ("Im Fernsehen heißt es: die klügste Stadt der Welt!", "spannung"),                                       # 9
    ("Nur Opa starrt den Stift an.", "geheimnis"),                                                            # 10
    ("opa: Den habe ich vor fünfzig Jahren weggeworfen. Aus gutem Grund.", "geheimnis"),                      # 11
    ("Dann kommt eine Eilmeldung: Zu viele Einsen!", "spannung"),                                             # 12
    ("Ab sofort kostet jede Eins tausend Euro. Auch die von heute.", "spannung"),                             # 13
    ("Und alle fünfzigtausend wollen das Geld von mir!", "action"),                                           # 14
    ("mama: Fünfzig Millionen? Wirf das Ding sofort weg!", "spannung"),                                       # 15
    ("Ich werfe den Stift ganz weit weg.", "spannung"),                                                       # 16
    ("Am nächsten Morgen liegt er wieder auf meinem Tisch.", "geheimnis"),                                    # 17
    ("Und heute schreibe ich zehn Arbeiten.", "spannung"),                                                    # 18
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
