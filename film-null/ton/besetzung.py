"""Besetzung: jede Stimme ist frei erfunden und nur aus einer Beschreibung entworfen (Qwen3-TTS VoiceDesign), niemand wird nachgeahmt.
B[figur] = (Beschreibung, {probe: (Spielweise, Probetext)})   'ruhig' ist die Grundprobe, weitere Proben sind dieselbe Figur mit starkem Gefühl.
R[nr] = Probe für diese Zeile (sonst 'ruhig')."""
D = ' Native German speaker, standard High German without any accent, clean studio recording, no background noise, no reverb, full voice, never whispering.'
B = {
'kael': ('Male, 16 years old, teenage boy, young but already broken voice, medium pitch, slightly husky. Dry, deadpan, laid-back and a little tired, understated, unimpressed by everything.', {
    'ruhig': ('Calm, bored, matter-of-fact, relaxed pace.', 'Ja, kann schon sein. Ich habe heute eigentlich nur zwei Dinge vor: etwas essen und dann schlafen. Der Rest ist mir, ehrlich gesagt, ziemlich egal.'),
    'ernst': ('For once serious, awake, urgent and determined, loud and firm.', 'Nein! Das lasse ich nicht zu! Hör mir zu: Du bleibst hier, und zwar sofort! Ich habe gesagt, du bleibst hier!')}),
'leon': ('Male, 16 years old, teenage boy, bright, higher, sharp tenor voice. Arrogant, loud, snobbish, self-satisfied rich kid, clearly articulated.', {
    'ruhig': ('Smug, condescending, mocking, grinning.', 'Na, schaut mal, wer da kommt. Ich bin eben der Beste hier, und das wissen auch alle. Hast du wirklich gedacht, du könntest mit mir mithalten?'),
    'laut': ('Shouting angrily at full power, battle cry, aggressive.', 'Jetzt reicht es mir aber! Niemand macht sich über mich lustig! Komm her und kämpfe! Ich werde euch alle vernichten!')}),
'mira': ('Female, 16 years old, teenage girl, clear, cool, medium-high voice, precise and self-confident, calm authority.', {
    'ruhig': ('Cool, composed, slightly ironic.', 'Das ist ja wirklich interessant. Ich habe keine Angst vor euch, und ich werde auch nicht weggehen. Ihr könnt es gerne versuchen.'),
    'laut': ('Shocked and frightened, calling out loudly, trembling voice.', 'Nein! Pass auf, hinter dir! Das kann doch nicht wahr sein! Wie hast du das gemacht? Bist du verletzt?')}),
'finn': ('Male, 14 years old, small boy with a high, thin, youthful voice, nervous, shy, kind, talks a bit too fast and stammers.', {
    'ruhig': ('Nervous, anxious, sweet.', 'Ä-Also, ich weiß nicht so genau. V-Vielleicht sollten wir lieber umkehren? Aber ich komme natürlich mit, wenn ihr geht.'),
    'laut': ('Panicking, screaming with fear, high voice cracking.', 'H-Hilfe! Da kommt etwas auf uns zu! Wir müssen hier raus! Schnell, lauft doch! Wir kommen hier nie wieder weg!')}),
'lehrer': ('Male, around 50 years old, strong, resonant baritone, pompous and self-important school teacher, rolling authority, slightly nasal.', {
    'ruhig': ('Lecturing, important, strict, addressing a class.', 'Meine Damen und Herren, ich bitte um Ruhe. Wir beginnen heute mit dem wichtigsten Teil des Schuljahres, und ich erwarte von jedem vollste Aufmerksamkeit.'),
    'laut': ('Announcing at the top of his voice, overwhelmed with excitement, shouting in an arena.', 'Das ist ja nicht zu fassen! So etwas habe ich noch nie gesehen! Meine Damen und Herren, was für ein Tag! Kommt sofort alle hierher!')}),
'system': ('Female, around 30 years old, smooth, clear, neutral alto voice of a computer system, perfectly even, factual, emotionless, polite, precise articulation, slow and steady.', {
    'ruhig': ('Emotionless, artificially calm announcement.', 'Willkommen. Die Überprüfung wurde gestartet. Alle Werte liegen im normalen Bereich. Bitte bewegen Sie sich nicht. Vorgang abgeschlossen.')}),
'monster': ('Male, gigantic monster, extremely deep, rough, gravelly, growling bass voice, enormous chest, brutal and contemptuous.', {
    'ruhig': ('Slow, menacing, scornful, powerful.', 'Ihr kleinen Würmer habt geglaubt, ihr könntet mich aufhalten. Eure Städte brennen, und eure Helden liegen vor mir im Staub.'),
    'laut': ('Roaring with rage in an extremely low-pitched, guttural, rumbling bass, furious, powerful, never high-pitched.', 'Was?! Wer hat das gesagt?! Dafür wirst du bezahlen! Niemand spricht so mit mir! Ich werde dich zermalmen!')}),
'malzar': ('Male, ancient undead king, thousands of years old, very deep, dark, sonorous bass voice, noble, dignified, solemn, slightly hoarse with age, slow.', {
    'ruhig': ('Majestic, calm, weary, solemn and reverent.', 'Viele Jahrhunderte habe ich auf diesem Thron gesessen und gewartet. Könige kamen und gingen, doch niemand hat mich jemals bezwungen.'),
    'laut': ('Horrified and furious, thundering loudly in an extremely low-pitched deep bass, chest voice, never high-pitched.', 'Nein! Das darf nicht sein! Ich bin der König dieser Hallen! Niemand kann mich besiegen! Ich werde euch alle vernichten!'),
    'zorn': ('Aufnahme 702 dieser Figur, tief und kraftvoll.', 'Unmöglich! Du besitzt nicht einmal magische Energie!'),
    'demut': ('Deeply moved, humble, reverent, solemn and sad, with trembling dignity, full voice.', 'Herr, ich habe nie aufgehört, an Euch zu glauben. Verzeiht mir, dass ich Euch nicht sofort erkannt habe. Ich stehe zu Euren Diensten.')}),
'erzaehler': ('Male, around 45 years old, warm, full, deep baritone storyteller voice, rich and velvety, calm and gripping, cinematic narrator.', {
    'ruhig': ('Calm, mysterious, captivating storytelling with natural melody.', 'Es gibt Geschichten, die man nur ein einziges Mal erzählt. Diese beginnt an einem ganz gewöhnlichen Morgen, und niemand ahnte, was kommen würde.')}),
'schueler': ('Male, 17 years old, cheeky teenage boy, slightly raspy, lively, medium voice, gossiping.', {
    'ruhig': ('Amused, mocking, lively.', 'Hey, hast du das gerade gesehen? Das gibt es doch gar nicht! Das muss ich sofort den anderen erzählen, das glaubt mir keiner!')}),
'schuelerin': ('Female, 15 years old, bright, high, bubbly teenage girl, giggling, playful.', {
    'ruhig': ('Giggling, amused, teasing.', 'Oh nein, das ist ja so peinlich! Hast du gesehen, wie der geguckt hat? Ich kann gar nicht mehr aufhören zu lachen!')}),
'unbekannt': ('Male, ancient evil being, abyssal, very deep, smooth and resonant dark bass voice, slow, satisfied, sinister smile.', {
    'ruhig': ('Slow, satisfied, sinister, full voice.', 'So lange habe ich gesucht. Durch tausend Welten und tausend Nächte. Und nun, nach all der Zeit, bist du mir ganz nah.')}),
'gott1': ('Male, ageless god, noble, calm, clear, elegant middle-deep voice, majestic, cold dignity.', {
    'ruhig': ('Divinely calm, threatening, measured.', 'Wir haben diesen Tag kommen sehen. Der Himmel vergisst nichts, und er verzeiht nichts. Ruft die anderen zusammen.')}),
'gott2': ('Female, ageless goddess, around 40, cold, low, sharp, aristocratic voice, emotionless and cruel.', {
    'ruhig': ('Ice-cold, matter-of-fact.', 'Gefühle sind eine Schwäche der Menschen. Gebt mir ein Zeichen, und ich werde es noch heute Nacht beenden.')}),
'gott3': ('Male, old god, around 70, rough, hoarse, weathered voice, gruff and worried.', {
    'ruhig': ('Gruff, uneasy, doubtful.', 'Mir gefällt das nicht. Ich habe es damals schon gesagt, und ich sage es wieder: Wir hätten vorsichtiger sein müssen.')}),
}
R = {107: 'laut', 111: 'laut', 206: 'laut', 210: 'laut', 212: 'laut', 213: 'laut', 902: 'laut', 312: 'laut', 605: 'laut', 607: 'laut', 520: 'laut', 712: 'laut', 613: 'laut', 617: 'laut',
     702: 'laut', 705: 'zorn', 708: 'zorn', 713: 'zorn', 716: 'zorn', 808: 'zorn', 809: 'ernst', 810: 'ernst',
     722: 'demut', 724: 'demut', 725: 'demut', 801: 'demut', 802: 'demut', 804: 'demut', 813: 'demut', 814: 'demut'}
# Lautschrift nur für die Sprachausgabe, drehtext.py bleibt. Reihenfolge zählt.
LAUT = [('Ranges SSS', 'Ranges Ess-Ess-Ess'), ('SS-Rang', 'Ess-Ess-Rang'), ('S-Rang', 'Ess-Rang'), ('F-Rang', 'Eff-Rang'), ('Rang F', 'Rang Eff'), ('Rang S', 'Rang Ess'), ('Dungeon', 'Dandschen'), ('Kael', 'Kah-el')]
LAUT_NR = {112: 'Offiziell?\n\n… Rang Eff.'}       # Ausnahmen für einzelne Zeilen: ganzer Text


def lautschrift(nr, t):
    if nr in LAUT_NR: return LAUT_NR[nr]
    for a, b in LAUT: t = t.replace(a, b)
    return t
