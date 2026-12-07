# Folge 12 „Gemüse“ (eigenständig, #45/#47/#48, aktuell.md 05.12.: Wunsch-Regel zur Alltagsgewohnheit Essen, Satz 2 = Geständnis, Regel + Zahl im 1. Satz):
# In meiner Stadt bekommst du 50 € für jedes Gemüse – aber jede Süßigkeit macht dich ein Jahr älter. Geständnis: gestern eine ganze Tüte Gummibärchen.
# Crazy-Bild: heute früh bin ich 51 (grau, Bart, Brille, im Kinderpulli), Lehrer jünger als ich. Offene Frage: der einzige Weg zurück, den jedes Kind hasst.
# Eskalation Familie (Papa isst 300 Karotten: +15.000 €, will einen Ferrari) → Stadt (Gemüse ausverkauft, 5.000 Leute für eine Gurke) → Welt (Halloween abgesagt).
# Tiefpunkt: Freunde nennen mich Opa. Wendung: Kleingedrucktes am Rathaus – jeder Rosenkohl macht dich ein Jahr jünger, keiner hat's gelesen, weil keiner Rosenkohl isst.
# 40 Rosenkohl: +2.000 € und wieder 11. Schluss-Twist: Opa isst 90 Rosenkohl, ist jetzt 8 und sitzt neben mir in der Klasse. Figurenstimmen: Mama (Kore), Papa (Orus), Opa (Gacrux).
Z = [
    ("In meiner Stadt bekommst du fünfzig Euro für jedes Gemüse. Aber jede Süßigkeit macht dich ein Jahr älter.", "staunen"),  # 0
    ("Und ich habe gestern eine ganze Tüte Gummibärchen gegessen.", "spannung"),                        # 1
    ("Vierzig Stück. Heute Morgen bin ich einundfünfzig.", "spannung"),                                 # 2
    ("mama: Trotzdem gehst du in die Schule!", "froh"),                                                 # 3
    ("Mein Lehrer ist jünger als ich. Er sagt Sie zu mir.", "froh"),                                    # 4
    ("Es gibt nur einen Weg zurück. Und den hasst jedes Kind.", "geheimnis"),                           # 5
    ("Papa isst dreihundert Karotten. Plus fünfzehntausend Euro.", "froh"),                             # 6
    ("papa: Noch zehn Karotten, dann kaufe ich einen Ferrari!", "froh"),                                # 7
    ("Bald ist in der ganzen Stadt das Gemüse ausverkauft.", "action"),                                 # 8
    ("Fünftausend Leute stehen für eine einzige Gurke an.", "aufbau"),                                  # 9
    ("Und auf der ganzen Welt wird Halloween abgesagt.", "spannung"),                                   # 10
    ("Und ich? Meine Freunde nennen mich jetzt Opa.", "traurig"),                                       # 11
    ("Doch dann finde ich am Rathaus das Kleingedruckte.", "geheimnis"),                                # 12
    ("Jeder Rosenkohl macht dich ein Jahr jünger.", "geheimnis"),                                       # 13
    ("Keiner hat es je gelesen. Weil keiner Rosenkohl isst.", "froh"),                                  # 14
    ("Ich esse vierzig Rosenkohl. Zweitausend Euro. Und ich bin wieder elf!", "triumph"),               # 15
    ("Und Opa? Isst neunzig Rosenkohl auf einmal.", "froh"),                                            # 16
    ("Jetzt ist er acht. Und sitzt neben mir in der Klasse.", "froh"),                                  # 17
    ("opa: Darf ich bei dir abschreiben?", "froh"),                                                     # 18
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
