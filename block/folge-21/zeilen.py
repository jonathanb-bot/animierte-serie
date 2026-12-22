# Folge 21 „Die Geisterarmee“ – Art Geschichte (3-Tage-Wechsel 15.12., #51/#52, Taktik ohne Gewalt): Frankreich 1944, die „Ghost Army“
# (23rd Headquarters Special Troops der US-Armee). Neutraler Erzähler Orus in der Du-Form (Jonathan 16.12.), Opa Gacrux. Musik geschichte.wav (THEMA).
# Geprüfte Fakten (Smithsonian, History.com, National WWII Museum, ghostarmy.org): rund 1.100 Soldaten, viele Künstler/Maler; aufblasbare
# Panzer-Attrappen (Sherman) ca. 93 lb ≈ 42 kg; riesige Lautsprecher auf Lastwagen, bis ca. 15 Meilen (≈ 24 km) zu hören; falsche Funksprüche,
# falsche Abzeichen. Anekdote: Zwei Franzosen auf Fahrrädern sahen kurz nach dem D-Day vier GIs einen „40-Tonnen-Sherman“ umdrehen – Wachposten
# Arthur Shilstone: „The Americans are very strong.“ Operation Viersen (18.–24.03.1945): ~600 Attrappen am Rhein, zwei Divisionen vorgetäuscht,
# die echte 9. Armee setzte woanders fast ohne Widerstand über. Rund 40 Jahre geheim (erst 1985 öffentlich). Keine Gewalt im Bild.
# Spannung: Hook mit unmöglichem Bild + Zahl, offene Frage (Wie geht das?), nächtliches Anschleichen, Lautsprecher-Täuschung, Gummi-Enthüllung,
# Wachposten entdeckt euch, Rhein-Täuschung, Twist/Callback: Opa erzählt seitdem, er habe einen Panzer allein hochgehoben.
THEMA = "geschichte"
Z = [
    ("1944, Frankreich. Du bist zehn und siehst, wie vier Soldaten einen Panzer hochheben.", "spannung"),       # 0
    ("Ein echter Panzer wiegt über dreißig Tonnen. Sie drehen ihn um wie einen Tisch.", "geheimnis"),           # 1
    ("Ein Soldat grinst dich an: Wir Amerikaner sind eben sehr stark.", "staunen"),            # 2
    ("opa: Unsinn! Kein Mensch hebt einen Panzer hoch.", "spannung"),                                            # 3
    ("In der Nacht schleichst du mit Opa zurück.", "spannung"),                                        # 4
    ("Gestern war sie leer. Jetzt stehen da fünfzig Panzer.", "geheimnis"),                                      # 5
    ("Aus dem Wald dröhnen Motoren und Ketten.", "action"),                           # 6
    ("Doch da ist niemand. Nur riesige Lautsprecher, zwanzig Kilometer weit zu hören.", "spannung"),  # 7
    ("Du drückst gegen einen Panzer. Er gibt nach. Er ist aus Gummi.", "staunen"),                               # 8
    ("Nur zweiundvierzig Kilo. Aufgepumpt wie eine Luftmatratze.", "froh"),                             # 9
    ("Das ist die Geisterarmee: elfhundert Amerikaner, viele davon Künstler.", "geheimnis"),       # 10
    ("Mit Gummi, Lärm und falschen Funksprüchen spielen sie eine ganze Armee.", "aufbau"),      # 11
    ("Doch dann: eine Taschenlampe. Ein Wachposten hat euch entdeckt.", "spannung"),                             # 12
    ("Er legt den Finger auf den Mund. Kein Wort. Zu niemandem.", "spannung"),                                   # 13
    ("Denn drüben beobachtet der Feind die Wiese. Und glaubt jeden Gummipanzer.", "geheimnis"),  # 14
    ("Im März 1945 stellen sie sechshundert Gummifahrzeuge an den Rhein.", "action"),                            # 15
    ("Der Feind schickt seine Truppen dorthin. Die echte Armee überquert den Fluss woanders.", "triumph"),  # 16
    ("Vierzig Jahre lang blieb alles geheim.", "geheimnis"),                         # 17
    ("Und Opa? Der erzählt seitdem jedem stolz:", "froh"),                                                        # 18
    ("opa: Ich habe mal einen Panzer hochgehoben. Ganz allein!", "triumph"),                                     # 19
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
