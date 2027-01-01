"""Prüfbilder: python pruefen.py <ordner> <nummern wie 1-10,12> [breite] [proben]"""
import sys, os, importlib, glob
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from engine import regie
for p in sorted(glob.glob(os.path.join(H, 'szenen', 'k*.py'))): importlib.import_module('szenen.' + os.path.basename(p)[:-3])


def nummern(s):
    out = []
    for x in s.split(','):
        a, _, b = x.partition('-'); out += range(int(a), int(b or a) + 1)
    return out


if __name__ == '__main__':
    anteile = tuple(float(x) for x in os.environ.get('ANTEILE', '.45').split(','))
    regie.standbilder(nummern(sys.argv[2]), sys.argv[1], anteile, int(sys.argv[3]) if len(sys.argv) > 3 else 480, int(sys.argv[4]) if len(sys.argv) > 4 else 6, 'CPU')
