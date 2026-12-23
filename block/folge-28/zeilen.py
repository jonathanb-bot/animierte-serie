# b28 „Türen“ – Art „Was wäre, wenn …“, 29.12. (Bauplan block/bauplan.md). Zeigt viele Welten (Jonathan 22.12.: Großstädte, Wildnis …).
# Regel: Jede Tür im Haus führt in ein anderes Land, aber nur, solange sie offen bleibt. Fällt sie zu, zeigt sie morgen woanders hin (Haustür: Paris → Wüste).
# Saat: die Katzenklappe, „wohin die führt, weiß keiner“ (Z. 5), daneben hängt Mamas Sonnenhut (nur Bild). Ernte: Mama krabbelt mit Sonnenbrille heraus.
ART = "lustig"
Z = [
    ("Was wäre, wenn jede Tür bei dir in ein anderes Land führt?", "staunen"),   # 0
    ("Bei mir ist das seit heute so. Und ich will überall ein Eis essen, bevor Mama um sechs heimkommt!", "froh"),   # 1
    ("Badtür: New York! Kleiderschrank: Dschungel! Kühlschrank: Südpol!", "action"),   # 2
    ("papa: Kein Problem! Ich hole nur kurz Brot in Paris.", "froh"),   # 3
    ("Nur eine Regel: Die Türen müssen offen bleiben.", "geheimnis"),   # 4
    ("Und die Katzenklappe? Wohin die führt, weiß keiner.", "geheimnis"),   # 5
    ("Also lasse ich alle Türen auf. Auch den Kühlschrank.", "froh"),   # 6
    ("Doch dann watscheln vierzig Pinguine in die Küche!", "action"),   # 7
    ("Ich schiebe sie zurück und knalle die Tür zu. Peng! Vom Luftzug fallen alle Türen zu.", "action"),   # 8
    ("Und Papa ist noch in Paris.", "stille"),   # 9
    ("Ich reiße die Haustür wieder auf. Aber da ist jetzt nur noch Wüste!", "spannung"),   # 10
    ("Fünf vor sechs. Gleich kommt Mama. Und Papas Handy klingelt hier auf dem Tisch!", "spannung"),   # 11
    ("Es gibt nur eine Klappe, die nie zugefallen ist.", "geheimnis"),   # 12
    ("Wenn ich hineinkrieche, komme ich vielleicht nie zurück.", "stille"),   # 13
    ("Also halte ich die Luft an und stecke den Kopf hinein.", "spannung"),   # 14
    ("Ein Strand. Palmen. Und zwei Liegestühle.", "staunen"),   # 15
    ("mama: Mach die Klappe zu! Es zieht!", "froh"),   # 16
    ("Neben ihr liegt Papa. Mit dem Brot.", "froh"),   # 17
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
HANDLUNG = {
    "satz": "Weil ich in jedem Land ein Eis will, lasse ich alle Türen auf, dadurch kommen die Pinguine, ich knalle die Tür zu und Papa ist weg, also muss ich in die unbekannte Klappe kriechen oder auf Papa verzichten",
    "wunsch": "in jedem Land ein Eis essen, bevor Mama um sechs heimkommt",
    "gegner": "Die Zeit und Mama, die um sechs heimkommt und alles herausfinden würde",
    "einsatz": 1, "saat": 5, "versuch": 10, "kippt": 8, "entscheidung": 14, "preis": 14, "ernte": 16,
}
EXTRA = {0: 0.15, 1: 0.15, 2: 0.1, 3: 0.15, 5: 0.25, 7: 0.15, 8: 0.3, 9: 0.4, 10: 0.25, 11: 0.2, 12: 0.2, 13: 0.35, 14: 0.45, 15: 0.25, 16: 0.2}
