# ENTWURF „Der kommt nie wieder“ – Art Geschichte: Berlin 1948, der Pilot mit der Schokolade (Bauplan block/bauplan.md). Noch nicht gesprochen.
# VOR DER NUTZUNG: (1) Fakten noch einmal prüfen, (2) auf YouTube suchen, ob das Thema überlaufen ist, (3) Abstand zu b19 (auch Berlin mit Opa) halten.
# Überliefert: Kaugummi und Papier zum Riechen, Flügelwackeln, drei Taschentücher, Brief eines Mädchens mit weißen Hühnern, Schokolade per Post, Besuch Anfang der 1970er (Quellen nennen kein sicheres Jahr → „viele Jahre später“). Geprüft 22.12.: Wikipedia, army.mil, af.mil, Deseret News, Air & Space Forces.
# Erfunden: Mama, dass eine Person alles erlebt, die Hühnersuppe, das Verstecken – in der Beschreibung dazusagen. „Hälfte der Stadt“ = West-Sektoren.
THEMA = "geschichte"
Z = [
    ("Berlin, 1948. Unter deinem Bett sitzen drei weiße Hühner. Schuld ist ein Pilot.", "staunen"),   # 0
    ("Der Amerikaner schiebt dreißig Kindern zwei Streifen Kaugummi durch den Flughafenzaun. Du stehst ganz hinten.", "geheimnis"),   # 1
    ("Alle Straßen in deine Hälfte der Stadt sind gesperrt. Essen kommt nur per Flugzeug.", "spannung"),   # 2
    ("Trotzdem streitet keiner. Für dich bleibt nur das Papier. Zum Riechen.", "traurig"),   # 3
    ("Deshalb verspricht der Pilot: Morgen werfe ich Schokolade ab. Ich wackle mit den Flügeln.", "staunen"),   # 4
    ("mama: Der kommt nie wieder.", "traurig"),   # 5
    ("Am nächsten Tag landet Flugzeug nach Flugzeug. Keins wackelt.", "spannung"),   # 6
    ("Doch dann: links, rechts, links. Drei Taschentücher segeln vom Himmel!", "triumph"),   # 7
    ("Du rennst los. Aber die Großen sind schneller.", "action"),   # 8
    ("Also schreibst du ihm: Wirf bei meinen weißen Hühnern ab.", "aufbau"),   # 9
    ("Bald werfen ganze Mannschaften Schokolade ab. Nur nie bei dir.", "traurig"),   # 10
    ("mama: Am Sonntag gibt es Hühnersuppe.", "spannung"),   # 11
    ("Du hast Hunger. Aber ohne die Hühner findet er dich nie.", "spannung"),   # 12
    ("Also ab unters Bett mit ihnen! Du wartest. Freitag. Samstag. Kein Flugzeug.", "stille"),   # 13
    ("Da klingelt der Briefträger. Der Pilot hat deine Hühner nie gefunden.", "geheimnis"),   # 14
    ("Deshalb schickt er dir die Schokolade mit der Post.", "triumph"),   # 15
    ("Viele Jahre später klingelt es noch einmal. Vor deiner Tür steht der Pilot.", "staunen"),   # 16
    ("Und Mama hat gesagt, der kommt nie wieder.", "froh"),   # 17
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
# Bauteile: Zeilennummern, geprüft von block/drehbuch_pruefen.py
HANDLUNG = {
    "satz": 'Weil du einmal Schokolade willst, schreibst du dem Piloten von deinen Hühnern, dadurch hängt alles an ihnen, also musst du hungern oder sie verstecken',
    "wunsch": 'einmal Schokolade aus dem Flugzeug bekommen',
    "gegner": 'Mama, die dem Piloten nicht glaubt und die Hühner essen will',
    "einsatz": 3,
    "saat": 5,
    "versuch": 8,
    "kippt": 10,
    "entscheidung": 13,
    "preis": 13,
    "ernte": 17,
}
EXTRA = {0: 0.2, 2: 0.15, 3: 0.3, 4: 0.15, 5: 0.3, 6: 0.35, 7: 0.2, 8: 0.2, 10: 0.25, 11: 0.3, 12: 0.3, 13: 0.45, 14: 0.2, 15: 0.35, 16: 0.3}
