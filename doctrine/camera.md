# Camera and motion grammar

Measured numbers from the kits. A style card picks one block as its starting point and may override values.

## Universal motion timing [Finn G10]
- Pop-ins take 8–12 frames, overshoot 5–10%, stagger 3–6 frames between items.
- Springs: damping 0.42–0.5, frequency 12–16 [Finn W02]; pop from 55% with damping 0.48 at 19 rad/s [Finn W03].
- Zoom is always interpolated in log space [W02, W03, Bruce kit].
- Exits take ~0.22 s [W03].
- Ambient clock (bob, twinkle) separate from the story clock (events), so rewinds stay consistent [W02].

## Stories: cut-out / stickman [Finn F03, Caesar, Theo stickman-advanced]
- Camera moving ≥77% [Finn] to ≥83% [Caesar] of frames; push-in is the most common move (~53%).
- About one hard cut per video; 3–6 frame dissolves [Finn]; 8-frame dissolves [Theo].
- Average shot ~4.2 s [Finn]; a new composition every ≤2.2 s through camera moves [Caesar].
- Each new picture arrives with a fast eased move of 0.3–0.6 s, then drifts with ±1–3° roll [Caesar].
- Moves land on a narration word; speed peaks ~40% of the way through the move [Finn].
- Holds push in 0.15–0.35% per frame [Caesar]; 7%/s creep [Theo].
- Scale alternates macro → wide → face; never two medium shots in a row [Caesar].
- Head ~7% of frame width typical; a face fills at most ~60% [Caesar].
- Blinks: 4 frames (half, shut, shut, half) every 0.5–2.3 s [Caesar].
- Low and wide: 54–64° field of view [W05]; 14–18 mm lenses [Theo].
- Seven motion layers, at least 4 per shot (story action or reactors, plus living environment and parallax) [Caesar].

## Maps [Finn W03, Bruce kit]
- One continuous camera, no hard cuts.
- Zoom level interpolated linearly under a quartic in-out ease; pull-outs ~1.3 s, then dive back in.
- Handheld drift ±2 px.
- Marker strokes 7–10 px, resampled every ~26 px, ±1.5 px wobble re-rolled 8×/s ("boil"); circles run 1.1–1.13 turns.
- Collage pieces "slap" in (scale 1.1 → 0.98 → 1.0) instead of fading; everything boils ±1.5 px / ±0.4° every 8 frames [Bruce].
- Shots are defined as a lon/lat box to fit, not a zoom number, so one story works in 9:16 and 16:9.

## Explainers [Finn W01, X1, Theo science]
- 2–4% push on every shot; never zoom deeper than 1.33× into a low-resolution plate [X1].
- Push transitions 0.24 s between places [X1]; splat wipe 0.2 s in + 0.2 s out between sections [W01].
- Text rises 1.3× its own height through a clip on an ease-out; never fades in whole [W02].
- Typed text 26–34 letters/s; each letter enters at 1.45× and settles in 0.18 s [W01].
