# q06 „In meiner Stadt gehört jedes Haus dem, der zuletzt darin geschlafen hat“ (Querformat lang im 3D-Stil, 20.12., Weihnachten)
# Regel: Ein Haus gehört dem, der zuletzt darin geschlafen hat – also dem, der als Letzter darin aufwacht. Um 8 Uhr prüft der Schlafprüfer.
# Einsatz: Wir kommen an Heiligabend von Oma zurück, Frau Krall („Schlafkönigin“, 312 Häuser) liegt in Mamas Bett, alle Geschenke drin.
# Krall gewinnt: Schlafkolonne in jedem Bett + heute Nacht die ganze Straße; der Schlafbus war leer (Falle); Ohrstöpsel gegen 400 Wecker.
# Umdeutung: Opa schläft seit gestern 15 Uhr im Weihnachtsmann-Kostüm auf dem Dachboden → das Haus gehört ihm, wenn er nach Krall aufwacht.
# Finale: Krall will Opa wecken, wir wecken Krall und lassen Opa schlafen. Beat-Sheet und Absprung-Zeitmarken: plan.md.
Z = [
    # == Heiligabend, 18:00 – noch 14 Stunden ==
    ("In meiner Stadt gehört jedes Haus dem, der zuletzt darin geschlafen hat.", "spannung"),                                      # 0
    ("Und an Heiligabend lag eine fremde Frau im Bett meiner Mama.", "spannung"),                                                  # 1
    ("Mit all unseren Geschenken unterm Baum. Und mit meinem Opa, der seit gestern verschwunden war.", "geheimnis"),               # 2
    ("Denn am Ende dieser Nacht standen vierhundert Menschen im Schlafanzug auf unseren Dächern. Jeder mit einem Wecker in der Hand.", "spannung"), # 3
    ("Und am Ende gehörte unser Haus jemandem, mit dem keiner gerechnet hat.", "geheimnis"),                                       # 4
    ("Wenn dir die Geschichte gefällt: Ein Like und ein Abo unterstützen mich wirklich sehr. Und kosten dich nichts.", "froh"),    # 5
    ("Heiligabend, sechs Uhr. Wir kommen von meiner Oma zurück, und in unserem Haus brennt Licht.", "geheimnis"),                  # 6
    ("Papa steckt den Schlüssel ins Schloss. Er passt nicht mehr.", "spannung"),                                                   # 7
    ("Dann geht die Tür auf. Und da steht eine Frau in Mamas Bademantel. Mit einer rosa Schlafmaske auf der Stirn.", "spannung"),  # 8
    ("krall: Ich habe letzte Nacht hier geschlafen. Frohe Weihnachten. Mein Haus.", "spannung"),                                   # 9
    ("Hinter ihr steht Bruno, ihr Butler. Ein riesiger Mann im Frack. Er trägt ihr Kopfkissen wie eine Krone.", "spannung"),       # 10
    ("Drinnen bellt unser Hund Bello am Fenster. Bruno zieht einfach den Vorhang zu.", "traurig"),                                 # 11
    ("Das war Frau Krall. Die Schlafkönigin. Ihr gehören schon dreihundertzwölf Häuser.", "geheimnis"),           # 12
    ("mama: Da drin liegen die Geschenke für die Kinder!", "traurig"),                                                             # 13
    ("krall: Morgen um acht kommt der Schlafprüfer. Wer dann als Letzter hier drin aufgewacht ist, dem gehört es. Für immer.", "spannung"), # 14
    ("Und die Tür ging zu. Mit unserem Weihnachtsbaum dahinter.", "traurig"),                                                      # 15
    ("Wir hatten vierzehn Stunden. Einer von uns musste da rein, einschlafen und nach ihr aufwachen.", "spannung"),                # 16
    ("Und Opa? Opa wollte nicht mit zu Oma. Ich hab noch was zu erledigen, hat er gesagt. Seitdem geht er nicht mehr ans Handy.", "geheimnis"), # 17
    # == 19:30 – noch 12 Stunden ==
    ("Halb acht. Papa hält unten die Leiter fest, und ich klettere zu meinem Kinderzimmerfenster hoch.", "action"),                # 18
    ("Das Fenster klemmt. Ich drücke. Es springt auf, und der Schnee fällt vom Sims auf Papas Mütze.", "action"),                  # 19
    ("Ich rutsche rein. Mein Zimmer ist dunkel. Und in meinem Bett liegt ein fremder Mann im gestreiften Schlafanzug.", "spannung"), # 20
    ("Er schnarcht. Mit meinem Kuscheltier im Arm.", "spannung"),                                                                  # 21
    ("Ich schleiche in den Flur. Im Bett von meinen Eltern: noch einer. Auf dem Sofa: zwei. In der Badewanne: eine Oma mit Wärmflasche.", "spannung"), # 22
    ("Acht Schläfer. In unserem Haus. Frau Krall hat eine ganze Schlafkolonne.", "geheimnis"),                                     # 23
    ("Dann höre ich sie unten am Telefon.", "spannung"),                                                                           # 24
    ("krall: Die ganze Straße ist über Weihnachten verreist. Heute Nacht schlafen wir in allen vierzig Häusern.", "spannung"),     # 25
    ("Alle vierzig. Auch bei Ben. Auch bei den Yilmaz. Auch bei der alten Frau Sommer, die seit fünfzig Jahren hier wohnt.", "spannung"), # 26
    ("Und genau in dem Moment knarrt die Treppe unter meinem Fuß.", "spannung"),                                                   # 27
    ("Bruno packt mich am Kragen, trägt mich durchs ganze Haus und setzt mich draußen in den Schnee. Wie einen Sack Kartoffeln.", "action"), # 28
    ("Mein Kuscheltier hat er gleich dabehalten.", "traurig"),                                                                     # 29
    ("Vor dem Haus springt ein Bus an. Darauf steht: Schlafkolonne Krall. Und er fährt los, die Straße runter.", "spannung"),      # 30
    # == 20:00 – noch 12 Stunden ==
    ("Ich renne in die Garage und reiße Opas alten Holzschlitten von der Wand.", "action"),                                        # 31
    ("Papa springt hinter mich, und wir sausen den Berg runter. Direkt hinter dem Bus her.", "action"),                            # 32
    ("Der Bus biegt ab. Wir nicht. Wir fliegen über einen Gartenzaun, durch einen Schneemann und wieder auf die Straße.", "action"), # 33
    ("Die Karotte vom Schneemann steckt in Papas Schal.", "froh"),                                                                 # 34
    ("Unten am Berg holen wir ihn ein. Papa lenkt den Schlitten vor den Bus, der Bus bremst, rutscht und dreht sich.", "action"),  # 35
    ("Und bleibt mit der Nase in einer riesigen Schneewehe stecken.", "triumph"),                                                  # 36
    ("Wir haben gejubelt. Bis ich durchs Fenster geschaut habe.", "spannung"),                                                     # 37
    ("Der Bus war leer. Kein einziger Schläfer drin. Nur ein Zettel am Lenkrad.", "spannung"),                                     # 38
    ("Danke fürs Ablenken. Gruß, K.", "spannung"),                                                                                 # 39
    ("Während wir dem Bus hinterhergejagt sind, haben sich ihre Leute in alle Häuser geschlichen. Durch Kellerfenster, Katzenklappen und Kamine.", "spannung"), # 40
    ("In allen vierzig Häusern unserer Straße lag jetzt ein Fremder im Bett.", "traurig"),                                         # 41
    ("Und dann hat Papas Handy vibriert. Eine Nachricht. Von Opa. Abgeschickt gestern um drei.", "geheimnis"),                     # 42
    ("Nur ein Wort: Pssst.", "geheimnis"),                                                                                         # 43
    # == 22:00 – noch 10 Stunden ==
    ("Zehn Uhr abends. Papa ruft die Nachbarn an. Einen nach dem anderen. Alle kommen sofort zurück.", "action"),                  # 44
    ("Familie Yilmaz kommt aus Hamburg. Ben und seine Eltern aus den Bergen. Frau Sommer im Taxi, mit Lockenwicklern.", "action"), # 45
    ("Um elf stehen vierzig Familien im Schnee vor ihren eigenen Häusern. Und keiner kommt rein.", "traurig"),                     # 46
    ("Hinter jedem Fenster schnarcht ein Fremder. Und vor jeder Tür steht ein Schild: Schlafkolonne Krall. Bitte nicht stören.", "spannung"), # 47
    ("Da hatte ich eine Idee. Wenn wir nicht reinkommen, dann müssen die eben raus.", "spannung"),                                 # 48
    ("Und was holt jeden aus dem Bett? Ein Wecker.", "froh"),                                                                      # 49
    ("Wir haben alle Wecker der Stadt eingesammelt. Aus Küchen, aus Kinderzimmern, aus dem Uhrenladen von Herrn Pfeiffer.", "action"), # 50
    ("Herr Pfeiffer hat sogar seine sieben Kuckucksuhren mitgebracht. Unter dem Arm.", "froh"),                                    # 51
    ("Fünfzig. Hundert. Zweihundert. Um halb drei hatten wir vierhundert Wecker.", "triumph"),                                     # 52
    ("Die Nachbarn haben Leitern an jedes Haus gelehnt. Und um halb vier standen vierhundert Menschen im Schlafanzug auf den Dächern.", "spannung"), # 53
    ("Jeder mit einem Wecker in der Hand. Jeder an einem Kamin. Alle Wecker auf genau vier Uhr gestellt.", "spannung"),            # 54
    ("Ich stand auf unserem Dach. Unter mir schlief Frau Krall. Noch dreißig Sekunden.", "spannung"),                              # 55
    # == 4:00 – noch 4 Stunden ==
    ("Vier Uhr. Vierhundert Wecker klingeln gleichzeitig. Die ganze Straße scheppert wie eine Kirchenglocke.", "action"),          # 56
    ("Und die Schläfer fliegen aus den Betten.", "action"),                                                                        # 57
    ("Einer springt in Unterhose aus dem Fenster in den Schnee. Zwei rennen gegeneinander. Die Oma aus unserer Badewanne rennt mit Wärmflasche die Straße runter.", "action"), # 58
    ("Und wir rennen rein. Jede Familie in ihr eigenes Haus. Ins Bett, Augen zu, schlafen.", "action"),                            # 59
    ("Bei den Yilmaz: wieder ihr Haus. Bei Ben: wieder seins. Frau Sommer schläft schon auf der Treppe.", "triumph"),              # 60
    ("Neununddreißig Häuser zurück. Neununddreißig von vierzig.", "triumph"),                                                      # 61
    ("Nur unser Haus nicht.", "spannung"),                                                                                         # 62
    ("Frau Krall hat einfach weitergeschlafen. Ohrstöpsel. Zwei Stück in jedem Ohr.", "spannung"),                                 # 63
    ("Und Bruno stand vor ihrer Schlafzimmertür. Hellwach. Mit einem Topfdeckel in der Hand.", "spannung"),                        # 64
    ("Frau Krall hatte ihm gesagt: Wer mich weckt, bevor der Prüfer kommt, fliegt raus.", "spannung"),                             # 65
    ("Papa hat es trotzdem versucht. Bruno hat ihn hochgehoben und zum Fenster rausgestellt. In den Vorgarten. Barfuß.", "traurig"), # 66
    ("Um sechs saß meine Familie im Auto. Die Heizung lief. Draußen hat es geschneit.", "traurig"),                                # 67
    ("mama: Dann feiern wir Weihnachten eben hier im Auto. Hauptsache, wir sind zusammen.", "traurig"),                            # 68
    ("Aber wir waren nicht zusammen. Opa fehlte immer noch.", "traurig"),                                                          # 69
    # == 7:30 – noch 30 Minuten ==
    ("Halb acht. Ich stehe noch einmal auf unserem Dach, neben dem Kamin. Und dann höre ich es.", "geheimnis"),                    # 70
    ("Ein Schnarchen. Ganz tief. Aus dem Dach. Ich kenne nur einen Menschen auf der Welt, der so schnarcht.", "geheimnis"),        # 71
    ("Ich klettere durch die Dachluke auf den Dachboden. Und da liegt er.", "spannung"),                                           # 72
    ("Mein Opa. Im Weihnachtsmann-Kostüm. Mit roten Ohrenschützern. Zwischen hundert Geschenken.", "froh"),                        # 73
    ("Er hat gestern die Geschenke versteckt, sich kurz hingelegt und ist eingeschlafen. Seit gestern um drei. Daher das Pssst.", "froh"), # 74
    ("Opa schläft so tief, dass er einmal ein ganzes Gewitter verschlafen hat. Im Zelt.", "froh"),                                 # 75
    ("Und dann habe ich es verstanden. Opa hat in diesem Haus geschlafen. Länger als Frau Krall. Er schläft immer noch.", "spannung"), # 76
    ("Wenn Opa nach ihr aufwacht, gehört das Haus uns.", "spannung"),                                                              # 77
    ("Wir mussten Frau Krall wecken. Und Opa schlafen lassen. In einem Haus. In dreißig Minuten.", "spannung"),                    # 78
    ("Ich hab Papa gewunken. Und unten hat Bruno nach oben geschaut.", "spannung"),                                                # 79
    # == 7:55 – noch 5 Minuten ==
    ("Fünf vor acht. Bruno reißt Frau Krall die Ohrstöpsel raus.", "action"),                                                      # 80
    ("krall: Auf dem Dachboden schläft einer? Weckt ihn! Sofort!", "action"),                                                      # 81
    ("Sie rennt die Treppe hoch, im Bademantel, mit einer Trompete. Bruno hinter ihr, mit dem Topfdeckel.", "action"),             # 82
    ("Ich ziehe die Leiter zum Dachboden hoch. Sie springt und hält sich an der letzten Sprosse fest.", "action"),                 # 83
    ("Und dann hat sie geblasen. So laut, dass vom Dach der ganze Schnee runtergerutscht ist.", "action"),                         # 84
    ("Opa hat gezuckt. Er hat sich umgedreht. Sein Bart hat gewackelt.", "spannung"),                                              # 85
    ("Ich habe ihm die Ohrenschützer festgehalten. Und dann kam von draußen ein Summen.", "geheimnis"),                            # 86
    ("Vierhundert Menschen standen im Schlafanzug vor unserem Haus. Und sie haben gesummt. Stille Nacht. Ganz leise.", "froh"),    # 87
    ("Opa hat gelächelt. Und weitergeschnarcht.", "froh"),                                                                         # 88
    ("Sieben Uhr neunundfünfzig. Frau Krall steht im Flur. Hellwach. Wütend. Aufgewacht.", "spannung"),                            # 89
    ("Acht Uhr. Es klingelt. Der Schlafprüfer, mit Hut, Klemmbrett und einem riesigen Stempel.", "spannung"),                      # 90
    ("Er geht durchs ganze Haus. Er schaut auf Frau Krall. Er klettert auf den Dachboden. Er schaut auf Opa.", "spannung"),        # 91
    ("Dann hat er gestempelt. Letzter Schläfer: Fritz. Das Haus gehört uns.", "triumph"),                                          # 92
    ("Die ganze Straße hat gejubelt. Und Frau Krall hat einfach dagestanden, im Schnee, ganz allein.", "traurig"),                 # 93
    ("Da hat meine Mama ihr einen Teller hingehalten. Mit Plätzchen. Und sie reingeholt.", "froh"),                                # 94
    ("Um neun ist Opa aufgewacht und hat gefragt, warum vierhundert Leute in Schlafanzügen in unserem Vorgarten stehen.", "froh"), # 95
    ("Und Frau Krall? Die ist nach dem Essen auf unserem Sofa eingeschlafen. Zum ersten Mal seit dreißig Jahren.", "geheimnis"),   # 96
    ("Und Opa war schon wach.", "spannung"),                                                                                       # 97
]
EXTRA = {1: 0.35, 2: 0.3, 4: 0.4, 7: 0.3, 9: 0.35, 15: 0.4, 17: 0.4, 21: 0.3, 23: 0.35, 27: 0.4, 30: 0.4, 36: 0.3, 38: 0.35, 39: 0.4, 43: 0.45, 48: 0.3, 55: 0.45, 57: 0.3, 62: 0.45, 64: 0.35, 69: 0.45, 71: 0.35, 73: 0.3, 77: 0.4, 79: 0.45, 85: 0.35, 88: 0.35, 89: 0.3, 91: 0.35, 92: 0.4, 96: 0.4}
KAPITEL = [
    (0, 'Heiligabend, 18:00 – noch 14 Stunden'),
    (18, '19:30 – noch 12 Stunden'),
    (31, '20:00 – die Verfolgung'),
    (44, '22:00 – noch 10 Stunden'),
    (56, '4:00 – noch 4 Stunden'),
    (70, '7:30 – noch 30 Minuten'),
    (80, '7:55 – noch 5 Minuten'),
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
