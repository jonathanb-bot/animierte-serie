# b27 „Eiffelturm verkauft“ – Art Geschichte, 28.12.: Victor Lustig, Paris 1925 (Bauplan block/bauplan.md).
# Belegt (geprüft 23.12.: toureiffel.paris, Smithsonian, Wikipedia, Mental Floss): gefälschte Briefe mit Behörden-Stempel, Treffen mit Schrotthändlern im Hôtel de Crillon,
#   Geheimhaltung, Turm in schlechtem Zustand und nur für 20 Jahre gebaut, etwa 7.000 Tonnen Eisen, Händler André Poisson, Trick mit dem Schmiergeld,
#   Poisson schweigt aus Scham, Lustig kommt zurück und versucht es noch einmal, diesmal geht jemand zur Polizei, Flucht nach Amerika.
# Erfunden (in der Beschreibung nennen): du als Hotelpage, Papa, der abfärbende Stempel, dass du Poisson warnst, das Trinkgeld.
ART = "geschichte"; THEMA = "geschichte"
Z = [
    ("Paris, 1925. Dieser Mann verkauft heute den Eiffelturm. Und du hilfst ihm.", "staunen"),   # 0
    ("Du bist Page im feinsten Hotel der Stadt. Du willst nur ein Trinkgeld.", "geheimnis"),   # 1
    ("Also führst du die größten Schrotthändler der Stadt zu ihm.", "geheimnis"),   # 2
    ("Der Turm wird abgerissen, sagt er. Siebentausend Tonnen Eisen! Aber kein Wort!", "spannung"),   # 3
    ("papa: Den Turm? Den nimmt keiner mit, Junge.", "froh"),   # 4
    ("Aber der Turm rostet wirklich. Er sollte nur zwanzig Jahre stehen.", "geheimnis"),   # 5
    ("Du trägst seinen Brief. Der Stempel vom Amt färbt auf deinen Handschuh ab.", "geheimnis"),   # 6
    ("Nur Herr Poisson zögert. Du lauschst an der Tür.", "spannung"),   # 7
    ("Der Mann jammert über sein kleines Gehalt. Und hält die Hand auf.", "spannung"),   # 8
    ("Also glaubt Poisson ihm. Denn nur echte Beamte wollen Schmiergeld!", "action"),   # 9
    ("Er zahlt. Am Abend klopfst du an. Das Zimmer ist leer.", "stille"),   # 10
    ("Du siehst deinen Handschuh an. Der Stempel war nie echt!", "action"),   # 11
    ("Also rennst du zu Poisson. Doch er wird knallrot: Sag es keinem!", "action"),   # 12
    ("Er gibt dir das größte Trinkgeld deines Lebens.", "spannung"),   # 13
    ("Du nimmst es. Und du schweigst.", "stille"),   # 14
    ("Deshalb kommt der Betrüger zurück. Und verkauft den Turm noch einmal!", "action"),   # 15
    ("Diesmal schweigst du nicht. Er muss bis nach Amerika fliehen.", "triumph"),   # 16
    ("Und der Eiffelturm? Den hat keiner mitgenommen.", "froh"),   # 17
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
HANDLUNG = {
    "satz": "Weil du ein Trinkgeld willst, hilfst du dem Betrüger, dadurch verliert Poisson sein Geld, also musst du reden oder das Geld nehmen und schweigen",
    "wunsch": "einmal ein richtig großes Trinkgeld bekommen",
    "gegner": "Der feine Herr, der allen den Turm verkauft und dich als Helfer benutzt",
    "einsatz": 1, "saat": 4, "versuch": 12, "kippt": 10, "entscheidung": 14, "preis": 15, "ernte": 17,
}
EXTRA = {0: 0.2, 1: 0.1, 3: 0.15, 4: 0.25, 6: 0.2, 7: 0.25, 8: 0.2, 9: 0.2, 10: 0.45, 11: 0.2, 12: 0.2, 13: 0.25, 14: 0.45, 15: 0.2, 16: 0.4}
