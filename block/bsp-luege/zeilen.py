# Nachbau 1:1 (Auftrag Jonathan 24.12.: „das Video 1 zu 1, aber ohne Stimme nachbauen wie in dem YouTube-Tutorial“).
# Vorlage: das fertige Beispiel aus dem Tutorial YouTube -fgNFJCQZGk (11:52–12:24): „What if every lie made you smaller?“ – Leo zerbricht die
# Lieblingstasse seiner Mitbewohnerin, lügt dreimal und schrumpft jedes Mal, gibt es zu, wird wieder groß, die Tasse bleibt kaputt.
# Ausnahme von der Regel „Handlung von Vorbildern nie 1:1“, weil Jonathan es ausdrücklich so will. Erzähltext nur als Untertitel (deutsch), KEINE Stimme.
ART = "lustig"   # nur für die Musik (hintergrund.wav: leichte, durchlaufende Instrumentalmusik wie im Vorbild)
Z = [
    ("Was wäre, wenn jede Lüge dich kleiner macht?", "staunen"),        # 0 Hook (Frage)
    ("Leo zerbrach die Lieblingstasse seiner Mitbewohnerin.", "froh"),   # 1 Tasse fällt und zerspringt
    ("Er stritt es ab und schrumpfte sofort auf die Hälfte.", "froh"),   # 2 Kopfschütteln → Plopp auf 1/2
    ("Er stritt es wieder ab. Kleiner.", "froh"),                         # 3 → 1/4
    ("Er schob es auf jemand anderen. Noch kleiner.", "froh"),           # 4 (Froschperspektive) zeigt zur Seite → winzig
    ("Jetzt sah sogar die kaputte Tasse riesig aus.", "staunen"),        # 5 Scherben riesig neben ihm
    ("Noch eine Ausrede wirkte plötzlich gefährlich.", "spannung"),      # 6 Schweiß
    ("Schließlich gab er zu, dass es seine Schuld war.", "traurig"),     # 7 (Halbtotale) nickt, Hand auf der Brust
    ("Die Wahrheit machte ihn wieder normal groß.", "froh"),             # 8 Plopp zurück
    ("Leider half das der Tasse überhaupt nicht.", "froh"),              # 9 bückt sich nach den Scherben
]
zeilen = [z for z, _ in Z]; stimmungen = [s for _, s in Z]
PAUSEN = {0: 0.25, 1: 0.35, 3: 0.3, 5: 0.25, 6: 0.35, 8: 0.25}   # Luft nach dem Satz (s), sonst 0,2
