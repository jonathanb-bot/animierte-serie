# Folge 11 „Zocken“ (eigenständig, #45/#47/#48, aktuell.md 05.12.: Wunsch-Regel zur Alltagsgewohnheit, Satz 2 = Geständnis, Regel + Zahl im 1. Satz):
# In meiner Stadt bekommst du 100 € für jede Stunde Zocken – aber jede verlorene Runde kostet 1.000 €. Problem: ich habe noch nie eine Runde gewonnen.
# Offene Frage: Wer ist daran schuld? Eskalation ich (−1.000, −10.000) → Familie (Papa kündigt, zockt nachts Fortnite: +800 €) → Stadt
# (Schule wird Spielhalle, 5.000 Leute zocken auf dem Marktplatz vor dem Riesenbildschirm) → Welt (keiner geht mehr arbeiten, alle Läden zu).
# Einsatz: minus drei Millionen, Mama will das Haus verkaufen. Letzte Runde: wieder verloren. Wendung: mein Controller war nie eingesteckt –
# Opa hat jeden Abend den Stecker gezogen, um sein Hörgerät zu laden. Die Stadt streicht alle Niederlagen; erste Runde mit Kabel: gewonnen.
# Schluss-Gag: Opa lädt sein Hörgerät jetzt bei Papa. Figurenstimmen: Papa (Orus), Mama (Kore), Opa (Gacrux).
Z = [
    ("In meiner Stadt bekommst du hundert Euro für jede Stunde Zocken. Aber jede verlorene Runde kostet tausend.", "staunen"),  # 0
    ("Und ich habe noch nie eine einzige Runde gewonnen.", "spannung"),                                   # 1
    ("Am Ende finde ich raus, wer daran schuld ist.", "geheimnis"),                                       # 2
    ("Papa zockt die ganze Nacht Fortnite. Plus achthundert Euro.", "froh"),                              # 3
    ("papa: Ich hab gekündigt! Zocken ist jetzt mein Job!", "froh"),                                      # 4
    ("Und ich? Erste Runde. Verloren. Minus tausend.", "spannung"),                                      # 5
    ("Zehn Runden am Tag. Zehn Niederlagen. Minus zehntausend.", "spannung"),                            # 6
    ("Bald zockt die ganze Stadt. Die Schule wird zur Spielhalle.", "action"),                            # 7
    ("Auf dem Marktplatz zocken fünftausend Leute vor einem Riesenbildschirm.", "aufbau"),                # 8
    ("Und auf der ganzen Welt geht keiner mehr zur Arbeit.", "froh"),                                     # 9
    ("Und ich? Nach einem Jahr habe ich minus drei Millionen.", "spannung"),                             # 10
    ("mama: Noch eine verlorene Runde, und wir verkaufen das Haus!", "spannung"),                         # 11
    ("Letzte Runde. Drei, zwei, eins … verloren. Schon wieder.", "spannung"),                             # 12
    ("Doch dann sehe ich das Kabel. Mein Controller war nie eingesteckt.", "geheimnis"),                  # 13
    ("Jeden Abend hat jemand den Stecker gezogen. Opa. Für sein Hörgerät.", "geheimnis"),                 # 14
    ("opa: Was? Ich dachte, das ist mein Ladekabel!", "froh"),                                            # 15
    ("Die Stadt streicht alle dreitausend Niederlagen. Minus drei Millionen: weg.", "triumph"),           # 16
    ("Erste Runde mit Kabel. Gewonnen!", "triumph"),                                                      # 17
    ("Und Opa? Lädt sein Hörgerät jetzt bei Papa.", "froh"),                                              # 18
    ("papa: Neeein! Ich war fast im Finale!", "froh"),                                                    # 19
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
