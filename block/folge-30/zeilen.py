# b30 „Zehn Tage weg“ – Art Geschichte, 31.12.: Kalenderreform Rom 1582 (Bauplan block/bauplan.md).
# Belegt (geprüft 23.12.: Wikipedia „Inter gravissimas“, Atlas Obscura, timeanddate, IFLScience): auf den 4. folgte der 15. Oktober 1582, Papst Gregor XIII., das alte Jahr war etwa
#   11 Minuten zu lang, daraus wurden zehn Tage; die Bulle sagt, dass die gestrichenen Tage bei Fristen für Schulden und Abgaben nicht mitzählen; auf vielen Handys fehlen die Tage im Kalender.
# Erfunden (in der Beschreibung nennen): du, Papa und die Bäckerei, der Geldverleiher, der hungrige Mönch, der Kuchen.
ART = "geschichte"; THEMA = "geschichte"
Z = [
    ("Rom, 1582. Du gehst am vierten Oktober schlafen. Und wachst am fünfzehnten auf!", "staunen"),   # 0
    ("Dein Geburtstag ist am zehnten. Den gibt es dieses Jahr nicht!", "traurig"),   # 1
    ("Der Papst hat zehn Tage gestrichen. Denn der alte Kalender geht falsch.", "geheimnis"),   # 2
    ("Jedes Jahr elf Minuten. In über tausend Jahren wurden daraus zehn Tage.", "staunen"),   # 3
    ("papa: Kein zehnter, kein Kuchen.", "traurig"),   # 4
    ("Aber nachts brennt noch Licht in seiner Backstube.", "geheimnis"),   # 5
    ("Am Morgen klopft der Geldverleiher. Papas Schulden waren am zehnten fällig!", "spannung"),   # 6
    ("Heute ist der fünfzehnte. Also zu spät. Jetzt will er eure Bäckerei!", "action"),   # 7
    ("Du rufst: Gestern war doch erst der vierte! Er lacht nur.", "spannung"),   # 8
    ("Also rennst du zur Kirchentür. Da hängt der Befehl vom Papst. Auf Latein!", "action"),   # 9
    ("Nur der Mönch kann das lesen. Aber er hat Hunger.", "spannung"),   # 10
    ("Unter deinem Arm steckt ein kleiner Kuchen. Papa hat ihn heimlich gebacken.", "geheimnis"),   # 11
    ("Du gibst ihn her.", "stille"),   # 12
    ("Der Mönch kaut und liest: Bei Schulden zählen die zehn Tage nicht mit!", "triumph"),   # 13
    ("Der Geldverleiher muss gehen. Ihr habt Zeit bis zum zwanzigsten.", "triumph"),   # 14
    ("papa: Alles Gute. Gestern warst du noch neun.", "froh"),   # 15
    ("Und such mal im Handy den Oktober 1582. Die zehn Tage fehlen bis heute.", "staunen"),   # 16
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
HANDLUNG = {
    "satz": "Weil dein Geburtstag gestrichen ist, willst du wenigstens einen Kuchen, dadurch merkst du, dass auch die Frist verschwunden ist, also musst du den Kuchen behalten oder ihn für die Bäckerei hergeben",
    "wunsch": "trotzdem Geburtstag feiern und einen Kuchen bekommen",
    "gegner": "Der Geldverleiher, der das neue Datum ausnutzt und die Bäckerei will",
    "einsatz": 1, "saat": 5, "versuch": 8, "kippt": 7, "entscheidung": 12, "preis": 12, "ernte": 16,
}
EXTRA = {0: 0.25, 1: 0.2, 3: 0.15, 4: 0.2, 5: 0.25, 6: 0.15, 7: 0.2, 8: 0.2, 9: 0.15, 10: 0.2, 11: 0.35, 12: 0.45, 13: 0.2, 14: 0.25, 15: 0.35}
