"""Zeitplan des Films ohne Blender: wann welcher Satz beginnt. Nutzt ton/zeiten.json (gemessen), sonst Schätzungen.
python zeitplan.py   zeigt Kapitel, Sätze und Startzeiten."""
import json, os, re, sys
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
import drehtext
FPS = 24      # Jeder Satz dauert eine ganze Zahl Bilder, damit Bild und Ton genau zusammenbleiben und Sätze einzeln neu gerendert werden können


def satzzeiten(text, dauer):
    """Geschätzte Startzeit jedes Teilsatzes (an . ? ! : getrennt), solange keine Messung vorliegt."""
    teile = [x for x in re.split(r'(?<=[.?!:])[“"]?\s+', text) if x.strip()]; g = [drehtext.schaetzung(x) + .16 for x in teile]; su = sum(g) or 1; t = 0; out = []
    for x in g: out.append(round(t, 3)); t += x / su * dauer
    return out


def zeitplan():
    """Liste (nr, von, bis, Sprechbeginn, Teilsatzstarts). Nimmt ton/zeiten.json, wenn es die Stimme schon gibt."""
    p = os.path.join(HIER, 'ton', 'zeiten.json'); z = json.load(open(p)) if os.path.exists(p) else {}
    t, plan = 0, []
    for nr, (text, pause, wer, wie) in drehtext.T.items():
        e = z.get(str(nr)) if text else dict(dauer=0., saetze=[0.], worte=[0.]); d = e['dauer'] if e else drehtext.schaetzung(text); s = e['saetze'] if e else satzzeiten(text, d)
        n = round((d + pause) * FPS); plan.append(dict(nr=nr, von=t / FPS, bis=(t + n) / FPS, bilder=n, sprich=d, saetze=s, text=text, worte=(e or {}).get('worte'), wer=wer, huelle=(e or {}).get('huelle'))); t += n
    return plan


def bei(e, wort, nr=1):
    """Sekunde im Satz e (Eintrag aus zeitplan()), in der ein Wort gesprochen wird. Gemessen, wenn die Stimme da ist, sonst geschätzt."""
    text = e['text']; i = -1
    for _ in range(nr): i = text.index(wort, i + 1)
    w = len(text[:i].split()) if text[:i].endswith((' ', '„', '“')) or i == 0 else len(text[:i].split()) - 1
    if text[:i].endswith('„'): w -= 1
    if e.get('worte'): return e['worte'][max(0, min(w, len(e['worte']) - 1))]
    g = [.6 + len(x) + (3 if x[-1] in '.?!:“' else 0) for x in text.split()]; return e['sprich'] * sum(g[:w]) / sum(g)


if __name__ == '__main__':
    for e in zeitplan(): print('%3d  %6.1f  %4.1f s  %-10s %s' % (e['nr'], e['von'], e['bis'] - e['von'], e['wer'] or '(stumm)', e['text'] or drehtext.T[e['nr']][3]))
