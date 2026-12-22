# 2D figures in the 3D world: animation, acting and design

Conventions: 30 fps, `t` in seconds, "f" = frames at 30 fps. "Design units" (u) = canvas units in `block/figuren2d.js` (child head radius 182, adult 160).
- **[start value]** = my own calibration suggestion, not a sourced number. Tune by eye.
- **[snippet]** = seen only in a search-result summary; the page itself was not opened.
- Local observations come from `block/figuren2d.js`, `block/figuren.js`, `block/folge-21/szene.js`, `plan_final.json` and rendered frames in `block/folge-21/frames`.

## What is really weak today, and what should be fixed first?

### Takeaway
The figures are frozen cut-outs: poses are constants inside a shot, the mouth ignores the audio, arms cannot reach a face or an object, and all skin tones collapse to near-white. The biggest gain comes from four engine changes (arm IK with a front layer, spring-driven pose tracks, a real mouth track, visible skin colour), not from more facial expressions; 33 already exist.

### Cited Findings
Observed locally (not web sources):
- **Story gesture missing.** In episode 21, line 13 ("Er legt den Finger auf den Mund"), the arm runs out of the left edge of the picture; no finger is near the mouth (frames 01680, 01710). Cause in `layout()`: the hand sits on a circle of fixed arm length around the shoulder and the angle is clamped to about −0.5…2.5 rad *outward*. There is no elbow and no target point. — [figuren2d.js, local](file:///home/user/animierte-serie/block/figuren2d.js)
- **Hands can never be in front of the face.** `zeichneFigur` draws arms (step 3) before the head (step 4). Finger to lips, facepalm, hands on cheeks, scratching the head and calling through cupped hands are all impossible. — [figuren2d.js, local](file:///home/user/animierte-serie/block/figuren2d.js)
- **No contact with props.** At "Du drückst gegen einen Panzer" (frame 01020) the boy stands with arms spread sideways and does not touch the tank. — [szene.js, local](file:///home/user/animierte-serie/block/folge-21/szene.js)
- **Frozen poses.** Frames 400–445 show the soldier in the identical thumbs-up pose for 1.5 s; only a blink and a hard face swap (grin → wink in one frame) change. Frames 470–515 show grandpa saying "Unsinn!" with an unmoving arm. In `szene.js`, of about 33 lines containing `stellen(`, only 1 occurrence each of `atmen:` and 0 of `blickX` exist, and `lauf:` appears 3 times. Breathing (`atmen`) therefore stays at 0 for almost everyone. — [szene.js, local](file:///home/user/animierte-serie/block/folge-21/szene.js)
- **Fake lip sync.** `mund(t)` is `sin(11t)+sin(7.3t) > 0.3`, so it is unrelated to words or pauses. `redet()` also swaps the *whole* expression to `reden`: brows and eyes reset and the "?" symbol pops on and off with the mouth (frames 475–535). It is used for figures while the narrator speaks as well (radio operator, lines 10–11). — [figuren.js, local](file:///home/user/animierte-serie/block/figuren.js)
- **White faces.** `spec()` mixes skin 74 % towards white. Computed: `#f0c8a0` → `#fbf2eb` (contrast against white eyes only 1.10:1) and dark `#8a5a3a` → `#e8e3e1` (1.27:1). Skin differences vanish, and at night the heads read as grey-white balls. Hands are hard-coded `#ffffff`. — [figuren2d.js, local](file:///home/user/animierte-serie/block/figuren2d.js)
- **Construction faults:** (a) no neck, so there is a visible gap between chin and collar (frames 00130, 01710); (b) the back of the head has a hard straight hair edge with a white crescent below (frames 00400, 01000, i.e. the hero's most frequent view); (c) brows partly disappear under hair or helmet; (d) grandpa's white beard on a white face on a white shirt has almost no value separation (frame 02450); (e) the torso is a stiff box with no bend.
- **Blink** is one flat line for 0.12 s at a strictly constant interval, without lid in-betweens. — [figuren2d.js, local](file:///home/user/animierte-serie/block/figuren2d.js)

### Inferences
**Priority list** (impact × ease; effort S = under an hour of code, M = half a day, L = longer; effort is my estimate)

| # | Change | Values | Effort | Fixes |
|---|---|---|---|---|
| 1 | **Arm IK with target points + front layer**: `handZielR/L: "mund" \| "kinn" \| "stirn" \| "wange" \| "huefte" \| "brust" \| [x,y] \| Vector3`; draw an arm after the head if the target is on the head | two-bone, bone = arm/2, see formula | M | finger on lips, facepalm, pushing, holding |
| 2 | **Pose tracks with springs** (`spur`) for arm, lean, head, gaze, squash instead of constants | body 1.5–2 Hz ζ .8; head 3 Hz ζ .6; hands 4 Hz ζ .45 | M | frozen look, popping |
| 3 | **Mouth track from word times + loudness**, mouth separate from expression | 7 shapes, 2–3 f early, min 2 f | M | fake lip sync |
| 4 | **Skin colour**: mix factor .74 → .15–.25, same tone for hands/ears/neck | dark tones ≤ .1 | S | white balls |
| 5 | **Always-on life layer** inside `pose2d`, so no scene can forget it | breathing, sway, blink, darts | S | dead bystanders |
| 6 | **Face transition**: anticipation squash + blink over the swap | 2 f down, swap, 6 f settle | S | hard face pops |
| 7 | **Neck + rounded hair at the back + ears + brows above hair** | neck 34–40 u wide | S | floating head, white crescent |
| 8 | **Torso bend (line of action)** | bend ±25–60 u | M | stiff box |
| 9 | **Accent nod + brow + hand on stressed word** | 3 f in, 3 f hold, 3 f out | S | speaker looks inert |
| 10 | **Gaze targets** `blickZu(figure/object)` and reaction delays | eyes 0, head +2–3 f, body +4–6 f; reaction +6–12 f | S–M | figures ignore each other |
| 11 | **Secondary motion** of hair, scarf, headphones, hood cords, dress | lag 2–4 f, ζ .35 | M | rigid accessories |
| 12 | **Smear / speed lines** on moves shorter than 4 f | 1–2 f only | S | weak action beats |

Do 1–5 first; they repair every shot without touching the scenes much. The table's order is a judgement, not a measured ranking.

### Gaps
- No A/B data exists on which of these changes raises retention for this channel. Test one episode with #1–#5 against the current look before attributing any gain.

## Which animation principles matter most in limited / cut-out animation, and with what timing and formulas?

### Takeaway
Timing and secondary offsets do the work when drawings are few: anticipate, move fast, overshoot, settle, then keep a tiny movement in the hold. Closed-form springs deliver overshoot and settling as a pure function of `t`; their step responses can be summed, so any frame can be rendered in any order.

### Cited Findings
- Closed-form under-damped spring: `x(t) = e^(−ωζt)·(x0·cos(αt) + ((v0+ωζx0)/α)·sin(αt))`, `α = ω√(1−ζ²)`; critically damped: `((v0+x0ω)t + x0)·e^(−ωt)`, with x relative to the rest position. — [Juckett, Damped Springs](https://www.ryanjuckett.com/damped-springs/)
- Normal blink: 2 f closing, 1 f closed, 3 f opening. Fast (anxious, angry): 2 + 0 + 3. Long (change of thought, long head move): 3 + 2 + 4. — [Bloop Animation](https://www.bloopanimation.com/blinking-animation/) (the page states frames, not the frame rate; probably 24 fps, so 30 fps differs little)
- Another instructor gives 3–5 f down, short hold, 2–4 f open, with the upper lid doing most of the work [snippet]. — [Animation Mentor](https://www.animationmentor.com/blog/tutorial-animate-blinks-eye-movement/); sources differ on which half is slower.
- Eye darts take about 3 f; a gaze change to a new point 3–4 f. Left–right darts read as watching someone's face, up–down as sizing up or fear, a triangle as exploring a room. A fast head turn almost always triggers a blink; blinks also mark a change of thought. — [Bloop Animation](https://www.bloopanimation.com/blinking-animation/)
- Mean blink rates in 150 healthy adults: 17/min at rest, 26/min in conversation, 4.5/min while reading [snippet of abstract]. — [Bentivoglio et al. 1997](https://pubmed.ncbi.nlm.nih.gov/9399231/)
- Eye movement differs between talking and listening, which is why the "Eyes Alive" model uses separate statistics for the two modes [snippet]. — [Lee, Badler & Badler 2002](https://repository.upenn.edu/hms/51)
- Moving hold: AnimSchool describes it as the subtle build-up of energy before a big motion [snippet]. — [AnimSchool blog](https://blog.animschool.edu/tag/line-of-action/)
- Scientific support is thin. A 2018 review of animation in human-robot interaction notes that the classic principles were not scientifically verified despite their commercial success [snippet]. — [arXiv 1812.06784](https://arxiv.org/pdf/1812.06784)
- In a game experiment, cartoon physics did *not* demonstrably direct attention, although the cartoon version appears to have been chosen as more appealing [snippet, appeal sentence truncated]. — [Garcia, Dingliana & O'Sullivan 2008](https://gv2.scss.tcd.ie/cosulliv/Pubs/APGV08Garcia.pdf)

### Inferences
**Core functions** (I ran these in Node; the overshoot figures below are computed)
```js
// Step response 0→1, closed form. f = Hz, z = damping
const feder = (t, f = 3, z = .6) => { if (t <= 0) return 0; const w = 2*Math.PI*f, a = w*Math.sqrt(1 - z*z);
  return 1 - Math.exp(-z*w*t) * (Math.cos(a*t) + z*w/a*Math.sin(a*t)); };          // requires z < 1
// Pose track: keys [time, value, f?, z?]. With one f/z per track the sum is an exact spring that keeps its velocity across keys.
const spur = (t, k, f = 3, z = .6) => { let x = k[0][1];
  for (let i = 1; i < k.length; i++) x += (k[i][1]-k[i-1][1]) * feder(t-k[i][0], k[i][2] ?? f, k[i][3] ?? z); return x; };
// Accent: in, hold, out
const glatt = x => { x = Math.min(1, Math.max(0, x)); return x*x*(3-2*x); };
const puls = (t, t0, an=.1, halt=.1, ab=.1) => glatt((t-t0)/an) * (1 - glatt((t-t0-an-halt)/ab));
```
| Use | f (Hz) | ζ | Overshoot | Peak | Settled to 2 % |
|---|---|---|---|---|---|
| Body lean, weight | 1.5 | .8 | 1.5 % | 17 f | 12 f |
| Head | 3 | .6 | 9.5 % | 6 f | 10 f |
| Hand / arm | 4 | .45 | 20 % | 4 f | 10 f |
| Crisp prop or UI move | 5 | .75 | 3 % | 5 f | 6 f |
| Squash after impact, symbols | 6 | .5 | 16 % | 3 f | 6 f |

**Recipe for one gesture starting at t0** [start values]
- Anticipation: opposite direction, 10–20 % of the travel, 3–5 f (big jump/run 6–10 f). In `spur`: `[t0-.13, −.15*Δ], [t0, Δ]`.
- Action: 3–6 f. Settle: 6–10 f. Read hold: at least 12–15 f, longer for the key pose.
- Offsets: eyes 0 → head +2–3 f → torso +4–6 f → arm +5–7 f → hand +7–9 f → hair/accessories +9–12 f. For a *reach* use the hand as leader. Never start both arms on the same frame: +2–4 f and 5–15 % different amplitude.
- **Reverse the order for a shock**: everything hits within 2 f, then hair and hands lag.

**Life layer** (add in `pose2d`; `s = seed`) [start values]
- Breathing: `b = sin(2π(0.25t + s))` (0.25 Hz calm, 0.5 Hz scared or after running). Torso scaleY `1 + .012b`, shoulders −3b u, head −4b u delayed by 0.15 s.
- Weight shift: `kipp += .015*sin(2π·.11t+s) + .008*sin(2π·.19t+2.3s)`; two non-multiple frequencies avoid a visible loop.
- Hold drift: exaggerate the held pose by 2–4 % over its whole duration instead of stopping.
- Do not add per-frame noise: it reads as flicker, which the project forbids.

**Blink with lids** (stateless, tested: 23 blinks/min, no fixed rhythm)
```js
const h = n => { const s = Math.sin(n*127.1+311.7)*43758.5453; return s - Math.floor(s); };
const lidAt = d => d<0||d>=.2 ? 0 : d<.0667 ? d/.0667 : d<.1 ? 1 : 1-(d-.1)/.1;      // 2 f closing, 1 closed, 3 opening
const lid = (t, seed, T=3) => { const n = Math.floor(t/T); let m = 0;                 // T: 3 talking, 3.5–4 idle, 6+ staring
  for (let k=n-1;k<=n;k++){ const b=(k+.15+.7*h(k+seed*17))*T; m=Math.max(m,lidAt(t-b));
    if (h(k*3+seed*5)<.15) m=Math.max(m,lidAt(t-b-.3)); } return m; };                // 15 % double blinks
```
Draw the lid as a skin-coloured shape clipped to the eye, lower edge at `−ry + 2·ry·lid`; pull the brow down 3–5 u with it. Add forced blinks at expression changes and head turns over ~40°, and none in the first ~0.5 s of a close-up.

**Eye darts:** same slot scheme with `T = 0.9–1.6 s`, a target of ±.15–.35 in `blickX`, moved in 2–3 f and held. Talking or thinking: more and larger; frightened stare: none, pupils small.

**Squash and stretch, area-preserving:** `sy = 1+q; sx = 1/sy`, set on `mesh.scale`. The mesh origin is at the feet, so no canvas redraw is needed and `handPos` stays right because it uses `localToWorld`. q: talking accent ±.02, surprise −.06 → +.08, jump take-off +.12, landing −.15. Cap at ±.2; the thick outline scales too.

**Jump:** crouch 5 f (q −.12) → airtime `T`: `y = 4H·u(1−u)`, `u = t/T`, q +.1 at take-off fading to 0 at the top → landing q −.15 for 2 f → `feder(6 Hz, .5)`. T ≈ .4–.5 s.

**Take (surprise), 20–25 f total:** see it, 3 f still → 4 f squash (head down 25 u, eyes shut) → 2 f stretch (head up 35 u, eyes 125 %, brows +30, hands up) → settle 8 f → hold, tremble only ±2 u.

**Smear:** if a hand travels more than ~120 u in one frame, draw 2–3 ghost arms at `t−1/90`, `t−2/90` with alpha .35/.18, or a tapered band. Since every pose is a function of `t`, ghosts are just additional calls.

**Walk:** the current cycle has bob and stride. Add torso counter-lean, head lag 2 f, and a contact squash. Typical starting tempo: 12–16 f per step calm, 8–10 f quick, 5–7 f run; tie `phase` to distance travelled so that feet do not slide.

**Performance:** continuous life motion changes the cache key, so every visible figure is redrawn each frame (currently redraws happen only when the pose changes). Quantise background figures to 15 fps (`Math.floor(t*15)/15`) and rounded pose values; keep hero and speaker at 30 fps. Use `mesh` transforms for sway/squash where possible, because the sticker filter (5 drop shadows) runs on each redraw.

### Gaps
- Published, verifiable frame counts for anticipation, offsets, moving holds and walks (Richard Williams, Thomas/Johnston) could not be opened. Values without a link are [start values].
- The Eyes Alive interval and amplitude tables were not accessible (HTTP 403).

## How should lip sync be derived from word timings or audio for German and English?

### Takeaway
Seven mouth shapes, a grapheme rule list and the existing word times are enough. Closing the lips on M/B/P and being slightly early matter more than more shapes. Loudness should scale the opening and force a closed mouth in pauses.

### Cited Findings
- Rhubarb's minimum is 6 shapes: A closed (P,B,M), B slightly open with clenched teeth (most consonants, EE), C open (EH/AE), D wide open (AA), E slightly rounded (AO/ER), F puckered (UW/OW/W). Optional: G teeth on lip (F,V), H tongue (long L), X rest. C must work as the in-between from A/B to D, and E between C/D and F. — [Rhubarb Lip Sync](https://github.com/DanielSWolf/rhubarb-lip-sync)
- Rhubarb's default recogniser is English only; the language-independent "phonetic" one is for other languages and is usually less precise. — [Rhubarb Lip Sync](https://github.com/DanielSWolf/rhubarb-lip-sync)
- Adobe Character Animator uses 11 audio visemes (Ah, D, Ee, F, O, M, Oh, R, S, Uh, W-Oo) plus Neutral and optional silent Smile and Surprised. — [Adobe](https://www.adobe.com/learn/adobe-character-animator/web/lip-sync-mouth-shapes)
- JALI's four hard constraints: M/B/P must close the lips; F/V must bring lower lip to upper teeth; sibilants narrow the jaw greatly; non-nasals must open the lips at some point. Its habits: merge duplicate visemes; lip-rounded shapes (U, O, W, SCH, CH) start early and end late; tongue-only sounds (L N T D G K NG) do not change the lips. — [Edwards et al. 2016, JALI](https://dgp.toronto.edu/~elf/JALISIG16.pdf)
- JALI timing: onset generally 120 ms before the viseme's apex, apex coincides with the sound's beginning, sustained until 75 % of the phoneme, then 120 ms decay; 150 ms on both sides for lip protrusion. Lexically stressed vowels are articulated more strongly (example: power 10 rather than 7). — [JALI](https://dgp.toronto.edu/~elf/JALISIG16.pdf)
- Detectability of AV offset: about 45 ms if sound leads, 125 ms if sound lags; acceptability +90/−185 ms. So a mouth that is early is noticed far less than one that is late. — [ITU-R BT.1359-1](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1359-1-199811-I!!PDF-E.pdf)
- Animator advice: open 1–2 f before the sound is heard [snippet; the page would not load as an article]. — [Pluralsight](https://pluralsight.com/blog/film-games/proven-tips-animating-believable-lip-sync)
- Simple styles can manage with 5–6 shapes; hold vowels, snap consonants, return to rest between phrases [snippet, low-authority source]. — [Frameo](https://frameo.ai/en/learn/animation-mouth-chart)

### Inferences
- **Global lead: 2 f (67 ms); 3 f for M/B/P/F after a pause and for rounded shapes.** That stays inside the 125 ms window.
- **Seven shapes + rest**, drawn at mouth centre `my = 84` (w × h in u) [start values]: `M` closed line 44 wide, slightly pressed; `B` 48×14 with teeth strip; `C` 46×26 with tongue; `A` 52×46 with teeth and tongue; `O` 32×36 round; `U` 18×20 pucker; `F` 40×12 with upper teeth on lip; `X` = the mouth of the current emotion.
- **Tint by emotion**: raise the corners ±8 u and widen ±15 % rather than replacing the face: happy = wide and corners up, angry = teeth visible, scared = wavy. Eyes and brows must stay from `ges`. This removes the present reset to `reden`.

Tested grapheme mapping (order matters, longest first):
```js
const V=[["tsch","E"],["sch","E"],["sh","E"],["ch","B"],["qu","U"],["ph","F"],["pf","F"],["th","L"],["ee","B"],["oo","U"],["ou","O"],["ow","O"],
 ["ie","B"],["ei","A"],["ai","A"],["au","A"],["eu","O"],["äu","O"],["m","M"],["b","M"],["p","M"],["f","F"],["v","F"],["w","W"],["a","A"],["ä","C"],
 ["e","C"],["i","B"],["y","B"],["o","O"],["ö","O"],["u","U"],["ü","U"],["l","L"]];           // everything else → B
const G={A:1.6,O:1.5,U:1.4,C:1.1,B:1,E:1,F:.8,M:.8,L:.7};                                    // relative durations
// W: German → F, English → U.   Draw E (sch/sh) as U with teeth, L as C with the tongue up.
```
  - "Panzer" → M A B C B; "Opa" → O M A; "mouth" → M O L.
  - German: `w` is /v/ (teeth on lip), English `w` is a pucker; `ü/ö` need rounding; German "v" is usually /f/, same shape either way. In English, drop a final silent "e", and treat "ea" as B and "igh" as A. English spelling is less regular, so expect more errors there.
  - Spread shapes over `[start, end]` in proportion to `G`, merge duplicates, cap the count at `duration / .067`, and drop the lightest first but **never M/B/P/F**.
- In `plan_final.json` of episode 21 the 195 words have a median duration of .30 s; 2 are shorter than 67 ms ("Du" lasts 20 ms), so let a too-short word borrow up to 120 ms from the following gap.
- **Digits** ("1944") have no graphemes: use the spoken words, or fall back to the pattern C-A-B plus loudness.
- **Loudness**: precompute the RMS per frame from the final voice file into JSON (window 40 ms, normalised to the line's 95th percentile). This is a lookup, so it remains deterministic, and it only *reads* the voice (allowed by the "never edit the voice" rule). Opening = `shape.h * (.55 + .55*rms^.6)`; if `rms < .08` for over 3 f → rest shape.
- **Interpolate** width/height/corner between shapes over 2 f rather than swapping pictures: `mix(prev, cur, glatt((t−t_i)/.067))`. Snap closed on M.
- **Only the figure that is actually speaking moves its mouth** (lines beginning `opa:` etc.). When the narrator reports a character's words ("Ein Soldat grinst dich an: Wir …"), the quoted part may be mouthed by that figure. All others react silently.
- Cheap first step (S): replace `mund(t)` by "is t inside a word (−.067 s)? then alternate shapes from the letters, else closed".

### Gaps
- No German-specific viseme study was opened; the German mapping follows from the shape definitions plus general phonetics and should be checked on 2–3 lines.
- No study found that tells how many shapes viewers of a cartoon this simple can distinguish.

## How do acting and staging communicate emotion?

### Takeaway
One clear pose per thought, with the eyes on the object of interest, the head nod on the stressed word, and the listener reacting a few frames later. Figures should face each other or the prop at three-quarter angle and look into the lens only for deliberate direct address.

### Cited Findings
- On an animated talking head, a combined head and eyebrow movement (300 ms: 100 in, 100 hold, 100 out) is a strong cue for word prominence when it is synchronised with the stressed vowel. Tolerance is around 100 ms, and head movement beats eyebrow movement in conflict. Badly synchronised brows were perceived by some as irony. — [House, Beskow & Granström 2001](https://www.isca-archive.org/eurospeech_2001/house01_eurospeech.pdf)
- A talker's head motion explained on average over 63 % of the variance in voice pitch, and natural head motion improved understanding of speech in noise. — [Munhall et al. 2004](https://www.queensu.ca/psychology/sites/psycwww/files/uploaded_files/Faculty/Kevin%20Munhall/Munhall_Psyc_Sci.pdf)
- Gestures lead words: preparation about 814 ms and stroke about 370 ms before the related word in one study [snippet; timing depended on word familiarity; the summary did not state unambiguously which listed paper it came from, so check before quoting]. — [eScholarship paper](https://escholarship.org/content/qt7w349725/qt7w349725.pdf); beat-gesture peaks align with accented syllables [snippet]. — [PMC6137092](https://pmc.ncbi.nlm.nih.gov/articles/PMC6137092)
- For animated teaching agents, pointing gestures alone raised fixations on relevant elements and retention, whereas gaze direction alone did not [snippet]. — [Learning and Instruction experiment, 2023](https://eld.bl.uk/catalog/100175079339_0x000001)
- Line of action runs through the whole body and unifies the pose; a silhouette on its own should already be readable [snippet]. — [Animation Mentor](https://animationmentor.com/blog/solid-drawing-the-12-basic-principles-of-animation)

### Inferences
**Accent function**: with `tb` = start of the stressed word (its first vowel is roughly +.05 s), `a = puls(t, tb−.03, .1, .1, .1)`: head down 10–14 u and `kopfNeig + .06a`, brows +10a (question/surprise) or −8a (anger), hand beat 25–40 u. Limit to 1–2 accents per sentence, preferably the noun or number already used in `wz()`.

**Pictorial gestures** (points, "big", "lift") start .35–.5 s before the word, peak on it, and hold ≥ .4 s. The hand must still be there when the caption word appears.

**Reaction chain**: event → 3–6 f nothing → eyes → head → expression → body. Listeners react 6–12 f after the speaker's accent; several people at staggered 3–5 f delays with *different* reactions. A reaction shot needs about .8–1.2 s; cut on the start of the reaction, not after it [start values].

**Body per emotion** (extends `GES`, so an expression also sets the body) [start values: `biege` in u, shoulders in u, down positive]

| Emotion | Torso bend / lean | Shoulders, head | Arms | Tempo |
|---|---|---|---|---|
| Joy | arched back, chest out +25 | head up −10 | wide and high, asymmetrical | springy, 4 Hz |
| Pride | arched back +35 | chin up, eyes half shut | one hand on hip, one thumb to chest | slow, long hold |
| Fear | hunched −40, lean away | shoulders up −18, head down | hands before chest or mouth | trembling ±2 u at 7 Hz, sparing |
| Shock | straight stretch | head back 25 | fingers spread, elbows bent | 2 f |
| Anger | lean *towards* the target .15 | head forward, shoulders up | fists, elbows out | hard, ζ .8 |
| Sadness | hunched −50 | head −20 u lower, shoulders +20 | hanging, no gestures | slow 1 Hz |
| Doubt | weight on one leg | head tilt .12 | hand at chin, other arm supporting | slow |
| Sneaking | deep crouch −60 | head forward, looking back | hands in front, "paws" | 18–20 f per step |

**Arm IK** (tested; `b = ±1` selects the elbow side; bones equal):
```js
const ik=(sx,sy,zx,zy,L,b)=>{const l=L/2;let dx=zx-sx,dy=zy-sy,d=Math.hypot(dx,dy)||1e-4;const dd=Math.min(d,L*.999);dx/=d;dy/=d;
  const h=Math.sqrt(Math.max(0,l*l-dd*dd/4));return{e:[sx+dx*dd/2-dy*h*b,sy+dy*dd/2+dx*h*b],h:[sx+dx*dd,sy+dy*dd]};};
```
  - Draw with a quadratic through the elbow (control point = `2e − (s+h)/2`) for the present soft look, or with a round line join for a clear elbow. Blend the hand target with `spur`, not the angles, so that the hand travels in an arc: add `bogen*4u(1−u)` perpendicular to the path.
  - Targets relative to head centre (u, head scale k): mouth (0, +84), chin (±40, +150), forehead (0, −70), cheek (±95, +50), ear (±175, 0).
  - World target: project the prop point into the billboard plane via `mesh.worldToLocal`, divide by U and flip y. If it is out of reach, move the *figure* closer rather than stretching the arm more than 10 %.
  - **Finger to lips:** hand at (0, +95), finger vertical, small pucker, eyes on the listener, brows raised, head lean 6°.
  - **Pushing:** profile (`seite: ±1`), both hands on the same x side at chest height, body lean .3, rear leg extended, feet slipping 5–8 u; the counter-force of the prop appears 1–2 f after contact.

**Prop rules:** contact is the point where the action is told, so hand and object must touch in the still image; attach the prop to the hand after the grip (object = `handPos`), eyes go to the object 4–6 f before the hand; heavy = anticipation 8–12 f, slow, body leans against it; light = 3 f and overshoot. In the "lifting a tank" joke this contrast *is* the joke: the soldiers should act strained, or conspicuously effortless.

**Blocking for 9:16:** two figures at three-quarter angle, `seite` ±.4–.7, looking at each other's eyes; heads at different heights; hands and faces must not sit under captions (in frames 00400 and 02450 text covers hands and torso). Over-the-shoulder: the hero's head should occupy at most about 25–30 % of the picture area; in frame 00400 it blocks the lower centre. Give the hero more shots from the front: a viewer cannot feel along with the back of a head.

**Automated check:** render the figure as a black silhouette; if the gesture cannot be recognised, move the hand outside the torso/head outline. Also check in stills for each verb in the text: "is this action visibly happening?" Line 13 would have failed.

### Gaps
- Numeric rules for reaction delay and reaction-shot length were not found in an openable source; the values above are starting points.
- The House et al. experiment was small and Swedish; German and English stress behaviour is likely similar but was not tested there.

## What makes the character design appealing, and should faces stay white?

### Takeaway
Clearly coloured skin with matching hands is the cheapest visible upgrade. Research supports attention to colour/material for appeal, but there is no direct test of white versus coloured cartoon faces. Keep the big round head and outline; add value contrast, a neck and one unmistakable feature per person.

### Cited Findings
- For computer-generated faces, material (especially the albedo/colour texture) is the key component for appeal; shape dominates realism and expression intensity. Realism is a bad predictor of appeal. Perceived expression intensity falls as shape becomes more realistic. — [Zell et al. 2015](https://cg.cs.tu-dortmund.de/publications/2015-stylize.pdf) (rendered 3D faces, not flat drawings)
- Lighting: lighter shadows reduced eeriness, while a brighter key light increased appeal for realistic-looking characters [secondary description, snippet]. — [survey, arXiv 2110.04083](https://arxiv.org/pdf/2110.04083)
- Adding faces and pleasant colours to teaching graphics has small-to-moderate positive effects: retention d+ = .39, comprehension .32, transfer .33, intrinsic motivation .26 (33 samples, N = 2,924) [snippet of abstract]. — [Brom et al. 2018](https://www.aminer.org/pub/5c757dc4f56def9798b1e178/how-effective-is-emotional-design-a-meta-analysis-on-facial-anthropomorphisms-and). This is about learning material, not entertainment.
- Exaggeration: an experiment with a photorealistic talking cat concluded that omitting exaggeration may lower appeal and believability [snippet]. — [Springer 2020](https://link.springer.com/chapter/10.1007/978-3-030-53294-9_7)
- General trade advice on simple characters: big heads and large eyes seem approachable; simple circular eyes and few mouth details suffice; thick simple line work has a strong effect [snippets, opinion]. — [Medium](https://medium.com/@watsonwelch/why-do-we-like-characters-who-are-cartoons-babylike-or-animals-99b5fa8f36b0), [School of Motion](https://students.schoolofmotion.com/blog/how-to-draw-caricatures-for-motion-design)

### Inferences
**Skin mix** (`spec().kopf`, computed with the same linear mixing THREE uses; contrast is face against white eyeball)

| Skin | now .74 | .35 | **.15** |
|---|---|---|---|
| ich `#f0c8a0` | `#fbf2eb` 1.10 | `#f5ddc8` 1.30 | `#f2d1b3` 1.44 |
| Mama `#e8b890` | `#f9efe9` 1.13 | `#f0d4c1` 1.40 | `#ecc5a7` 1.60 |
| Papa `#d89a6a` | `#f6eae4` 1.18 | `#e7c5b2` 1.61 | `#deae8e` 1.98 |
| dark `#8a5a3a` | `#e8e3e1` 1.27 | `#beada5` 2.17 | `#a38677` 3.38 |

- Use .15 (family) and 0–.1 for dark tones, and the same colour for hands, ears, neck and legs under shorts. **Caveat:** the owner approved the white-headed test figure, so show a before/after sheet first. A mid option is .35.
- With coloured skin, white eyeballs, teeth and grandpa's beard pop without more lines. Blush alpha .32 → .22; use a darker skin shade (`dunkel(haut,.72)`) for nose, ear and lid lines, black only for the outer contour and features.
- **Shading:** keep one two-tone system. Replace the radial greying at the head edge (which looks dirty) with a skin-tinted shadow: crescent on the lower/away side, `dunkel(haut,.86)`, plus a chin shadow on neck/shirt and hair shadow on the forehead (6–10 u). At night add a 5–7 u rim in moonlight colour and clamp the face brightness to stay the brightest neutral area.
- **Line hierarchy:** outer contour 10–11 u, inner forms 6–7 u, details 4 u. Thin black limbs vanish against dark hedges (frames 01560, 01000): draw sleeves/trousers in clothing colour with an outline (as adult legs already are), arm width 26–30 u, and bare forearms in skin colour.
- **Back of the head:** hair down to about .75 of the head radius below centre with a zig-zag neckline, ears at the sides, skin-coloured nape instead of a straight cut to white. Give `ich` a mark that is recognisable from behind (hood, headphones, tuft), as he is seen from behind so often.
- **Neck:** rounded rectangle 36 u (child) or 44 u (adult) wide, from collar to 20 u inside the head, drawn before the head; it bends between torso and head rotation.
- **Identity:** 3 fixed features each (silhouette, colour, accessory). Test at 80 px height and in black: every family member must be distinguishable. Keep one accent colour in historical costume as well (e.g. ich = orange scarf or cap); in episode 21 the hero and grandpa both wear brown over white and look alike.
- **Figure versus background:** separate through value and saturation; costume colours should not equal the set's green/brown/grey. The olive soldiers in front of an olive tank blend into each other: lighter uniform or a rim.
- **Brows:** draw them *over* hair and helmet and 12 u thick; they carry most of the emotion in such a simple face.
- **Head turn:** move features by layer when `seite` changes: nose/mouth 1.15×, eyes 1.0×, ears −.6×, hair at the back −.3× of the shift; far eye 20–25 % narrower (partly exists). It gives a round impression without 3D.

**General traits of popular simple story animation** (my general knowledge, not sourced): round head of 30–45 % of body height, dots or simple ovals for eyes, very mobile brows, one constant outfit, many quick pose changes instead of smooth motion, strong expression in the first second, expression changes on the cut. Use as a principle only; do not reproduce any creator's figures.

### Gaps
- No study found that compares white with skin-coloured cartoon faces for retention or liking. The recommendation rests on contrast figures, identity and craft judgement.
- No reliable analysis of how popular story channels draw their characters was found.

## What does research say about faces, gaze, motion, attention and parasocial engagement in short or animated video?

### Takeaway
Faces, speech and motion steer the eyes; direct gaze into the camera supports a feeling of contact, while gazing at another character supports identification. Direct evidence for short vertical cartoons is lacking, so treat this as guidance rather than a promised retention gain.

### Cited Findings
- Watching 4-s clips of an animated film, attention to faces rose clearly with age from 3 months to adults (F(3,52) = 46.61, p < .0001). Blurring did not change adults' face-looking. — [Frank, Vul & Johnson 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2663531/) (n = 12–16 per group; no mean percentages in the text)
- Style of character changed the share of video time spent on the face; the robot drew the least [snippet]. — [CMU, Journal of Vision 2012](https://ri.cmu.edu/?p=122486)
- Media character looking at the audience: more parasocial interaction but not more identification; looking at a partner: more identification but not more parasocial interaction [snippet]. — [Psychology of Popular Media, supplement](https://supp.apa.org:443/psycarticles/supplemental/ppm0000511/ppm0000511.pdf)
- Computer-generated faces: happy and angry expressions seemed most authentic with direct eye contact [snippet]. — [PsyPost on Haile et al.](https://www.psypost.org/how-eye-contact-shapes-the-believability-of-computer-generated-faces/)
- Eye contact plus repeated looks at the same object independently and additively increased the impression of communicative intent [snippet]. — [Scientific Reports 2025](https://eprints.whiterose.ac.uk/id/eprint/236135/1/s41598-025-22810-9.pdf)
- On-screen agents can also distract from other visual content [snippet]. — [Frontiers in Psychology 2025](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2025.1635465/pdf)

### Inferences
- **Hero ("du")**: brief look into the lens (.4–.8 s) for hook, disbelief and punchline; otherwise look at the partner/object. Constant staring into the camera weakens both effects.
- **"Look – object – look"**: figure looks at viewer (10 f), at the object (12 f), back to the viewer (10 f). Eyes move first, then the object enters or the cut follows.
- **One mover at a time:** if the information is a prop, reduce the figure to breathing and pointing; if it is a face, stop the background gestures. Background figures get amplitude ≤ 40 % of the hero.
- First second: a face with a readable extreme expression *and* a movement that is already in progress (start `spur` keys at t = −.1 so that frame 0 is mid-action).
- Close-up on every emotional turn: the head should occupy about 35–45 % of the picture width in 9:16 [start value].

### Gaps
- No experiment on stylised cartoon characters in short vertical video with retention as the outcome was found.
- A search summary mentioned that removing the audio reduces fixations on faces (Võ, Smith, Mital & Henderson 2012), but I could not tie it to an opened page, so it is not listed as a finding.
- Several papers were available only as search summaries (marked). Do not present their numbers as verified without opening them.
