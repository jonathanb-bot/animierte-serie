# Nachbau 1:1 der ERSTEN MINUTE von YouTube BQgftxQ0l5U (Auftrag Jonathan 24.12.: „die erste Minute 1 zu 1 in deren Stil nachbauen, so gut wie möglich“).
# Inhalt laut Gemini (Video selbst nicht ladbar): Du stehst reglos zwischen leuchtenden Roboter-Skorpionen, ein Riesen-Skorpion greift an, du fängst
# seinen Stachel mit einer Hand → Rückblende: Auf dem Schiff „The Good Company“ vergiften dich deine vier besten Freunde und werfen dich im Bermuda-Dreieck
# über Bord → zehn Jahre Training auf der gefährlichsten Insel der Welt. Erzähltext ins Deutsche übertragen (Original englisch, Du-Form).
# Ausnahme von der Regel „Handlung von Vorbildern nie 1:1“, weil Jonathan es ausdrücklich so will – nicht so veröffentlichen.
ART = "ernst"   # ruhiger, bestimmter Kino-Erzähler (Charon) + düstere Musik
Z = [
    ("Nicht bewegen.", "spannung"),                                                            # 0  Dschungel, Totale
    ("Jedes Licht auf diesem Boden lebt. Und es jagt alles, was einen Schritt macht.", "spannung"),   # 1
    ("Eins davon sitzt auf deinem Gesicht. Lass es.", "spannung"),                             # 2  Skorpion klettert hoch
    ("Es ist nicht das, auf das du wartest.", "spannung"),                                     # 3
    ("Das hier ist es.", "spannung"),                                                          # 4  Riesen-Skorpion bricht durch die Bäume
    ("Vor zehn Jahren konnte diese Hand kein Glas halten.", "traurig"),                        # 5  Match-Cut: Hand mit Stachel → Hand mit Weinglas
    ("Dein bester Freund reicht dir einen Drink.", "traurig"),                                 # 6
    ("Vierzig Sekunden später geben deine Beine nach.", "spannung"),                           # 7
    ("Er fängt das Glas. Dich lässt er fallen.", "spannung"),                                  # 8
    ("Und sie lachen. Alle vier. Die vier besten Freunde, die du hast.", "traurig"),           # 9  Froschperspektive
    ("papa: Auf den Plan, meine Herren.", "spannung"),                                         # 10 der Blonde im weißen Anzug
    ("Dann gehst du über die Reling. In einem Sturm. Mitten im Bermuda-Dreieck.", "spannung"),  # 11
    ("Irgendwo unter diesem Sturm liegt die gefährlichste Insel der Welt.", "spannung"),       # 12
    ("Dort wirst du zehn Jahre lang heimlich trainieren.", "spannung"),                        # 13
    ("Sieh dir diese vier Gesichter an. Heute Morgen wärst du für jeden von ihnen gestorben.", "traurig"),   # 14 Polaroids
    ("Fünf Freunde. Ein undichtes Schiff namens The Good Company. Und ein Traum …", "traurig"),  # 15
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
# Feste Einsätze wie im Original (Rest folgt mit kurzer Pause): Stille für Spannung und die Verfolgung ohne Worte
EINSATZ = {0: 0.35, 4: 10.05, 5: 24.6, 12: 48.3}
