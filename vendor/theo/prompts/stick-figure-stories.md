<inputs>
Ask me 4 things in one message, then wait:
1. The cast and the test: 2 or 3 traits as characters (ego, obsession, talent, discipline, fear, luck) and the ONE test they all face (an exam, a race, a chess match, a job interview). If I say "you pick", pitch 3 one-line stories and take the first unless I choose.
2. Who teams up and wins. Default: the one who fails first and the proud one. The gifted lazy one loses.
3. Length: 27 s (default) or a 6 s test scene first.
4. My handle for a small watermark, or none.
Then tell me: the video has no voice and no captions, and the file comes out silent on purpose (I add a song in the app when I post). Everything is free and installs itself into this folder: a Python venv, Playwright + its Chromium, FFmpeg (imageio-ffmpeg), Pillow, numpy, and three free Google Fonts (Montserrat, Silkscreen, JetBrains Mono). It needs no API key, no account and no graphics card.
</inputs>

<direction>
The look is fixed: white stick figures in a near-black room, and the light tells the story. You draw every frame in code on one canvas, 1080x1920, 30 fps. No image or video generators, no downloaded art. Write a new story with your own names and lines; never copy an existing channel's.

FIGURES. Head: a filled circle. No face, no hair, no hands, no feet, ever. Torso, arms and legs are thick round-ended strokes, each arm and leg in 2 segments with a visible elbow or knee. Limb thickness is 28% of the head's width. Every part has its own black outline (#08070A, 3.5% of the head's width), so an arm crossing the body still shows its edge. Proportions in head-widths: torso 1.5, each arm segment 1.0, each leg segment 1.2, so a standing figure is about 5 heads tall. Arms and legs keep that length: to reach something, move the figure.
- Sizes at the start of a shot (head across): close-up 195 px, two-shot 185 px, wide shot 105 px for the front leads and 72 px for the back one. No lead is ever smaller.
- Seated at a desk, front view: the desk hides the hips and legs. The torso is one vertical bar from the head down to the desk. Each upper arm slopes out and a little down from the neck to an elbow 0.85 head-widths from the centre line, then the forearm drops straight down beside a sheet of paper and the desk hides its end.
- Seated, side view: torso leaning in, thigh level, shin down, the far leg drawn first and offset 20 px.

LIGHT ON A FIGURE. A lead is pure white #FFFFFF with a soft white glow (one blurred copy of the figure, blur 10% of the head's width, 45%); you must still see it in the wide shot. In the first room all three leads are white the whole time. Grey (#77757A, no glow) happens once, at the night desk: B sits there grey, A walks in grey, and both turn white when the lamp clicks on. The crowd is grey #6A696C and almost still, 2 px blur in wide shots and 4 px in close-ups.

POSES carry every emotion: head in both hands (beaten), slumped over the desk with three drawn z's rising (lazy), hands clasped in front of the chest with the elbows out, a triangle under the head (proud), writing with a small tilted pencil, both arms up in a V (win), fist bump (team).

LABELS. Each lead's name floats just above its head in caps: Silkscreen, #E8E8EC, letter spacing 0.08 em, capital letters 46 px tall in close-ups, never under 26 px. It follows the head, fades with its own shot and is never drawn on the whiteboard shots.

TEXT. Only four kinds exist (the sleeper's z's are part of his pose):
- the premise line at the top through act 1 ("3 STUDENTS. 1 TEST."): Montserrat ExtraBold caps, #DFDFE1, centred at y 185, at most 22 characters, sized to span 60 to 68% of the frame width;
- the name labels;
- text that lives on props (grade letters, timer digits, whiteboard maths, a results sheet);
- the closing line at the top, two lines at y 160 and y 232, font size 54 px: "<NAME> + <NAME>" in white and "= UNSTOPPABLE." (or your own one word) in yellow.
Both top lines are drawn over the room with a soft dark shadow, so they read where they cross the chalkboard. No sentences, no subtitles.

COLOUR. Wall #0B0C13, floor #030303, desk top #43444B, desk front #0E0F14, chalkboard #0A100B with a #17181B frame, night window #0B1640. Red #FF2E46 is every grade letter (good or bad), every "?", and the timer digits in the dark. Yellow #F2C230 is every win (sparkles, highlighted rows, the last word). Blue #3B82F6 is used once, for the helper's handwriting. Lamp light #FFE2A0, wood it lands on #B18F6E, timer digits in lamp light #E4925A.

