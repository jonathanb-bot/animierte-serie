# Zeitplan ohne Stimme (bsp-anime): Abschnitte des Kampfes als „Zeilen“ ohne Wörter (keine Untertitel). Dauer = letztes Ende + 1,6 s.
import json
A = [(0.0, "Ruinenplatz, roter Mond, der Kämpfer kommt"), (3.4, "Der Dämon hebt den Kopf"), (5.2, "Augen leuchten"), (6.6, "Schwert ziehen"),
     (7.8, "Großschwert holt aus"), (9.6, "Einschlag, Ausweichen"), (10.8, "Den Arm hinauf"), (12.6, "Sprung, Drehung, Horn ab"), (14.8, "Gebrüll"),
     (16.0, "Getroffen, gegen die Säule"), (17.6, "Am Boden"), (19.2, "Aura"), (21.6, "Dämon holt aus"), (23.0, "Ansturm"), (24.6, "Zusammenprall"),
     (25.8, "Durch die Klinge, durch den Dämon"), (27.6, "Landung, Schwert zurück"), (29.8, "Der Dämon zerfällt"), (33.4, "Er geht"), (36.0, "Ende")]
z = [{"text": t, "start": s, "dauer": round((A[i + 1][0] if i + 1 < len(A) else 36.0) - s, 3), "woerter": []} for i, (s, t) in enumerate(A[:-1])]
json.dump({"dauer": 37.6, "ohneStimme": True, "zeilen": z}, open("plan_final.json", "w"), ensure_ascii=False, indent=1)
print(len(z), "Abschnitte, Dauer", z[-1]["start"] + z[-1]["dauer"] + 1.6)
