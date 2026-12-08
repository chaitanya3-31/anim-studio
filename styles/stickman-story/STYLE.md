# Style: stickman-story

Status: draft. Character design must be our own (not any channel's cast); create it with `new-style`.
Lanes: stories.

## Look in one line
Flat 2D characters on camera-facing cards inside simple inked 3D sets, with a camera that never stops moving.

## Rules
- Only characters are 2D cards; props and sets are 3D with an ink outline pass.
- Camera: `doctrine/camera.md` → Stories (moving ≥83% of frames, new composition every ≤2.2 s, arrivals 0.3–0.6 s, macro → wide → face).
- At least 4 of the 7 motion layers in every shot: story action, face, body, reactors, props/FX, living environment, parallax [Caesar].
- Expressions change 2 frames before the word; blinks 4 frames every 0.5–2.3 s.
- 3+ characters on screen in at least a quarter of frames; 3–6 in-world signs per video [Caesar].
- Captions: pop, 1–2 words.

## Bans
Ricks Clips' bean-head cast, white-face look and caption font; any other channel's characters; real people's likenesses; one-word captions that split Hindi postpositions.

## Build
- Route: Remotion + react-three-fiber.
- Base engine: `vendor/finn-studio/` (story/engine split via a `@story` alias, camera solver with shot sizes, framing gates, ink pass, lens blur, grade). Fixes needed: aspect from the composition (`ASPECT = 9/16` is hardcoded), grocery lights out of `Video.tsx`, real voice + timeline from `align`, visemes from audio loudness [Finn W04 method] instead of random.
- From `vendor/caesar/`: `motion.js` easings and camera kicks, `tools/study/qa_motion.py` gate, kit-reports `ink.ts` and lens-blur recipes, `tighten_voice.py`.
- From `vendor/theo/story-video-studio/`: caption chunker + function-word gate, `text`/`say` split, physics recorded once then replayed.
- From `vendor/theo/stickman-advanced/`: camera constants in `kit/studio.py`, grade in `finish.py`.
- 16:9: camera tables re-tuned for landscape; head-size targets change.
- Hindi: Baloo 2 or Mukta for captions; postpositions attach to the previous word.

## Measured from
Finn F03, Caesar RULEBOOK and Theo stickman constants. Re-measure on chosen references before launch.
