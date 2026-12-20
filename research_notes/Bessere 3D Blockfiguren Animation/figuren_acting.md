# Character performance for rigid block figures (Roblox-like, 2D face textures) – procedural techniques

Context: custom three.js engine, characters = rigid boxes (head, torso, arms, legs) + swappable 2D face textures, rendered at 30 fps. Frame counts below come from 24-fps sources; multiply by ~1.25 for 30 fps (e.g. 4 frames @24 ≈ 5 frames @30 ≈ 0.17 s).

## 1. Animation principles that matter most for rigid block characters (anticipation, overshoot, squash & stretch, arcs, holds, secondary motion, easing)

### Takeaway
The most common reason simple Roblox-style animation looks stiff is linear interpolation and too few, too evenly spaced keys; the biggest cheap wins are non-linear easing, overshoot-and-settle (springs), anticipation before every big action, and never letting a character freeze completely (moving holds). All of these can be expressed procedurally as easing curves, damped springs and per-part time offsets.

### Cited Findings
- Roblox DevForum posters identify linear motion as the shared flaw of stiff animations ("They're all linear … removes a lot of opportunity to make your animations 1,000,000% better"); using the curve editor/easing makes animations smoother; the default Roblox animator lacks many easing styles — [Roblox DevForum search summary: Tips on smooth animation](https://devforum.roblox.com/t/tips-on-smooth-animation/1025384); [How to devs get their animations spot on?](https://devforum.roblox.com/t/how-to-devs-get-their-animations-spot-on/491908)
- Community advice also: add more keyframes, add a pause at the key moment of an action to make it more believable, study reference, learn the 12 principles — [DevForum: How do I make these animations look better](https://devforum.roblox.com/t/how-do-i-make-these-animations-look-better/3168384); [Jespone's guide to animations](https://devforum.roblox.com/t/jespones-guide-to-animations/225752)
- Holds in Roblox animation: duplicate a keyframe right next to the original to keep a limb still; for loops copy the first keyframe to the end so parts don't jolt; run a loop ~30 s and look for intersecting parts or sudden shifts — [DevForum: Tips for new/intermediate animators](https://devforum.roblox.com/t/tips-for-newintermediate-animators/224230)
- An idle loop must not let the viewer figure out where it loops; Roblox's built-in looping does not blend last→first keyframe optimally — [DevForum search summary (making animations feel more natural)](https://devforum.roblox.com/t/making-animations-feel-more-natural-and-human/2736367)
- Damped springs for "instant game feel": state = position + velocity, parameters frequency (strength/reactivity) and damping (1 = no overshoot, 0 = bounces forever); example values damping 0.75, frequency 5; a spring's velocity/lag can drive secondary effects (rotation, squash & stretch); squash can apply the Y delta inversely to X and Z (volume preservation); a "nudge" to velocity triggers a bounce without changing the rest position — [Game Developer: Instant game feel – springs explained](https://www.gamedeveloper.com/game-platforms/instant-game-feel---springs-explained)
- Springs give organic overshoot-and-settle that fixed easing curves can't fully replicate; cubic-bezier with y > 1 is a cheaper overshoot approximation — [Josh Comeau: friendly introduction to spring physics](https://joshwcomeau.com/animation/a-friendly-introduction-to-spring-physics/); [Animation curve overshoot](https://skill-wiki.github.io/atom/frontend-design/fact-animation-curve-overshoot)
- A published timing-curve model with three parameters (anticipation, midpoint, bounces) derived from Newton's second law reproduces inertia, anticipation and overshoot in one curve — [JCGT 2022 paper](https://jcgt.org/published/0011/03/02/paper.pdf)
- Moving hold: a character reaching the end of an action should not stay completely still (looks frozen/broken); keep it alive with breathing, blinking, weight shifts, an "overshoot hold" (zip past the destination then recover) or a long slow ease into the pose; Shawn Kelly: moving too much feels floaty "CG", freezing is "instant death"; "as long as the eyes are alive you can darn near freeze the body" — [Animation Mentor: Why all animators need to master the moving hold](https://animationmentor.com/blog/why-all-animators-need-to-master-the-moving-hold) (via search snippet; page returned 403); [Blender 2.5 Character Animation Cookbook: Hold, but not still](https://www.oreilly.com/library/view/blender-25-character/9781849513203/ch09s03.html)
- Heavier/larger characters get longer holds than small fast ones; test hold length by playback ("does it read better with 4 more frames?") — [Animation Mentor (search snippet)](https://www.animationmentor.com/?p=39145)

### Inferences
- Procedural toolkit to implement: (a) global easing library (easeInOutCubic for normal moves, easeOutBack/overshoot for arrivals, easeIn for anticipation dips); (b) one damped spring per bone rotation (head, torso, each arm) that chases a target pose → free overshoot + settle; (c) "follow-through by delay": children (arms, head) follow torso target with 2–4 frame lag (spring with lower frequency) = overlapping action without hand keys.
- Squash & stretch on rigid boxes: scale the whole torso/head box non-uniformly for a few frames (e.g. y 0.9 / xz 1.05 on landing, y 1.08 / xz 0.96 on jump-off), keep volume ≈ constant; or scale the whole character group. Keep it subtle (≤10 %) to respect the "realistic, nothing intersects" rule in CLAUDE.md.
- Anticipation rule: every big action (jump, run start, point, throw, turn toward something) gets a small opposite move first (crouch 4–6 frames @30, lean back before running, arm pull-back before pointing).
- Arcs: interpolate hand/head positions on arcs (rotate around joints rather than translating), and add a small vertical bob on head turns (head dips ~2–4° mid-turn) so turns don't look like a turntable.
- Never fully static: add a global "alive" layer to every character: breathing (torso scale-y 1.0↔1.015, period 3–4 s), slow sway (±1°), periodic blink, occasional weight shift.

### Gaps
- No source gave tested spring constants specifically for character limbs; values must be tuned by eye.
- No Roblox-story-channel (e.g. specific YouTube creators) published a written workflow I could find; DevForum advice is informal community advice.

## 2. Posing: line of action, silhouette, asymmetry, weight shift, contrapposto, thumbnail-able poses

### Takeaway
A pose reads when it has a clear line of action, a readable silhouette (limbs away from the body), asymmetry, and contrapposto (hips and shoulders counter-tilted, weight on one leg). For block figures this translates into small rotation offsets on torso/hips/head and arms held away from the torso.

### Cited Findings
- Line of action = a curve that gives a pose movement/fluidity; the upper torso should follow it; exaggerate it; for strong actions align it with the force direction and elongate it — [AnimSchool blog: line of action](https://blog.animschool.edu/tag/line-of-action/); [UW CSE458 posing notes](https://courses.cs.washington.edu/courses/cse458/10au/content/projects_458/project6a/posing.pdf)
- Silhouette carries a surprising amount of information (attitude, age, etc.); beginners should prefer clean silhouettes and strong lines of action over complex contact-heavy poses — [Animation Mentor: solid drawing](https://animationmentor.com/blog/solid-drawing-the-12-basic-principles-of-animation)
- Contrapposto = counter-rotation of hips and shoulders creating a natural weight shift, makes a pose less stiff; the line can lean forward/back/sideways depending on attitude; checklist for a dynamic pose: line of action + contrapposto + clear direction — [Clip Studio: Dynamic poses and what makes them work](https://tips.clip-studio.com/en-us/articles/7805); [Clip Studio: Drawing dynamic poses](https://tips.clip-studio.com/en-us/articles/7852)

### Inferences
- Block-figure pose recipe (parameters): torso lean (pitch ±5–15° by mood: forward = eager/angry, back = shocked/proud), shoulder tilt vs. hip tilt opposite (±3–6°), head tilt (roll ±5–10°) independent of torso, weight on one leg (that leg straight, other leg slightly forward/rotated), arms never both hanging straight and symmetric — at least one arm bent or away from the body.
- Silhouette test: render the character as a flat black shape; if arms overlap the torso, rotate them out (shoulder roll 10–25°). Useful as an automated check in the existing standbild review.
- Thumbnail poses: extreme line of action, arms wide or hands at head (shock), leaning toward camera, mouth open — the strongest accent pose of a take is the one to capture for `block/thumbnail.cjs`.
- Library of named poses (stand_relaxed, point, shock, cheer, think, sad_slump, angry_fists, scared_crouch) each defined as rotation sets + face; scenes then blend between poses with springs.

### Gaps
- No source specific to Roblox/blocky rigs on posing; principles transferred from general character animation.

## 3. Facial expressions for 2D faces on 3D heads (sets, eyes/brows, blinks, lip sync, transitions, takes, comic symbols)

### Takeaway
Swappable face textures (sprite sheet / UV offset) are the standard technique; liveliness comes mostly from blinks, eye darts and fast "pop" changes between expressions timed with head motion. Mouth animation needs only 3–5 shapes keyed to syllables, slightly behind the audio rather than on every peak. Manga-style symbols (sweat drop, anger mark, swirl, blush, tears) are a well-established vocabulary for reactions.

### Cited Findings
- Face-texture technique: store each expression as a tile on a sheet and change UV offset/tiling to switch (e.g. 5×5 sheet = 20 % steps); alternatively a control rig drives UV coordinates for separate eye, brow and mouth textures — [PlayCanvas forum: 2D facial animations on a 3D character](https://forum.playcanvas.com/t/2d-facial-animations-on-a-3d-character/22284); [BlenderArtists: Hybrid – 2D facial expressions on a 3D character](https://blenderartists.org/t/hybrid-animating-2d-facial-expressions-on-a-3d-character/540745)
- Blink table (24 fps): regular 2 close / 1 hold / 3 open (staring, head movement, keeping alive); fast 2/0/3 (anxiety, anger, something passing); long 3/2/4 (long head moves, change of thought); eye batting 1 (lids 3/4)/0/2 (flirt). Fast head turns almost always cause a blink; a blink emphasizes a realization; after a long stare a blink prevents looking frozen — [Bloop Animation: blinking animation](https://www.bloopanimation.com/blinking-animation/)
- Eye darts ≈ 3 frames (start, transition, end); left-right = looking at partner's eyes, up-down = sizing up/dismissive/fearful, triangle = examining a room; shifting point of interest 3–4 frames — [Bloop Animation](https://www.bloopanimation.com/blinking-animation/)
- Darts should be nearly instant (pop with ~1-frame cushion); slower darts look "mushy"; add a blink after big darts unless one just happened; offset the two eyes' blink by a frame for realism; rapid blinks = nervousness, long holds = fear — [Animation Apprentice: How to animate eye darts](https://www.animationapprentice.org/blog/how-to-animate-eye-darts.html) (via search snippet, page 403); [Animation Mentor blink tutorial](https://www.animationmentor.com/blog/tutorial-animate-blinks-eye-movement/) (via search snippet)
- Lip sync: a plain open/close flap that never forms the sounds reads as weak; for cartoony styles a few shapes suffice (closed, open, wide, "oo"), optional F/L/TH; keying the jaw on every audio frame feels ahead of the audio; exaggerate — [Figma: lip sync animation](https://www.figma.com/resource-library/lip-sync-animation/); [Pluralsight: proven tips for believable lip sync](https://www.pluralsight.com/resources/blog/software-development/proven-tips-animating-believable-lip-sync); [Toon Boom: mouth shapes overview](https://learn.toonboom.com/modules/lip-sync-animation/topic/activity-2-mouth-shapes-overview)
- Take formula (School of Motion, 24 fps): Start (ease out ~33 %) → Anticipation (ease in ~90 %, 4 f) → Accent (linear in, 7 f, "popped") → Settle (ease in ~70 %, 7 f); the settle is what the audience reads. Punchier WB style: 6-frame anticipation, 1-frame pop into accent. Double take: anticipation 4 f, two head-turn poses 3 f apart, accent 9 f, settle 7 f. Holding an accent: alternate accent #1/#2 every 2 frames ≥4 times (vibrating moving hold) — [School of Motion: How to animate character takes](https://www.schoolofmotion.com/blog/how-to-animate-character-takes)
- Double take logic: character looks, turns away (not registering), reacts, snaps back — tells the audience they didn't pay attention the first time — [Lynda 2D tips (search snippet)](https://www.lynda.com/Animation-tutorials/Planning-shot/166515/195803-4.html)
- Manga symbols (manpu): anger mark = concave red cross-shape of unconnected lines on forehead/fist; large sweat drop = perplexed/at a loss (comedic); small sweat drops = nervous/tense/flustered; swirls = confused/overwhelmed; red blush = embarrassment; blue shading = shock/dread; Western anger = tornado twirl over the head — [Wikipedia: Manga iconography](https://en.wikipedia.org/wiki/Manga_iconography); [Japanese With Anime: anger mark](https://www.japanesewithanime.com/2020/03/anger-mark.html?m=1); [Japanese With Anime: sweat drops](https://www.japanesewithanime.com/2020/03/sweat-drops.html)

### Inferences
- Split the face into layers instead of whole-face swaps: eyes (open, half, closed, wide, squint, happy-arc, look-L/R/U/D pupils), brows (neutral, raised, angry-V, worried-inverted-V, one-raised), mouth (closed, small-open, wide-open, O, smile, frown, teeth-clench, wavy-scared). ~8 × 5 × 8 combos give far more expressions than 10 fixed faces; brows carry most emotion.
- Blink scheduler per character: random interval 2–6 s, plus forced blink on every head turn > ~30° and on every expression change; at 30 fps regular blink ≈ 2–3 frames close, 1 hold, 3–4 open (texture swap: open → half → closed → half → open).
- Pupil darts: separate pupil offset on the eye texture (UV shift) so eyes can look at the speaker / the object of interest; pop in 1–3 frames, head follows 4–8 frames later with spring (eyes lead, head follows, torso last).
- Expression changes should be "popped" on the accent frame of a body take (expression swap exactly at the accent), not cross-faded.
- Lip sync from the existing Gemini word timings (`NNN.json`): per word open/close by syllable, with the mouth change ~1–2 frames after the sound start (avoid "ahead of audio"), loudness only for open vs. wide; close mouth at word gaps.
- Comic symbols as billboard sprites attached to the head (sweat drop sliding down, anger mark pulsing scale 1↔1.2, "!" popping in with overshoot above head, "?" for confusion, swirl for dizziness), 0.5–1.5 s lifetime. Must be used sparingly and match the Kurzgesagt-like clean style.

### Gaps
- No quantitative source on how many expression textures Roblox-story channels actually use; recommendation above is an inference.
- No source found that tested lip-sync offset specifically for 2D-mouth-on-3D-head; the "slightly behind" advice comes from general lip-sync guidance.

## 4. Acting/reactions: background characters, crowd variation, idles so nobody is frozen

### Takeaway
Identical clips playing in sync are the main giveaway of fake crowds; fixes are random start offsets/phase, different idle variants, per-instance speed variation and varied appearance. Combined with moving holds and eye life, every visible character should always have some low-level motion and react (with a delay) to big events.

### Cited Findings
- Identical idle clips in sync look fake even as decoration; developers ask to randomize clip start so characters don't walk in sync — [BlenderArtists: audience with idle animations](https://blenderartists.org/t/help-with-using-geometry-nodes-to-make-an-audience-with-idle-animations/1419816); [Unity discussions: start offsets](https://discussions.unity.com/t/can-an-animation-on-multiple-objects-run-at-different-start-offsets/654447)
- Golaem crowd tool aims for characters playing different parts of the animation at a given time; Blender advice: build a bank of different animations, offset manually, add material variation — [Autodesk Golaem: adding variety](https://help.autodesk.com/cloudhelp/ENU/GOLAEM-Maya/files/tutorials/animation-0/glm_adding-variety-your-characters-animation.html); [BlenderArtists: randomizing animations](https://blenderartists.org/t/randomizing-animations-on-rigged-object-particles/1209260)
- Pitfall: a Roblox user found their idle clip had a built-in pause at the end, creating visible gaps when randomizing waits; some tools' random offsets only shift a few frames — [DevForum: randomizing wait times between NPCs](https://devforum.roblox.com/t/noticeable-pauselatency-for-animations-when-randomizing-wait-times-between-npcs-playing-a-certain-animation/1672961); [SideFX forum](https://www.sidefx.com/forum/topic/78846)
- Crowd research notes state-of-the-art crowds often reuse a few clips/cycles and treats variation as a modeling problem, not just noise — [CMU thesis, Manfred Lau](https://csd.cs.cmu.edu/academics/doctoral/degrees-conferred/manfred-chung-man-lau)

### Inferences
- Per-character seeded randomness: phase offset (0–period), speed factor 0.85–1.15, amplitude factor, idle variant (breathing-only, weight-shift, look-around, arms-crossed, phone-check, talk-gesture pair), blink interval — all deterministic from a seed so re-renders stay identical.
- Background "tasks" (matches CLAUDE.md #56 "Hintergrundfiguren mit eigenen Tätigkeiten"): sweeping, carrying boxes, chatting pairs (alternating speaker gestures), pointing at something, eating, phone; loops of 3–8 s with non-integer period ratios so they never realign.
- Reaction cascade for big events: nearest characters react first, others 3–12 frames later (distance-based delay), each with a take (anticipation → accent pop → settle) and a head turn toward the event; vary reaction type (startle, lean in, point, cover mouth, step back).
- Listening characters in dialogue: nod on the speaker's sentence ends, occasional blink + small head tilt, eyes on the speaker — avoids frozen listeners.
- Crowds (CLAUDE.md #49 "Mengen sichtbar"): mix of 3–4 idle variants, random facing jitter ±15°, a few characters doing an "accent" (jump, wave) at staggered times; check intersections with the existing ~1.5 s still-frame review.

### Gaps
- No primary source found from named Roblox-story YouTube channels describing their crowd/acting workflow; advice is from general animation and crowd-tool documentation.
