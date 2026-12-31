# Probe für die Angleichung ans Vorbild (31.12.): rendert eine fertige Folge MIT Struktur auf den Flächen (werkzeug.strukturieren_alle),
# ohne die Folge selbst zu ändern. Aufruf wie die Folge: Blender -b -P probe_struktur.py -- …   FILM=film_museum.py (Standard)
import os, sys
os.environ["STRUKTUR"] = os.environ.get("STRUKTUR_PROBE", "1")
os.environ["FARBLOOK"] = os.environ.get("FARBLOOK_PROBE", "1")
os.environ["STOFF"] = os.environ.get("STOFF_PROBE", "1")
os.environ["TIEFE"] = os.environ.get("TIEFE_PROBE", "1")
os.environ["UT_WOERTER"] = os.environ.get("UT_WOERTER_PROBE", "2")
_ziel = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.environ.get("FILM", "film_museum.py"))
__file__ = _ziel
exec(compile(open(_ziel).read(), _ziel, "exec"))
