# Gemini-Cache der englischen b08-Stimme (02.12., Kontingent nach 10 von 12 Abschnitten leer)
Wiederherstellen im frischen Container (verlustfrei bis auf 32-Bit-Rundung, Stimme unbearbeitet, Issue #41):

    mkdir -p .cache/tts && for f in block/folge-08/en_cache/*.flac; do ffmpeg -v error -y -i $f -f f32le -ac 1 -ar 24000 .cache/tts/$(basename $f .flac).f32; done
    cd block/folge-08 && SPRACHE=en GRUPPE=3 python3 stimme_en.py

Dann fragt `stimme_en.py` nur noch die fehlenden Abschnitte 11–12 (Mama, „Boom. Good night.“) an. Nach dem Einsetzen diesen Ordner löschen.
