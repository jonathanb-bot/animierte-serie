# q05 „In meiner Stadt bekommst du für jeden Menschen, den du zum Lachen bringst, einen Euro“ (Querformat lang im 3D-Stil, 18.12.)
# Regel: Wer jemanden zum Lachen bringt, bekommt 1 € (grüne Zahl über dem Kopf), wer jemanden zum Weinen bringt, zahlt 100 € (rot).
# Einsatz: 10.000 € Mietschulden bis Sonntag 18 Uhr, sonst reißt Herr Grau (Vermieter, Besitzer des Lachpalasts) unsere Bäckerei mit
# der Wohnung ab. Uhr an der Tür läuft rückwärts. Grau gewinnt zweimal: kauft alle Witze der Stadt (Witze-Patent), tauscht das
# Konfetti der großen Show gegen Zwiebelpulver (3.000 weinen → tiefes Minus, Tiefpunkt ~70 %). Umdeutung: Opa und Grau waren beste
# Freunde, Opas Furzkissen bei der Schulaufführung vor 60 Jahren → Grau weinte, beide lachen seitdem nie. Finale: Riesenfurzkissen aus
# der Hüpfburg, Wettlauf durch 10.000 Leute, Opa setzt sich selbst drauf, Grau lacht zum ersten Mal, die Welt lacht im Livestream.
# Beat-Sheet und Absprung-Zeitmarken: plan.md.
Z = [
    # == Freitag, 18:00 – noch 48 Stunden ==
    ("In meiner Stadt bekommst du für jeden Menschen, den du zum Lachen bringst, einen Euro.", "spannung"),                        # 0
    ("Bringst du aber einen zum Weinen, kostet dich das hundert.", "spannung"),                                                    # 1
    ("Und meine Familie hatte genau achtundvierzig Stunden, um zehntausend Euro zusammenzulachen.", "spannung"),                   # 2
    ("Sonst reißt Herr Grau unsere Bäckerei ab. Mit unserer Wohnung oben drauf.", "spannung"),                                     # 3
    ("Das Problem: Bei uns lacht keiner. Am wenigsten mein Opa.", "geheimnis"),                                                    # 4
    ("Mein Opa hat seit sechzig Jahren nicht gelacht. Kein einziges Mal. Und keiner weiß, warum.", "geheimnis"),                   # 5
    ("Wenn dir die Geschichte gefällt: Ein Like und ein Abo unterstützen mich wirklich sehr. Und kosten dich nichts.", "froh"),    # 6
    ("Denn am Sonntag um eine Minute vor sechs stand ich vor zehntausend Menschen. Mit einem Furzkissen, so groß wie ein Auto.", "spannung"), # 7
    ("Freitag, sechs Uhr abends. Ein Bagger rollt durch unsere Straße und hält direkt vor unserer Bäckerei.", "action"),           # 8
    ("Aus einer schwarzen Limousine steigt Herr Grau. Grauer Anzug, grauer Hut, Gesicht wie ein Montagmorgen. Ihm gehört unser Haus.", "spannung"), # 9
    ("Er nagelt eine Uhr an unsere Ladentür. Achtundvierzig Stunden. Und sie läuft rückwärts.", "spannung"),                       # 10
    ("papa: Herr Grau, bitte. Die Bäckerei hat schon meinem Vater gehört.", "traurig"),                                            # 11
    ("grau: Zehntausend Euro Miete fehlen. Sonntag, achtzehn Uhr. Sonst kommt der Bagger.", "spannung"),                           # 12
    ("Meine Mama hat sich die Schürze vors Gesicht gehalten und geweint.", "traurig"),                                             # 13
    ("Über Graus Kopf ist eine rote Zahl aufgeleuchtet. Minus hundert Euro.", "spannung"),                                         # 14
    ("Es war ihm egal. Ihm gehört auch der Lachpalast mit hundert Clowns. Jedes Lachen dort bringt ihm Geld.", "geheimnis"),       # 15
    ("grau: Und hier, wo eure Bäckerei steht, baue ich meinen zweiten.", "spannung"),                                              # 16
    # == Freitag, 19:00 – noch 47 Stunden ==
    ("Eine Stunde später stehe ich mit meinem besten Freund Ben auf dem Dorfplatz und erzähle meinen besten Witz.", "action"),     # 17
    ("Die Leute lachen. Und über meinem Kopf leuchtet es grün: plus ein Euro. Plus ein Euro. Plus ein Euro.", "triumph"),          # 18
    ("Nach zehn Minuten: siebenundvierzig Euro.", "froh"),                                                                         # 19
    ("Dann hält die Limousine neben uns. Grau hält ein dickes Buch aus dem Fenster: das Witzebuch der Stadt. Auf jeder Seite ein Stempel: Eigentum von Grau.", "spannung"), # 20
    ("grau: Ich habe alle Witze der Stadt gekauft. Ab jetzt gehört jeder Euro dafür mir.", "spannung"),                            # 21
    ("Und wirklich: Meine siebenundvierzig Euro sind mir vor den Augen weggeflogen. Direkt in sein Auto.", "staunen"),             # 22
    ("Ich hatte siebenundvierzig Stunden. Und keinen einzigen Witz mehr, der mir gehörte.", "spannung"),                           # 23
    # == Samstag, 7:00 – noch 35 Stunden ==
    ("Samstag, sieben Uhr früh. Ich sitze in einem Einkaufswagen voller Sahnetorten und rase die Hauptstraße runter.", "action"),  # 24
    ("Kein Witz. Witze gehören Grau. Aber ein Kind, das mit dreißig Torten bergab fährt, gehört niemandem.", "action"),            # 25
    ("Ben rennt hinterher und brüllt: Wo sind die Bremsen?", "action"),                                                            # 26
    ("Es gab keine Bremsen.", "action"),                                                                                           # 27
    ("Ich bin quer durch einen Gemüsestand gerauscht, um eine Laterne herum und mitten in den Brunnen auf dem Dorfplatz.", "action"), # 28
    ("Sahne überall. Auf mir, auf Ben, auf dem Bürgermeister.", "froh"),                                                           # 29
    ("Und dann hat der ganze Platz gelacht. Dreihundertzwölf Leute auf einmal.", "triumph"),                                       # 30
    ("Über meinem Kopf: plus dreihundertzwölf Euro. Und davon gehörte kein einziger Grau.", "triumph"),                            # 31
    ("Papa musste die Torten bezahlen. Aber zum ersten Mal seit Wochen hat er dabei gegrinst.", "froh"),                           # 32
    ("Und da wusste ich es: Witze gehören Grau. Aber verrückte Sachen gehören jedem.", "aufbau"),                                  # 33
    # == Samstag, 10:00 – noch 32 Stunden ==
    ("Um zehn haben wir die erste Lach-Bäckerei der Welt aufgemacht.", "aufbau"),                                                  # 34
    ("Papa hat Brötchen mit Grimassen gebacken. Wer reinbeißen wollte, musste erst zurückgrinsen.", "froh"),                       # 35
    ("Mama hat an jedes Brot einen Luftballon gebunden. Die Brote sind davongeschwebt, und die Kunden mussten sie fangen.", "froh"), # 36
    ("mama: Wer sein Brot fängt, bekommt es umsonst!", "froh"),                                                                    # 37
    ("Ben hat seinen Hund als Hamburger verkleidet und ihn vor der Tür Pfötchen geben lassen.", "froh"),                           # 38
    ("Die Schlange ging bis zur Schule. Dann bis zum Bahnhof. Dann bis ans Ende der Stadt.", "staunen"),                           # 39
    ("Mittags hatten wir zweitausend Euro. Um drei schon viertausend.", "triumph"),                                                # 40
    ("Dann kamen zwanzig Clowns aus dem Lachpalast und haben sich vor unsere Tür gestellt. Mit Graus Witzen. Die halbe Schlange ist rübergelaufen.", "spannung"), # 41
    ("Bis Bens Hamburger-Hund losgerannt ist. Mitten durch die Clowns. Mit einer roten Clownsnase im Maul.", "action"),            # 42
    ("Zwanzig Clowns sind über ihre eigenen Riesenschuhe gefallen. Die Leute haben so gelacht, dass wir am Abend sechstausendvierhundert Euro hatten.", "triumph"), # 43
    ("Nur einer hat nicht mitgemacht. Hinten in der Backstube stand mein Opa und hat Teig geknetet, als wäre nichts.", "geheimnis"), # 44
    ("Ich habe ihm mein lustigstes Grimassen-Brötchen hingehalten. Er hat nicht mal gezuckt.", "geheimnis"),                       # 45
    ("opa: Lachen ist nicht immer lustig, mein Junge.", "geheimnis"),                                                              # 46
    ("Dann hat er eine alte Holzkiste unter sein Bett geschoben. Ganz schnell. Als hätte ich sie nie sehen dürfen.", "geheimnis"), # 47
    ("Und draußen vor dem Schaufenster stand Herr Grau. Er hat auf unsere Uhr geschaut und in sein Telefon geflüstert.", "spannung"), # 48
    # == Samstag, 20:00 – noch 22 Stunden ==
    ("Acht Uhr abends. Unsere große Lach-Show auf dem Dorfplatz. Dreitausend Leute sind gekommen.", "action"),                     # 49
    ("Uns fehlten nur noch dreitausendsechshundert Euro. Eine einzige gute Show, und unser Haus wäre gerettet.", "aufbau"),        # 50
    ("Papa hat auf der Bühne mit zwölf Brötchen jongliert. Ben ist auf seinem Hamburger-Hund durchs Publikum geritten.", "froh"),  # 51
    ("Siebentausend. Achttausend. Neuntausendzweihundert. Noch achthundert Euro.", "triumph"),                                     # 52
    ("Hinter der Bühne habe ich Graus Fahrer gesehen. Er hat einen schweren Sack an unserer Kanone abgestellt. Ich dachte, das ist Popcorn.", "geheimnis"), # 53
    ("Der Höhepunkt: die Konfetti-Kanone. Papa hat sie selbst gebaut, aus einem alten Backofen und einem Laubbläser.", "aufbau"),  # 54
    ("Ben zählt runter. Drei. Zwei. Eins.", "spannung"),                                                                           # 55
    ("Bumm! Eine riesige Wolke regnet auf dreitausend Menschen herunter.", "action"),                                              # 56
    ("Aber es war kein Konfetti.", "spannung"),                                                                                    # 57
    ("Es war Zwiebelpulver. Zwanzig Kilo.", "staunen"),                                                                            # 58
    ("Erst hat eine Frau in der ersten Reihe geschnieft. Dann ihr Mann. Dann die ganze Reihe.", "spannung"),                       # 59
    ("Nach einer Minute standen dreitausend Menschen auf dem Dorfplatz und haben geweint.", "traurig"),                            # 60
    ("Und für jeden von ihnen musste ich bezahlen. Es war ja meine Kanone.", "spannung"),                                          # 61
    ("Minus hundert. Minus hundert. Minus hundert. Die Zahl über meinem Kopf wurde rot. Und immer länger.", "spannung"),           # 62
    ("Am Ende stand da eine Zahl, die ich nicht mal aussprechen konnte. Mit einem Minus davor.", "traurig"),                       # 63
    ("Ganz hinten, neben seiner Limousine, stand Herr Grau. Mit einem leeren Zwiebelsack in der Hand.", "spannung"),               # 64
    ("Er hat ihn fallen lassen, hat auf die Uhr an unserer Tür gezeigt und ist eingestiegen.", "spannung"),                        # 65
    ("Ben hat sich Zwiebelringe an die Ohren gehängt, damit ich wieder lache. Ich konnte nicht mal lächeln.", "traurig"),          # 66
    ("Papa hat die Kanone ganz langsam mit einer Decke zugedeckt. Mama hat nichts mehr gesagt.", "traurig"),                       # 67
    ("Es war vorbei. Die Bäckerei, unsere Wohnung, Papas Arbeit. In zweiundzwanzig Stunden war alles weg.", "traurig"),            # 68
    ("Und mitten in der Nacht hörte ich, wie mein Opa die Holzkiste aufgemacht hat.", "geheimnis"),                                # 69
    # == Samstag, 23:00 – noch 19 Stunden ==
    ("Opa saß auf seinem Bett. In der Kiste lag ein Furzkissen. Ein ganz altes, rotes, mit einem Flicken.", "geheimnis"),          # 70
    ("Und ein Foto. Zwei Jungs, Arm in Arm, beide mit Zahnlücke. Der eine war mein Opa.", "geheimnis"),                            # 71
    ("Der andere hatte einen kleinen grauen Hut auf.", "staunen"),                                                                 # 72
    ("opa: Gustav Grau war mein bester Freund. Mein allerbester.", "traurig"),                                                     # 73
    ("opa: Bei der Schulaufführung habe ich ihm das Kissen auf den Stuhl gelegt. Vor der ganzen Schule.", "traurig"),              # 74
    ("Sechshundert Kinder haben gelacht. Über Gustav. Und Gustav hat geweint, so sehr, dass er von der Bühne gerannt ist.", "traurig"), # 75
    ("Opa musste hundert Euro bezahlen. Sein ganzes Erspartes. Aber das war nicht das Schlimmste.", "traurig"),                    # 76
    ("Gustav hat nie wieder ein Wort mit ihm geredet. Sechzig Jahre lang.", "traurig"),                                            # 77
    ("opa: Seitdem lache ich nicht mehr. Mein Lachen hat mich meinen besten Freund gekostet.", "traurig"),                         # 78
    ("Und auf einmal verstand ich alles. Grau ging es nie um die Miete. Und nie um unsere Bäckerei.", "staunen"),                  # 79
    ("Er hat sich alle Witze der Stadt gekauft, damit nie wieder jemand über ihn lachen kann. Und er wollte, dass mein Opa verschwindet.", "geheimnis"), # 80
    ("Ich habe das alte Kissen genommen. Und auf einmal hatte ich einen Plan. Einen völlig verrückten.", "aufbau"),                # 81
    ("Ich brauchte nur noch eins: das größte Furzkissen der Welt. Bis morgen um sechs.", "spannung"),                              # 82
    # == Sonntag, 6:00 – noch 12 Stunden ==
    ("Sonntag, sechs Uhr früh. Papa, Ben und ich schneiden die alte Hüpfburg vom Schulfest auf.", "action"),                       # 83
    ("Wir nähen, kleben und pumpen, bis daraus ein Kissen wird. Fünf Meter breit.", "action"),                                     # 84
    ("Mama malt es knallrot an. Opa sitzt daneben, hält den kleinen Flicken in der Hand und sagt kein Wort.", "aufbau"),           # 85
    ("Um vier Uhr nachmittags quietscht es draußen. Der Bagger. Zwei Stunden zu früh.", "action"),                                 # 86
    ("Und hinter dem Bagger: zehntausend Menschen auf dem Dorfplatz. Grau hat sie alle eingeladen. Zum Zuschauen.", "spannung"),   # 87
    ("Auf seiner riesigen Videowand läuft ein Livestream. Die halbe Welt sieht zu, wie unser Haus fällt.", "spannung"),            # 88
    ("Unser Konto stand bei minus zweihundertdreiundneunzigtausend Euro.", "spannung"),                                            # 89
    ("Wir brauchten über dreihunderttausend Lacher. In zwei Stunden. Mit einem einzigen Kissen.", "spannung"),                     # 90
    # == Sonntag, 17:55 – noch 5 Minuten ==
    ("Fünf Minuten vor sechs. Die Baggerschaufel hebt sich über unser Dach.", "action"),                                           # 91
    ("Ben und ich rollen das Riesenkissen durch die Menge. Zwei von Graus Männern rennen uns hinterher.", "action"),               # 92
    ("Ich krieche zwischen Beinen durch, Ben springt über eine Bank, und das Kissen hüpft über zehntausend Köpfe.", "action"),     # 93
    ("Noch eine Minute. Wir wuchten es auf die Bühne, direkt vor Graus Stuhl.", "action"),                                         # 94
    ("Ich wollte es ihm unterschieben. Genau wie damals.", "spannung"),                                                            # 95
    ("Aber Opa hat meine Hand festgehalten.", "spannung"),                                                                         # 96
    ("opa: Nicht er. Diesmal ich.", "spannung"),                                                                                   # 97
    ("Und dann hat sich mein Opa, siebzig Jahre alt, vor zehntausend Menschen auf das größte Furzkissen der Welt gesetzt.", "action"), # 98
    ("Es hat so laut gepupst, dass im Rathaus die Fenster geklirrt haben.", "staunen"),                                            # 99
    ("Stille. Zehntausend Menschen haben die Luft angehalten.", "spannung"),                                                       # 100
    ("Und dann hat Herr Grau gelacht. Zum ersten Mal seit sechzig Jahren.", "triumph"),                                            # 101
    ("Und mein Opa hat mitgelacht. So sehr, dass ihm die Tränen kamen. Lachtränen. Die kosten nichts.", "triumph"),                # 102
    ("Dann hat der ganze Platz gelacht. Dann die Leute vor der Videowand. Dann die halbe Welt im Livestream.", "triumph"),         # 103
    ("Über Opas Kopf sind die Zahlen explodiert. Plus zehntausend. Plus hunderttausend. Plus eine Million.", "triumph"),           # 104
    ("Siebzehn Uhr neunundfünfzig und achtundfünfzig Sekunden: Schulden weg. Miete bezahlt.", "triumph"),                                    # 105
    ("Herr Grau hat die Uhr selbst von unserer Tür genommen. Und meinem Opa die Hand gegeben.", "froh"),                           # 106
    ("grau: Hallo, Fritz.", "froh"),                                                                                               # 107
    ("Seitdem liegt das Riesenkissen auf dem Dorfplatz. Und jeden Sonntag um sechs setzen sich zwei alte Männer drauf.", "froh"),  # 108
]
EXTRA = {1: 0.3, 5: 0.35, 7: 0.3, 10: 0.3, 14: 0.3, 16: 0.4, 21: 0.3, 23: 0.4, 27: 0.35, 48: 0.4, 52: 0.3, 55: 0.35, 56: 0.3, 57: 0.4, 63: 0.35, 69: 0.45, 72: 0.45, 77: 0.35, 82: 0.4, 90: 0.4, 97: 0.35, 99: 0.3, 100: 0.45, 105: 0.3, 107: 0.35}
KAPITEL = [(0, 'Freitag, 18:00 – noch 48 Stunden'),
           (17, 'Freitag, 19:00 – noch 47 Stunden'),
           (24, 'Samstag, 7:00 – noch 35 Stunden'),
           (34, 'Samstag, 10:00 – noch 32 Stunden'),
           (49, 'Samstag, 20:00 – noch 22 Stunden'),
           (70, 'Samstag, 23:00 – noch 19 Stunden'),
           (83, 'Sonntag, 6:00 – noch 12 Stunden'),
           (91, 'Sonntag, 17:55 – noch 5 Minuten')]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
