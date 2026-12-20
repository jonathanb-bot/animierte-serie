# Folge 20 „Eltern-Tausch“ – Art „Was wäre, wenn du …“ (3-Tage-Wechsel #55, 20.12.; Idee aus aktuell.md: Rollentausch Kind ↔ Erwachsene, belastbar).
# Satz 1 = Frage an dich (11 Wörter, Zahl „einen Tag“), Satz 2 = Geständnis mit Bild (Vertrag, Papa unterschreibt sofort, Zähler 24:00:00).
# Eskalation (Uhrzeit-Zeitraffer): Papa mit Ranzen in die Schule (Note 6 an der Tafel) → Mama muss Brokkoli essen → 50 Pizzen mit Papas Karte
# → die ganze Stadt tauscht → die ganze Welt (2 Mrd. Eltern in der Schule). Offene Frage: Warum grinst Papa die ganze Zeit?
# Wendung: Rechnungen, Chef ruft an, ich koche/putze/wasche, die Eltern zocken („Nur noch fünf Minuten!“). Mitternacht = vorbei …
# Twist: Kleingedrucktes – der Vertrag verlängert sich automatisch um ein Jahr. Figurenstimmen: Mama (Kore), Papa (Orus). Kein Horror (#54).
Z = [
    ("Was wäre, wenn deine Eltern einen Tag lang deine Kinder wären?", "staunen"),                 # 0
    ("Ich habe es gestern ausprobiert. Papa hat sofort unterschrieben. Vierundzwanzig Stunden.", "spannung"),  # 1
    ("Sieben Uhr: Ich wecke Papa. Ranzen auf, ab in die Schule!", "froh"),                         # 2
    ("Acht Uhr: Papa steht an der Tafel. Sieben mal acht? Note: Sechs!", "action"),                # 3
    ("Mama muss ihr Gemüse aufessen. Drei Teller Brokkoli!", "froh"),                              # 4
    ("mama: Das ist unfair! Ich will Pommes!", "froh"),                                            # 5
    ("Zwölf Uhr: Mit Papas Karte bestelle ich fünfzig Pizzen. Für die ganze Straße!", "triumph"),  # 6
    ("Nur eins ist komisch: Papa grinst die ganze Zeit.", "geheimnis"),                            # 7
    ("Jetzt will die ganze Stadt tauschen. Kinder im Anzug, Eltern mit Ranzen.", "action"),        # 8
    ("Im Fernsehen: Die ganze Welt macht mit. Zwei Milliarden Eltern in der Schule!", "staunen"),  # 9
    ("Doch um fünf kommen die Rechnungen. Miete, Strom, fünfzig Pizzen.", "spannung"),             # 10
    ("Dann ruft Papas Chef an. Ich soll bis Mitternacht arbeiten.", "spannung"),                   # 11
    ("Ich koche, ich putze, ich wasche. Und meine Eltern? Zocken.", "action"),                     # 12
    ("papa: Nur noch fünf Minuten! Bitte!", "froh"),                                               # 13
    ("Um elf kann ich nicht mehr. Ich will nur noch Kind sein.", "traurig"),                       # 14
    ("Mitternacht. Der Vertrag ist vorbei. Endlich!", "triumph"),                                  # 15
    ("papa: Hast du eigentlich das Kleingedruckte gelesen?", "geheimnis"),                         # 16
    ("Er verlängert sich automatisch. Um ein ganzes Jahr.", "spannung"),                           # 17
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
