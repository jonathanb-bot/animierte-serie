# Folge 13 „Festhalten“ (eigenständig, #45/#47/#48; aktuell.md 05.12.: Regel + Zahl im 1. Satz, Satz 2 = Geständnis, Regel aus der Liste):
# In meiner Stadt gehört dir alles, was du zehn Sekunden festhältst. Geständnis: gestern aus Versehen Papas Autoschlüssel → mit 11 gehört mir das Auto.
# Offene Frage: Was passiert, wenn du einen Menschen festhältst? Eskalation: ich (Auto) → Familie (Opa: Gartenzaun → ganzes Haus, Miete;
# Mama: Kühlschrank, Joghurt 5 €) → Stadt (300 Leute halten einen Bus) → Welt (Mann umarmt den Eiffelturm, ihm gehört Paris).
# Auflösung: Opa „Zaubertrick“ hält meine Hand → ich gehöre Opa (Füße massieren). Wendung: Opa schläft ein, ich halte seine Hand → Opa
# und alles, was ihm gehört, ist meins (Haus, Sparbuch 2 Mio. €). Schluss-Twist: Mama hält seit neun Sekunden meine Hand.
# Figurenstimmen: Papa (Orus), Opa (Gacrux), Mama (Kore).
Z = [
    ("In meiner Stadt gehört dir alles, was du zehn Sekunden lang festhältst.", "staunen"),         # 0
    ("Und ich habe gestern aus Versehen Papas Autoschlüssel festgehalten.", "spannung"),            # 1
    ("Jetzt gehört mir sein Auto. Und ich bin elf.", "froh"),                                       # 2
    ("papa: Gib mir sofort mein Auto zurück!", "froh"),                                             # 3
    ("Aber keiner weiß, was passiert, wenn du einen Menschen festhältst.", "geheimnis"),            # 4
    ("Opa hält sich zehn Sekunden an unserem Gartenzaun fest.", "aufbau"),                          # 5
    ("Jetzt gehört ihm unser ganzes Haus.", "staunen"),                                             # 6
    ("opa: Ab heute zahlt ihr Miete. Hundert Euro am Tag!", "froh"),                                # 7
    ("Mama hält den Kühlschrank fest. Jetzt kostet jeder Joghurt fünf Euro.", "froh"),              # 8
    ("In der Stadt halten dreihundert Leute gleichzeitig einen Bus fest.", "action"),               # 9
    ("Und im Fernsehen: Ein Mann hat den Eiffelturm umarmt. Jetzt gehört ihm Paris.", "spannung"),  # 10
    ("Dann will Opa mir einen Zaubertrick zeigen.", "geheimnis"),                                   # 11
    ("opa: Gib mir mal deine Hand.", "froh"),                                                       # 12
    ("Zehn Sekunden. Jetzt gehöre ich Opa.", "spannung"),                                           # 13
    ("Ich muss ihm jeden Abend die Füße massieren.", "traurig"),                                    # 14
    ("Doch dann schläft Opa im Sessel ein.", "geheimnis"),                                          # 15
    ("Ich halte seine Hand. Acht, neun, zehn!", "spannung"),                                        # 16
    ("Jetzt gehört Opa mir. Und alles, was Opa gehört!", "triumph"),                                # 17
    ("Das Haus. Und sein geheimes Sparbuch: zwei Millionen Euro!", "triumph"),                      # 18
    ("Nur Mama hält seit neun Sekunden meine Hand.", "spannung"),                                   # 19
    ("mama: Und wem gehörst du jetzt?", "froh"),                                                    # 20
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