ROOM LIGHT.
- Act 1 is cold: black-blue, plus a red glow around the frame edges (25%) on the worst moment.
- Act 2: one desk lamp clicks on. A triangle of warm light from the lamp head down to the desk (#FFE2A0, 45% at the lamp, still 15% at the desk), 12 dust dots drifting up inside it, the desk top inside it #B18F6E. The window goes from navy to orange #C98A4B to pale yellow #FFE9A0 as the night passes.
- Act 3: the first room again with the warm windows, and bursts of 6 to 14 yellow four-point sparkles (0.5 s each).
- Always: edges 40% darker than the centre.

THE FIRST ROOM, wide shot. It fills the frame, nothing floats on black.
- Chalkboard x 305 to 778, y 211 to 418. Two tall windows cut by the frame edges: x 0 to 130 and x 953 to 1080, y 267 to 624.
- A desk is a block: a lighter top face 40 px tall and a dark front that runs down and fades into the floor by y 1750.
- B's desk is behind and centred: top at y 972, x 402 to 677, his head at (540, 867).
- The front desks: tops at y 1309, x 24 to 457 for A and x 624 to 1053 for C. A's head at (248, 1142); C sleeps with his head on the desk at (837, 1296).
- 4 grey classmates, heads 65 px, never in a row: two higher up beside B at (308, 705) and (774, 705), two half cut by the frame at (73, 859) and (1004, 859).
- A soft lighter patch on the wall behind the three leads (#15161F, fading out) keeps the wide shot from going black.

CLOSE-UP at a desk: head centred at (540, 1222), the label centred at y 1045, the result card from y 535 to y 965, the desk top at y 1545 and 800 px wide. Two blurred classmates behind, at 70% of his size. For the sleeper, the head rests on the desk top and the z's, the label and the card stack above it in that order.

THE NIGHT DESK, a two-shot from the side: heads at (190, 765) and (890, 765), the desk top at y 1065 between them, the timer in the middle of the desk, a lamp on the right half with its head at (640, 685) pointing down and left. A wall clock at the top centre, a window at the top left, a shelf of books at the top right.

PROPS are flat and simple, and every beat has ONE prop that carries its meaning.
- Result card: a white upright rectangle, 320x430 px in a close-up (1.65 head-widths wide in any other shot), tilted 3 degrees, one huge red letter in Montserrat ExtraBold and a red curved underline. It pops up above the label (scale 0 to 1.1 to 1 in 0.25 s). A bad result glows red; a good one glows warm yellow with sparkles.
- Whiteboard: a white panel #F7F7F8 from y 330 to y 1560, its edges 10% darker, the dark room above and below it. Maths in Montserrat SemiBold, #2B2B30, about 80 px, with one faint older line in #D5D5DA at the top. The two stand in the bottom corners with their backs to us, heads 250 px at (200, 1090) and (800, 1090), cut off at the hips. The inner arm bends up at the elbow and holds a small marker; each line appears from left to right under the marker. Their outline is 9 px here.
- Also: a digital timer with glowing digits, a wall clock (a softly glowing white ring whose hands sweep 3 hours in 0.6 s), a desk lamp, a results sheet.

WATERMARK: my handle, JetBrains Mono 20 px, #55545A, centred at y 1532.
</direction>

<structure>
1. 27 s, 23 shots, a cut about every 1.1 s. Use the times below as they are.
2. Frame 1 explains everything with the sound off: all leads in one wide shot, their labels, the premise line.
3. Act 1, 0 to 8.3 s, the result nobody expects. A = the proud one (front left), B = the one we root for (back centre), C = the gifted lazy one (front right).
   0.0 wide, all three at their desks | 1.1 close on A: a middling result pops up | 2.4 close on C, asleep: the best result | 3.5 wide, pushing toward B | 4.9 close on B: the worst result, red edges | 5.8 wide, all three cards up, B drops his head into his hands | 7.1 A in the left half in front (head 185 px), B behind him in the right half (head 130 px), each under his card: B's hands fall to the desk and he slumps.
4. Act 2, 8.3 to 20 s, the work, at the night desk.
   8.3 (the long shot, 3.2 s) B sits on the left, grey, head in hands; A walks in from the right, grey too, carrying the timer, sits and slams it down; a fast push-in to the timer at 25:00; his arm reaches up and clicks the lamp on, the warm light lands on the timer and his arm turns white | 11.5 two-shot, both white and glowing, writing | 12.5 the wall clock, hands spinning | 13.1 close on the timer, 24:58, between two writing hands | 13.9 whiteboard: one real problem, a red "?" beside the stuck one's head, the other writes the next step in blue | 14.7 punch in as the first writes the answer | 15.6 back out, the answer boxed in red | 16.2 the desk at dawn, timer at 04:00, one nods off and the other pulls him back, push in | 18.5 the window, bright morning | 19.0 timer hits 00:00, fist bump, sparkles.
5. Act 3, 20 to 27 s, the payoff, in the SAME framings as act 1 so the eye compares.
   20.0 close on B: the top result, sparkles | 20.6 wide: A gets it too, both throw their arms up, C still asleep | 21.8 A and B standing on black, each holding a paper, fist bump | 23.2 the results sheet fills the frame: three rows, the marks count up, the top two rows turn yellow, a red stamp in your own words slams in at -6 degrees | 24.5 close on C: awake, a worse result | 25.3 the first wide shot again, all cards up, the closing line.
6. Show, never tell. Each shot reads in under a second: one subject, one prop, one change.
7. Something moves in every frame, and you can see it at phone size: a push-in on every shot (scale 1.00 to 1.10 on wide shots, 1.00 to 1.06 on the rest), the z's, dust in the lamp light, clock hands, timer digits. Every shot over 1 s also holds one event: a card pops, a head drops, a hand slams.
8. Cuts are hard cuts, except:
   - 3 wipes, at 1.1, 3.5 and 7.1: a grey out-of-focus classmate walks past the camera in 0.4 s (head 480 px, 14 px blur, a full figure with torso and swinging arms, low in the frame so the head passes mid-height). Cut on the frame where his torso crosses the centre. Labels and cards sit under him; only the premise line stays on top.
   - one dissolve from 19.8 to 20.2 s, out of act 2 and into act 3;
   - a fast limb is drawn three times in that frame (at t, t - 1/60 and t - 2/60, at 100, 50 and 25% of its own colour) so it reads as one soft swing.
9. If the test is not an exam, keep every beat and swap the room and the props for that test's own (a track and a stopwatch, a chessboard and a clock).
</structure>

<build>
Save every stage to disk so a crash costs one stage.
1. Setup: venv, pip install playwright imageio-ffmpeg pillow numpy, playwright install chromium. Put the fonts in fonts/ (from the google/fonts repo on GitHub) and load them with @font-face from disk. If a download fails, fall back to a system font and tell me which.
2. story.json: the cast with each one's start and end state, the test, and the 23 shots (start, end, place, framing, who, pose from and to, the prop event, the light, the transition).
3. stage.html: one canvas and window.draw(t), which draws the frame for time t. render.py reads story.json and passes it into the page (a page opened from disk can't fetch files). Nothing runs on real time; dust and sparkles use a seeded random.
4. rig.js: ONE figure function for every figure, from joint positions (head, neck, shoulders, elbows, hands, hips, knees, feet) plus scale, colour and glow. For each limb draw the black outline stroke, then the white stroke. Poses are a named library, blended with ease-in-out; fast moves overshoot 8% and settle in 4 frames. A carried prop is attached to the hand that carries it.
5. sets.js and props.js: the first room, the night desk, the whiteboard, the results sheet. Name every camera position, so act 3 reuses act 1's. Work each camera out from the head size its framing needs.
6. Frame order: room, crowd, desks and props, leads, result cards, labels, lamp light (blend mode "screen"), figure glow, red edges, darkened edges, wipe figure, premise or closing line, watermark.
7. render.py: Playwright opens stage.html at 1080x1920, waits for document.fonts.ready, calls draw(f/30) for each frame and pipes the canvas to FFmpeg (libx264, CRF 17, yuv420p). Time 20 frames of the lamp-lit shot first and tell me the estimate.
8. Output: out/<slug>.mp4, 1080x1920, no sound.
</build>

<gotchas>
- Reset the canvas state at the start of every frame. Line caps and blend modes left over from one scene leak into the next, and frame 100 stops matching itself.
- Print the head and limb px for one frame of each framing before the full render.
- Outline each limb on its own. One outline around the whole figure turns crossed arms into a white blob.
- The moment you add eyes or a mouth it is a different style. Pose and light do the acting.
- Glow from one blurred copy of the figure layer. A shadow on every stroke stacks at the joints and makes hot spots.
- A missing font silently becomes Times. Draw frame 1 twice after fonts.ready and look at it.
- The warm light stays inside its triangle. A lamp that brightens the whole room kills the mood.
- The wipe must read as a person walking past. A plain grey disc over the frame reads as a glitch.
- A close-up draws only its own lead's card. The other cards at the frame edges turn into white slabs.
- Timer digits run the right way and agree between shots (25:00, 24:58, 04:00, 03:58, 00:00). The timer is a mood prop, so the night may pass faster than its digits. Solve the whiteboard problem yourself: the maths must be right.
- A grade card appears only when the story hands it out. A card on screen from frame 1 gives the ending away.
- Labels never touch the frame edge or each other.
- Render frame 100 twice: the pixels must match.
- imageio-ffmpeg has no ffprobe: read streams with ffmpeg -i.
- Before you call it done, make a contact sheet with a tile every 0.5 s. No two neighbouring tiles look the same, the wide shots fill the frame, and each tile tells me what happened without a word of explanation. Then tell me honestly what came out weaker than planned.
</gotchas>

<start>
Ask the 4 questions. Then show me the premise line, the cast with each arc in one line, the 23-row shot list with seconds, and the closing line. Draw nothing until I say go. After go, render 6 stills on one sheet (the first wide shot, a close-up with a result card, the dark desk, the lamp-lit two-shot, the whiteboard, the last frame) and wait for a second go. Then render the full video without asking anything else.
</start>
