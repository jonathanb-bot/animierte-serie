# b33 „Nur der Griff“ – Art „In meiner Stadt …“ (Idee Jonathan 26.12.: am Anfang der Schwächste, am Ende der Stärkste; alle ziehen ein Schwert, ich nur den Stiel).
# Titel mit Formatnummer: „Stadt-Regel #NN“ (Issue #68). Zielgruppe 13+ (keine Altersangabe unter 13). Kinder-Prüfung vor dem Upload: 13+ ok.
# ENTWURF 27.12.: Drehbuch fertig und geprüft, Stimme und Szene fehlen. Erste Folge wieder mit 3D-FIGUREN statt 2D (Auftrag Jonathan 26.12.).
# Drei Ideen (bauplan.md, Abschnitt 0):
#   A „Nur der Griff“ – alle ziehen mit dreizehn ein Schwert aus dem Stein, ich nur den Griff; die Klinge kommt nur, wenn ich sie nicht für mich brauche. GEWÄHLT:
#     Wunsch eines Zwölfjährigen (stärker sein als alle), Bild in Sekunde 1 (leerer Griff zwischen langen Klingen), Wendung steckt in der Regel auf dem Stein.
#   B „Das kleinste Tier“ – jeder bekommt ein Kampftier, ich eine Schnecke, die am Ende als einzige durch den Spalt passt. Witzig, aber kein Gegner mit Plan.
#   C „Level 1 für immer“ – alle steigen Stufen auf, ich bleibe auf 1; am Ende kann mich der Endgegner nicht treffen. Zu abstrakt, schwer im ersten Bild.
# Saat: Z. 1 Inschrift auf dem Stein (gehört) + Z. 6–7 im Bild (ich lese sie nicht, sondern ziehe). Ernte Z. 16–17: im Turnier für mich selbst bleibt die Klinge weg.
# Kippt durch eigene Tat: Z. 6–7 ich will nachts ein zweites Schwert ziehen und breche den Stein – darunter schläft der Steinriese.
# Kein Horror (#54): der Riese ist ein uralter Wächter, schaut nur, wer würdig ist, niemand wird verletzt, kein Kampf im Bild (Schwerter prallen nur ab).
# Figuren: Gegner Finster (gleicher Junge, lange Klinge), Kiosk-Kalle (verkauft die Papp-Verlängerung), Papa (Besenstiel), Menge der Zwölfjährigen mit Schwertern.
# Orte: Marktplatz mit dem Schwertstein (neu), Garten (Üben), Kiosk, Marktplatz bei Nacht, Turnierplatz mit Fahnen (neu).
ART = "lustig"
Z = [
    ("In meiner Stadt zieht jeder mit dreizehn ein Schwert aus dem Stein. Ich nur den Griff.", "spannung"),   # 0
    ("Auf dem Stein steht: Die Klinge kommt, wenn du sie nicht für dich brauchst.", "geheimnis"),   # 1
    ("Finster lacht am lautesten. Seine Klinge: zwei Meter.", "traurig"),   # 2
    ("finster: Wer am Sonntag verliert, putzt ein Jahr lang das Schwert des anderen!", "spannung"),   # 3
    ("Also übe ich mit Papas Besenstiel. Er zerbricht sofort.", "froh"),   # 4
    ("papa: Mein Besen!", "froh"),   # 5
    ("Deshalb schleiche ich nachts zum Stein. Ich will ein zweites Schwert.", "geheimnis"),   # 6
    ("Ich ziehe mit aller Kraft. Der Stein bricht mitten durch.", "action"),   # 7
    ("Darunter atmet ein Steinriese, so hoch wie das Rathaus. Ich habe ihn geweckt.", "spannung"),   # 8
    ("Am Morgen stapft er auf den Turnierplatz. Alle ziehen Schwerter.", "spannung"),   # 9
    ("Aber die Klingen prallen an ihm ab wie Zahnstocher.", "action"),   # 10
    ("Finster stolpert, direkt neben mir vor den riesigen Steinfuß.", "spannung"),   # 11
    ("Ich könnte wegrennen. Dann verliert Finster, und ich gewinne.", "stille"),   # 12
    ("Aber ich springe vor ihn und halte meinen leeren Griff hoch.", "stille"),   # 13
    ("Aus dem Griff wächst eine Klinge. Aus Gold. Länger als alle anderen.", "triumph"),   # 14
    ("Der Riese verbeugt sich und schläft wieder ein. Die Klinge ist weg.", "staunen"),   # 15
    ("Das Turnier verliere ich trotzdem. Für mich selbst kommt sie nie.", "froh"),   # 16
    ("Jetzt putze ich ein Jahr Finsters Schwert. Er putzt meinen Griff. Freiwillig.", "froh"),   # 17
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
HANDLUNG = {
    "satz": "Weil ich nur einen Griff gezogen habe und Finster beim Turnier schlagen will, versuche ich nachts ein zweites Schwert zu ziehen, dadurch breche ich den Stein und wecke den Riesen, also muss ich wegrennen und gewinnen oder Finster schützen",
    "wunsch": "beim Turnier am Sonntag Finster schlagen und kein Jahr lang sein Schwert putzen",
    "gegner": "Finster, der die längste Klinge hat und mich vor der ganzen Stadt auslacht",
    "teilmoment": 14, "ausgang": "niederlage", "einsatz": 3, "saat": 1, "versuch": 4, "kippt": 7, "entscheidung": 13, "preis": 16, "ernte": 17,
}
EXTRA = {0: 0.2, 1: 0.3, 2: 0.15, 3: 0.15, 4: 0.15, 6: 0.2, 7: 0.3, 8: 0.3, 9: 0.2, 10: 0.2, 11: 0.35, 12: 0.45, 13: 0.45, 14: 0.3, 15: 0.35, 16: 0.3}
