<inputs>
Ask me 3 things in one message, then wait:
1. The two characters and the one job. Two opposite ways of working (PERFECTIONIST and ACTION TAKER, PLANNER and STARTER, TALKER and DOER) and one job they both do that visibly stacks up (a brick wall, a tower of boxes, a row of planted trees, a jar filling with coins). If I say "you pick", pitch 3 and take the first unless I choose.
2. Length: 14 s (default) or 10 s.
3. My handle for a tiny watermark, or none.
Then tell me: the video has no voice and no captions, and the file comes out silent on purpose (I add a song in the app when I post). Everything is free and installs itself into this folder: a Python venv, Playwright + its Chromium, FFmpeg (imageio-ffmpeg), Pillow, numpy and one free Google Font (Orbitron). It needs no API key, no account and no graphics card.
</inputs>

<direction>
The look is fixed: two white stick figures on pure black, side by side, doing the same job in ONE unbroken shot. You draw every frame in code on one canvas, 1080x1920, 30 fps. No image or video generators, no downloaded art. Invent your own pair and job; never copy an existing channel's.

STAGE. Background #000000, nothing else. The camera never moves and there are no cuts. Everything happens in the middle band of the frame, between y 600 and y 1400. The top third stays empty black. The floor line is at y 1360.

FIGURES. Head: a filled white circle, 92 px across. No face, no hair, no hands, no feet. Torso, arms and legs are thick round-ended white strokes, 33 px thick, each arm and leg in 2 segments with a visible elbow or knee. Proportions in head-widths: torso 1.5, each arm segment 1.0, each leg segment 1.2. Every part has its own black outline (#000000, 4 px), so an arm crossing the body still shows its edge. A soft white glow around each figure (one blurred copy, blur 10 px, 40%). Arms and legs keep their length: to reach something, move the figure.

LABELS. One name over each side, fixed in place for the whole video: Orbitron SemiBold caps, white, letter spacing 0.2 em, capital letters 23 px tall, a faint white glow. The slow one's label is centred at (327, 810). The fast one's label sits higher, centred at (735, 612), because his side grows upward. No other text anywhere: no title, no closing line, no numbers.

THE THING THEY BUILD (bricks by default). Each piece is a small box seen slightly from the left and above, drawn as three flat faces: front #B8ABA1, top #D5C6B8, side #A0968B, with a 2 px darker line (#8A8078) between pieces. A brick's front is 115 x 41 px. Rows are offset by half a brick. The fast one's wall is 3.5 bricks wide, starts at x 525 and stands on the floor line. The slow one's single row is 4 bricks wide and starts at x 90.

THE ONE COLOUR. The slow one holds one tool that checks the work (a spirit level for bricks, a ruler, a magnifying glass). It is the only coloured thing in the video: red #F84944, about 170 x 38 px, with a small pale window in the middle.

FLOOR. The floor is glossy black. Under the floor line draw the whole scene again upside down at 25%, fading to nothing 200 px below the line. Labels have no reflection.

WATERMARK: my handle in Orbitron caps, 11 px tall, letter spacing 0.4 em, #3F3F3F, centred at y 1592.
</direction>

<structure>
A = the slow one, on the left. B = the fast one, on the right.
1. 14 s, ONE shot, zero cuts. Frame 1 already shows the difference: both kneel at floor level with a first row begun, B's arm in mid-swing, A holding the red tool on his row.
2. 0 to 8.5 s. B builds without stopping: one new piece every 6 frames, one full row about every 0.75 s. Each piece drops in from 30 px above and settles in 4 frames, with 2 frames of blur. He steps up one row at a time and works from the top of his own wall as it grows.
3. The same 8.5 s for A: a 3 s loop, over and over. Tool on the row. Lift one piece. Put it back in the same place. Tool on the row again. His row never grows.
4. About 6 s in, A stops and looks up at B's wall for half a second (head tilts back, tool hangs in one hand), then goes back to checking.
5. 8.5 to 10.3 s. B's wall is done at 11 rows. He sits on top with his legs hanging, chin on one hand, looking down at A.
6. 10.3 to 11.5 s. B stands up, walks along the top and off the right edge of the frame.
7. 11.5 to 14 s. A alone next to the finished wall. He stands, looks at his one row, kneels and puts the tool on it again. His last pose matches his first, so the video loops.
8. The gap must be countable in the last frame: about 38 pieces against 4 or 5.
9. Nothing explains the point. No arrows, no ticks, no scores, no moral.
10. If the job is not a brick wall, keep every beat and swap the pieces, the tool and the thing that grows.
</structure>

<build>
Save every stage to disk so a crash costs one stage.
1. Setup: venv, pip install playwright imageio-ffmpeg pillow numpy, playwright install chromium. Put Orbitron in fonts/ (from the google/fonts repo on GitHub) and load it with @font-face from disk. If the download fails, fall back to a system font and tell me which.
2. story.json: the two names, the job, the tool, and a timeline in frames: when each piece lands, each of A's loop poses, B's step-ups, the sit, the walk off.
3. stage.html: one canvas and window.draw(t), which draws the frame for time t. render.py reads story.json and passes it into the page (a page opened from disk can't fetch files). Nothing runs on real time.
4. rig.js: ONE figure function for both figures, from joint positions plus scale. For each limb draw the black outline stroke, then the white stroke. Poses are a named library (kneel and place, lift a piece, check with the tool, look up, stand, step up, sit with chin on hand, walk), blended with ease-in-out. A carried piece or tool is attached to the hand that holds it.
5. Frame order: bricks behind the figures, figures, bricks in front of them, the tool, glow, then the mirrored copy under the floor line, then labels and watermark. Reset the canvas state at the start of every frame.
6. render.py: Playwright opens stage.html at 1080x1920, waits for document.fonts.ready, calls draw(f/30) for each frame and pipes the canvas to FFmpeg (libx264, CRF 17, yuv420p). Time 20 frames first and tell me the estimate.
7. Output: out/<slug>.mp4, 1080x1920, no sound.
</build>

<gotchas>
- B's feet stand on the top row of his wall in every frame. A figure that floats beside a growing wall reads as a glitch.
- B never jumps. He steps up one row at a time, so the eye can follow him to the top.
- The wall grows at an even pace. If it speeds up or stalls, a song laid over it will not fit.
- A must stay busy the whole time. If he freezes, the joke turns into "one of them is asleep".
- Outline each limb on its own. One outline around the whole figure turns crossed arms into a white blob.
- No eyes, no mouth. The head tilt and the pose do the acting.
- The red tool is the only colour. A second colour anywhere splits the eye.
- The reflection is a mirror of what stands on the floor. It must grow with the wall.
- A missing font silently becomes Times. Draw frame 1 twice after fonts.ready and look at it.
- Render frame 100 twice: the pixels must match.
- imageio-ffmpeg has no ffprobe: read streams with ffmpeg -i.
- Before you call it done, make a contact sheet with a tile every 0.5 s. The wall is taller in every tile until 8.5 s, A's row is the same in every tile, and both labels sit in the same place in all of them. Then tell me honestly what came out weaker than planned.
</gotchas>

<start>
Ask the 3 questions. Then show me the two names, the job, the tool and the timeline in seconds. Draw nothing until I say go. After go, render 4 stills on one sheet (frame 1, the wall half built, B sitting on top, the last frame) and wait for a second go. Then render the full video without asking anything else.
</start>
