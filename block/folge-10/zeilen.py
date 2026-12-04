# Folge 10 „Rückwärts“ (eigenständig, #45/#47/#48): In meiner Stadt ist alles gratis – aber nur, wenn du rückwärts läufst.
# Gegenregel mit Zahl: jeder Schritt nach vorne kostet 1.000 €. Persönliches Problem: ich kann nicht rückwärts laufen.
# Offene Frage: Wie rettet ausgerechnet das zehntausend Menschen? Eskalation ich (−5.000 € beim Bäcker) → Familie (Papa läuft
# rückwärts ins Autohaus: Sportwagen gratis, Mama drei Einkaufswagen gratis) → ganze Stadt (alle rückwärts, sogar Busse, Rückwärts-Marathon 10.000 Läufer)
# → Welt (Flugzeuge fliegen rückwärts). Wendung: rückwärts sieht keiner, wo er hinläuft – ein Bus kommt rückwärts auf die Läufer zu,
# nur ich sehe ihn, weil ich als Einziger nach vorne schaue. Einsatz: 100 Schritte = 100.000 €, ich renne trotzdem → pleite.
# Twist: 10.000 Leute drehen sich um und machen einen Schritt auf mich zu → 10 Millionen €, die Stadt schenkt sie mir.
# Figurenstimmen: Papa (Orus), Mama (Kore), Opa (Gacrux).
Z = [
    ("In meiner Stadt ist alles gratis. Aber nur, wenn du rückwärts läufst.", "staunen"),             # 0
    ("Jeder Schritt nach vorne kostet tausend Euro. Und ich kann nicht rückwärts laufen.", "spannung"), # 1
    ("Am Ende rettet genau das zehntausend Menschen.", "geheimnis"),                                  # 2
    ("Papa läuft rückwärts ins Autohaus. Neuer Sportwagen: null Euro.", "froh"),                       # 3
    ("papa: Gratis! Ich kann ihn halt nur rückwärts fahren!", "froh"),                                 # 4
    ("Mama schiebt rückwärts drei volle Einkaufswagen aus dem Laden.", "triumph"),                    # 5
    ("mama: Null Euro! Ich liebe diese Stadt!", "froh"),                                              # 6
    ("Und ich? Ein Schritt zum Bäcker. Minus tausend Euro.", "spannung"),                             # 7
    ("Ich stolpere noch viermal. Minus fünftausend.", "spannung"),                                    # 8
    ("Bald läuft die ganze Stadt rückwärts. Sogar die Busse.", "action"),                             # 9
    ("Beim Rückwärts-Marathon laufen zehntausend Leute mit.", "aufbau"),                              # 10
    ("Und auf der ganzen Welt fliegen Flugzeuge jetzt rückwärts.", "froh"),                           # 11
    ("Doch rückwärts sieht keiner, wo er hinläuft.", "geheimnis"),                                    # 12
    ("Hinter den Läufern kommt ein Bus. Rückwärts. Direkt auf sie zu.", "spannung"),                  # 13
    ("Nur ich sehe ihn. Weil ich als Einziger nach vorne schaue.", "spannung"),                       # 14
    ("Um sie zu warnen, muss ich vorwärts rennen. Hundert Schritte. Hunderttausend Euro.", "aufbau"), # 15
    ("Ich renne trotzdem.", "action"),                                                                # 16
    ("Ich schreie. Alle springen zur Seite. Der Bus hält.", "action"),                                # 17
    ("Minus hunderttausend Euro. Ich bin pleite.", "spannung"),                                       # 18
    ("Doch dann drehen sich zehntausend Leute um. Und machen einen Schritt auf mich zu.", "geheimnis"),# 19
    ("Zehntausend Schritte nach vorne. Zehn Millionen Euro. Und die Stadt schenkt alles mir.", "triumph"), # 20
    ("opa: Siehst du? Wer nach vorne schaut, kommt weiter.", "froh"),                                 # 21
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
