# Folge 18 „Zeit anhalten“ – Art „Was wäre, wenn du …“ (3-Tage-Wechsel 15.12., Vorgabe taeglich/analyse/vorgabe-2026-12-17-was-waere-wenn.md).
# Satz 1 = Frage an dich (≤ 12 Wörter), Satz 2 = Geständnis mit Bild (ich schnipse, alles bleibt stehen). Eingefrorene Welt, nur ich bewege mich.
# Eskalation (Tag-Zähler): ich (Eisdiele leer, 100 Kugeln) → Familie (Papa mitten im Niesen, Propellermütze) → Klasse (30 Einsen) →
# Stadt (10.000 Ballons). Offene Frage: Opas Teetasse ist leer. Wendung: Mitten in der erstarrten Menge dreht sich ein Kopf – Opa hält die Zeit
# seit 50 Jahren an (10 h am Tag fürs Nickerchen) und ist in Wahrheit erst 60: angehaltene Zeit macht nur uns älter. Ich schnipse zurück → Welt
# rätselt (Fernsehen). Twist am Schluss: „Und was glaubst du, warum dein Papa schon graue Haare hat?“ (Papa hat die ganze Folge graue Haare).
# Figurenstimme: Opa (Gacrux). Kein Horror (#54), realistisch (#46).
Z = [
    ("Was wäre, wenn du die Zeit eine Woche lang anhalten könntest?", "staunen"),                              # 0
    ("Ich habe es gestern ausprobiert. Ein Schnipsen, und alles bleibt stehen.", "spannung"),                 # 1
    ("Autos, Vögel, sogar der Wasserstrahl im Brunnen. Nur ich bewege mich.", "staunen"),                     # 2
    ("Tag eins: Ich esse die ganze Eisdiele leer. Hundert Kugeln, gratis!", "triumph"),                       # 3
    ("Tag zwei: Papa niest gerade. Ich setze ihm eine Propellermütze auf.", "froh"),                          # 4
    ("Tag drei: Ich schreibe die Mathearbeit für die ganze Klasse. Dreißig Einsen!", "action"),               # 5
    ("Tag vier: Ich hänge zehntausend Ballons über die Stadt. Ganz allein.", "triumph"),                      # 6
    ("Doch an Tag fünf ist Opas Teetasse leer. Gestern war sie noch voll.", "geheimnis"),                     # 7
    ("Tag sechs: Mitten auf dem Platz dreht sich ein Kopf zu mir. Es ist Opa!", "spannung"),                  # 8
    ("opa: Du auch? Ich halte die Zeit seit fünfzig Jahren an.", "geheimnis"),                                # 9
    ("opa: Jeden Tag zehn Stunden. Für meinen Mittagsschlaf.", "froh"),                                       # 10
    ("opa: Aber ich bin gar nicht achtzig. Ich bin erst sechzig.", "spannung"),                               # 11
    ("opa: Angehaltene Zeit macht nur uns älter.", "spannung"),                                               # 12
    ("Am siebten Tag schnipse ich sofort zurück. Die Welt läuft weiter.", "action"),                          # 13
    ("Im Fernsehen: zehntausend Ballons aus dem Nichts. Die ganze Welt rätselt.", "staunen"),                 # 14
    ("Nur Opa grinst mich an.", "froh"),                                                                      # 15
    ("opa: Und was glaubst du, warum dein Papa schon graue Haare hat?", "geheimnis"),                         # 16
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
