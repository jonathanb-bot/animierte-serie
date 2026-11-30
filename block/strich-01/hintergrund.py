# Kulissen per Gemini-Bildmodell im Look des Vorbilds (gemalt, fast realistisch, weiches Licht, leer – Figuren zeichnen wir selbst)
import base64, json, sys, urllib.request, os
REF = "/tmp/claude-0/-home-user-animierte-serie/9b8e344b-ec3c-5c01-b2c7-6752d32955d8/scratchpad/vorbild/maxres2.jpg"
MODELL = os.environ.get("MODELL", "gemini-3-pro-image")
STIL = ("Match the reference image's background style exactly: a soft digital painting that looks almost photorealistic, warm gentle "
        "window light, slightly desaturated sage-green walls, cream kitchen cabinets, terracotta floor tiles, cozy lived-in details, "
        "shallow depth, no outlines. Vertical 9:16 frame, camera at the eye height of a child. ABSOLUTELY NO people, no characters, "
        "no text, no letters, no logos. Leave the lower middle of the floor/table free and uncluttered so cartoon characters can be placed there.")
SZENEN = {
 "kueche_weit": "Empty galley kitchen seen from one end, long view towards an open white door at the back, cabinets on the right, a window on the left.",
 "kueche_tisch": "Close view of a sturdy wooden kitchen table in the same kitchen, tabletop in the lower third, empty tabletop, kitchen cabinets and a window softly blurred behind.",
 "kueche_tuer": "The same kitchen looking straight at the open white door to the hallway, the doorway in the center, warm hallway light behind it, empty floor in front.",
}
def bild(name, text):
    ref = base64.b64encode(open(REF, "rb").read()).decode()
    body = {"contents": [{"parts": [{"inline_data": {"mime_type": "image/jpeg", "data": ref}}, {"text": text + " " + STIL}]}],
            "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": "9:16", "imageSize": "2K"}}}
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODELL}:generateContent",
                                 data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": "dummy"})
    d = json.load(urllib.request.urlopen(req, timeout=300))
    for p in d["candidates"][0]["content"]["parts"]:
        if "inlineData" in p:
            open(f"hg/{name}.png", "wb").write(base64.b64decode(p["inlineData"]["data"])); print(name, "ok"); return
    print(name, "kein Bild", json.dumps(d)[:300])
for n in (sys.argv[1:] or SZENEN): bild(n, SZENEN[n])
