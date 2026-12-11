# q04 „In meiner Stadt geht jede Nacht um 22 Uhr überall der Strom aus – nur bei uns nicht“ (Querformat lang im 3D-Stil, 11.12.)
# Regel: Um Punkt 22 Uhr zieht Papa im Kraftwerk den roten Hebel (Gesetz seit 30 Jahren, damit die Stadt schläft), alles wird dunkel.
# Nur unser Hochhaus leuchtet. Erst kommt Ben zum Laden, dann die Nachbarn, dann 300, dann 20.000 Menschen; Satellitenfoto mit
# 80 Mio. Aufrufen, NASA ruft an. Der Bürgermeister befiehlt Papa, unsere Leitung zu kappen. Offene Frage: Was surrt jede Nacht im
# Keller? Opa tritt seit 2.920 Nächten auf einem Fahrrad mit Dynamo (Versprechen: „Bei dir wird es nie dunkel“). Opa kann nicht mehr,
# ich trete, Papa kappt die Leitung – und nichts passiert. Am Ende treten 20.000 Menschen auf dem Platz, die ganze Stadt leuchtet,
# der Bürgermeister tritt mit Zylinder. Neues Gesetz: Um 22 Uhr steigt die ganze Stadt aufs Fahrrad. Opa schläft endlich.
Z = [
    ("In meiner Stadt geht jede Nacht um Punkt zehn Uhr überall der Strom aus.", "spannung"),                              # 0
    ("In jedem Haus, in jeder Straße, in der ganzen Stadt.", "geheimnis"),                                               # 1
    ("Nur in einem einzigen Haus bleibt das Licht an. In unserem.", "staunen"),                                          # 2
    ("Und letzte Nacht standen deswegen zwanzigtausend Menschen vor unserer Tür.", "spannung"),                          # 3
    ("Der Bürgermeister wollte uns den Strom abstellen. Für immer.", "spannung"),                                        # 4
    ("Dabei wusste keiner, woher unser Licht kommt. Nicht mal ich. Bis ich in unseren Keller gegangen bin.", "geheimnis"),  # 5
    ("Aber von vorn.", "froh"),                                                                                          # 6
    # == Montag, 21:59 ==
    ("Montag, neun Uhr neunundfünfzig. Die ganze Stadt macht sich bereit.", "aufbau"),                                   # 7
    ("Die Leute stellen Kerzen ins Fenster und laden schnell noch ihre Handys.", "aufbau"),                              # 8
    ("Dann schlägt die Uhr zehn. Und das Licht geht aus. Straße für Straße.", "spannung"),                               # 9
    ("Erst die Laternen. Dann die Fenster. Dann sogar die Ampeln.", "spannung"),                                         # 10
    ("Nach zehn Sekunden ist die ganze Stadt schwarz. Man sieht nur noch die Sterne.", "staunen"),                       # 11
    ("Und unser Haus. Unser Haus leuchtet wie ein Leuchtturm mitten im Meer.", "staunen"),                               # 12
    ("Bei uns läuft der Fernseher, der Kühlschrank brummt, und mein Handy hat volles Netz.", "froh"),                    # 13
    ("Mein Papa findet das ganz normal. Er sagt immer: Wir haben eben Glück.", "froh"),                                  # 14
    ("Was komisch ist. Denn mein Papa ist der Mann, der jeden Abend den Strom abstellt.", "geheimnis"),                  # 15
    ("Er arbeitet im Kraftwerk. Und da gibt es einen riesigen roten Hebel.", "aufbau"),                                  # 16
    ("Jeden Abend um Punkt zehn zieht mein Papa daran.", "spannung"),                                                    # 17
    ("So steht es im Gesetz. Seit dreißig Jahren. Damit die ganze Stadt Strom spart und schläft.", "geheimnis"),         # 18
    ("Nur bei uns schläft keiner. Vor allem nicht mein Opa.", "geheimnis"),                                              # 19
    ("Opa wohnt bei uns. Und jeden Abend um zwei Minuten vor zehn passiert etwas Seltsames.", "geheimnis"),              # 20
    ("Opa steht auf, nimmt seine Thermoskanne und geht in den Keller.", "spannung"),                                     # 21
    ("Er schließt die Tür hinter sich ab. Und von unten hört man ein leises Surren.", "geheimnis"),                      # 22
    ("opa: Nie in den Keller nach zehn. Versprochen?", "geheimnis"),                                                     # 23
    ("Ich habe es versprochen. Aber in dieser Nacht bin ich trotzdem die Treppe runtergeschlichen.", "spannung"),        # 24
    ("Durchs Schlüsselloch kam ein warmes gelbes Licht. Und ein Geräusch wie ein Zug, der nie ankommt.", "grusel"),      # 25
    ("Dazu hat jemand ganz schwer geatmet. Ein, aus. Ein, aus.", "grusel"),                                              # 26
    ("Ich bin so schnell ins Bett gerannt, dass ich meine Hausschuhe auf der Treppe vergessen habe.", "froh"),           # 27
    ("Am Morgen standen sie vor meiner Zimmertür. Ordentlich nebeneinander.", "geheimnis"),                              # 28
    # == Dienstag, 22:01 ==
    ("Dienstag. Eine Minute nach zehn klingelt es an unserer Tür.", "spannung"),                                         # 29
    ("Mein bester Freund Ben. Im Schlafanzug. Mit einem Handy auf einem Prozent.", "froh"),                              # 30
    ("Er war mitten in einer Fortnite-Runde und hat gebettelt, ob er bei uns laden darf.", "froh"),                      # 31
    ("Fünf Minuten später kam seine Mama. Dann seine Oma. Dann die ganze Familie Yilmaz von gegenüber.", "action"),      # 32
    ("Um elf saßen vierzehn Leute in unserem Wohnzimmer.", "staunen"),                                                   # 33
    ("Frau Yilmaz hat ihre Waschmaschine mitgebracht. Auf einer Sackkarre.", "froh"),                                    # 34
    ("Herr Novak hat in unserer Badewanne gebadet, weil sein Wasser ohne Strom eiskalt bleibt.", "froh"),                # 35
    ("Und meine Mama hat die ganze Nacht Tee gekocht. Kanne für Kanne.", "froh"),                                        # 36
    ("mama: Wer möchte noch Tee? Wir haben ja Strom!", "froh"),                                                          # 37
    ("Am nächsten Morgen kannte die ganze Straße unser Geheimnis.", "spannung"),                                         # 38
    # == Mittwoch, 22:00 ==
    ("Mittwoch. Um zehn standen dreihundert Menschen vor unserem Haus.", "staunen"),                                     # 39
    ("Mit Handys, Laptops, E-Scootern und sogar einem Kühlschrank auf Rollen.", "froh"),                                 # 40
    ("Papa hat zweihundert Mehrfachstecker gekauft und sie aus allen Fenstern gehängt.", "action"),                      # 41
    ("Unser Haus sah aus wie ein Weihnachtsbaum. Nur mit Kabeln.", "staunen"),                                           # 42
    ("Unten auf dem Platz hat jemand ein Kino aufgebaut. Mit Popcorn. Und unserem Strom.", "froh"),                      # 43
    ("Um Mitternacht hat die halbe Stadt vor unserer Tür getanzt.", "triumph"),                                          # 44
    ("Ich war der beliebteste Junge der Stadt. Plötzlich wollte jeder mein Freund sein.", "triumph"),                    # 45
    ("Aber Opa war nicht dabei. Opa war im Keller. Wie jede Nacht.", "geheimnis"),                                       # 46
    ("Und als er um sechs Uhr morgens hochkam, sah er so müde aus wie noch nie.", "traurig"),                            # 47
    ("Seine Hände haben gezittert. Seine Beine auch.", "traurig"),                                                       # 48
    ("Ich habe ihn gefragt, was er da unten macht. Er hat nur gelächelt.", "geheimnis"),                                 # 49
    ("opa: Ich passe auf, dass es bei dir nie dunkel wird.", "geheimnis"),                                               # 50
    # == Donnerstag, 22:00 ==
    ("Donnerstag. Ein Satellit hat ein Foto von unserem Land gemacht. Bei Nacht.", "aufbau"),                            # 51
    ("Alles schwarz. Hunderte Kilometer. Und genau in der Mitte ein einziger heller Punkt.", "staunen"),                 # 52
    ("Das waren wir.", "staunen"),                                                                                       # 53
    ("Nach einer Stunde hatte das Foto achtzig Millionen Aufrufe.", "action"),                                           # 54
    ("Reporter aus Amerika, aus Japan und aus Brasilien standen vor unserer Tür.", "action"),                            # 55
    ("Sogar die NASA hat angerufen. Sie wollten wissen, ob wir eine neue Energiequelle erfunden haben.", "staunen"),     # 56
    ("Papa hat nur gesagt: Nein. Wir haben eben Glück.", "froh"),                                                        # 57
    ("Und dann ist ein langes schwarzes Auto vorgefahren.", "spannung"),                                                 # 58
    ("Der Bürgermeister. Mit Zylinder und goldener Kette.", "spannung"),                                                 # 59
    ("Er hat gesagt: Gesetz ist Gesetz. Um zehn Uhr schläft die Stadt. Alle.", "spannung"),                              # 60
    ("Dann hat er sich zu meinem Papa gedreht.", "spannung"),                                                            # 61
    ("Morgen um zehn ziehen Sie den Hebel. Und danach kappen Sie die Leitung zu Ihrem eigenen Haus.", "spannung"),       # 62
    ("Sonst verlieren Sie Ihre Arbeit. Und Ihre Wohnung gleich mit.", "traurig"),                                        # 63
    ("Papa hat nichts gesagt. Er hat nur auf seine Schuhe geguckt.", "traurig"),                                         # 64
    ("Spät in der Nacht habe ich ihn in der Küche gehört.", "traurig"),                                                  # 65
    ("papa: Ich muss es tun. Sonst stehen wir auf der Straße.", "traurig"),                                              # 66
    ("mama: Dann sitzen wir eben im Dunkeln. Wie alle anderen.", "traurig"),                                             # 67
    # == Freitag, 21:00 ==
    ("Freitag. Unser letzter Abend mit Licht.", "traurig"),                                                              # 68
    ("Vor unserem Haus standen jetzt zwanzigtausend Menschen. Der ganze Platz war voll.", "staunen"),                    # 69
    ("Viele hatten Schilder dabei: Lasst das Licht an!", "action"),                                                      # 70
    ("Papa hat seinen Helm aufgesetzt und ist ins Kraftwerk gefahren. Ohne ein Wort.", "traurig"),                       # 71
    ("Und Opa saß im Sessel und war so müde, dass er kaum aufstehen konnte.", "traurig"),                                # 72
    ("Um zwei vor zehn hat er es trotzdem versucht. Er ist zur Kellertür gegangen.", "spannung"),                        # 73
    ("Und auf der Treppe ist er einfach stehen geblieben. Seine Beine wollten nicht mehr.", "spannung"),                 # 74
    ("Er hat sich auf eine Stufe gesetzt und mir seinen Schlüssel in die Hand gedrückt.", "geheimnis"),                  # 75
    ("opa: Du musst treten. Ganz schnell. Bevor der Hebel fällt.", "spannung"),                                          # 76
    ("Treten? Ich habe die Tür aufgeschlossen. Und dann habe ich es gesehen.", "spannung"),                              # 77
    # == Freitag, 21:59 ==
    ("Mitten im Keller stand ein altes Fahrrad. Festgeschraubt auf einem Gestell.", "staunen"),                          # 78
    ("Am Hinterrad hing ein Dynamo. Und von dem Dynamo lief ein dickes Kabel nach oben. In unsere Wohnung.", "staunen"), # 79
    ("Daneben war eine Wand voller Striche. Von oben bis unten.", "geheimnis"),                                          # 80
    ("Zweitausendneunhundertzwanzig Striche. Für jede Nacht einen.", "staunen"),                                         # 81
    ("Opa ist jede Nacht Fahrrad gefahren. Acht Jahre lang. Von zehn Uhr bis zum Morgen.", "staunen"),                   # 82
    ("Seit der Nacht, in der ich als Baby im Dunkeln so schlimm geweint habe.", "traurig"),                              # 83
    ("Da hat Opa mir versprochen: Bei dir wird es nie dunkel. Und er hat es jede Nacht gehalten.", "traurig"),           # 84
    ("Ich habe mich auf das Fahrrad gesetzt. Meine Füße kamen kaum an die Pedale.", "spannung"),                         # 85
    ("Im Kraftwerk hat Papa auf die Uhr geschaut. Zehn Uhr. Und er hat den Hebel gezogen.", "spannung"),                 # 86
    ("Durch das Kellerfenster habe ich gesehen, wie die Stadt dunkel wird.", "spannung"),                                # 87
    ("Und ich bin getreten. So schnell ich konnte.", "action"),                                                          # 88
    ("Die Glühbirne über mir ist heller geworden. Oben im Haus gingen die Fenster an. Eins nach dem anderen.", "triumph"),  # 89
    ("Draußen haben zwanzigtausend Menschen gejubelt.", "triumph"),                                                      # 90
    ("Um fünf nach zehn hat Papa die Leitung zu unserem Haus gekappt. Mit einer riesigen Zange.", "spannung"),           # 91
    ("Und nichts ist passiert. Unser Haus hat einfach weitergeleuchtet.", "staunen"),                                    # 92
    ("Der Bürgermeister hat geschrien: Das ist unmöglich!", "action"),                                                   # 93
    ("Er ist mit Papa in unser Haus gestürmt. Die Treppe runter. Direkt in den Keller.", "action"),                      # 94
    ("Und da saß ich. Mit knallrotem Kopf und Beinen, die gebrannt haben wie Feuer.", "spannung"),                       # 95
    ("Die Glühbirne über mir war nur noch ein kleines Glimmen.", "spannung"),                                            # 96
    ("Papa hat das Fahrrad gesehen. Und die Wand mit den Strichen. Und Opa auf der Treppe.", "staunen"),                 # 97
    ("Und da hat er es verstanden. Acht Jahre lang. Jede Nacht.", "traurig"),                                            # 98
    ("papa: Papa. Warum hast du nie etwas gesagt?", "traurig"),                                                          # 99
    ("opa: Weil man ein Versprechen am besten leise hält.", "traurig"),                                                  # 100
    ("Dann konnten meine Beine nicht mehr. Und die Glühbirne ist ausgegangen.", "stille"),                               # 101
    ("Zum ersten Mal in meinem Leben war unser Haus dunkel.", "stille"),                                                 # 102
    ("Und dann habe ich draußen etwas gehört. Ein Klingeln. Ganz viele Klingeln.", "staunen"),                           # 103
    ("Fahrradklingeln.", "staunen"),                                                                                     # 104
    # == Freitag, 22:15 ==
    ("Ben stand vor unserem Kellerfenster. Mit seinem Fahrrad.", "froh"),                                                # 105
    ("Er hatte durchs Fenster alles gefilmt. Und an die ganze Stadt geschickt.", "aufbau"),                              # 106
    ("Hinter ihm stand der ganze Platz. Zwanzigtausend Menschen. Und fast alle hatten ihr Fahrrad dabei.", "triumph"),   # 107
    ("Papa hat sofort verstanden. Er hat das Kabel vom Dynamo genommen und es durchs Fenster nach draußen gereicht.", "action"),  # 108
    ("Herr Novak hat ein zweites Kabel gebracht. Frau Yilmaz ein drittes. Dann zehn. Dann hundert.", "action"),          # 109
    ("Die Leute haben ihre Fahrräder auf den Ständer gestellt und angefangen zu treten. Tausende gleichzeitig.", "action"),  # 110
    ("Erst ging unser Haus wieder an. Dann das Haus daneben. Dann die ganze Straße.", "triumph"),                        # 111
    ("Dann die Laternen. Dann die Ampeln. Dann die ganze Stadt.", "triumph"),                                            # 112
    ("Um halb elf hat unsere Stadt zum ersten Mal seit dreißig Jahren in der Nacht geleuchtet.", "triumph"),             # 113
    ("Und mitten auf dem Platz saß der Bürgermeister auf einem goldenen Fahrrad und hat getreten.", "froh"),             # 114
    ("Mit Zylinder.", "froh"),                                                                                           # 115
    # == Seitdem ==
    ("Am nächsten Morgen hat der Bürgermeister ein neues Gesetz gemacht.", "aufbau"),                                    # 116
    ("Um zehn geht immer noch überall der Strom aus. Aber dann steigt die ganze Stadt aufs Fahrrad.", "froh"),           # 117
    ("Jeder eine halbe Stunde. Und wer am meisten tritt, bekommt am Samstag ein Eis gratis.", "froh"),                   # 118
    ("Papa zieht immer noch jeden Abend den Hebel. Dann fährt er nach Hause und tritt mit.", "froh"),                    # 119
    ("Auf dem Satellitenfoto ist unser Land nachts kein schwarzer Fleck mehr. Sondern ein riesiges Leuchten.", "staunen"),  # 120
    ("Und Opa?", "geheimnis"),                                                                                           # 121
    ("Opa geht jetzt jeden Abend um zehn ins Bett. Zum ersten Mal seit acht Jahren.", "traurig"),                        # 122
    ("Unten im Keller steht immer noch sein altes Fahrrad.", "stille"),                                                  # 123
    ("Und manchmal, wenn alle schlafen, gehe ich runter und trete ein paar Runden.", "stille"),                          # 124
    ("Nicht für den Strom. Den haben wir jetzt genug.", "stille"),                                                       # 125
    ("Sondern damit es bei Opa nie dunkel wird.", "triumph"),                                                            # 126
]
EXTRA = {2: 0.3, 5: 0.35, 11: 0.3, 22: 0.3, 23: 0.35, 26: 0.3, 53: 0.4, 63: 0.3, 77: 0.4, 81: 0.35, 84: 0.3, 92: 0.3,
         98: 0.3, 100: 0.4, 101: 0.4, 102: 0.45, 104: 0.4, 113: 0.3, 121: 0.4, 125: 0.3, 126: 0.3}
KAPITEL = [(0, "Montag, 21:59 Uhr"), (29, "Dienstag, 22:01 Uhr"), (39, "Mittwoch, 22:00 Uhr"), (51, "Donnerstag, 22:00 Uhr"),
           (68, "Freitag, 21:00 Uhr"), (78, "Freitag, 21:59 Uhr"), (105, "Freitag, 22:15 Uhr"), (116, "Seitdem")]
KAPITEL_EN = [(0, "Monday, 9:59 PM"), (29, "Tuesday, 10:01 PM"), (39, "Wednesday, 10:00 PM"), (51, "Thursday, 10:00 PM"),
              (68, "Friday, 9:00 PM"), (78, "Friday, 9:59 PM"), (105, "Friday, 10:15 PM"), (116, "Ever since")]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
