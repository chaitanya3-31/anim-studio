# Defaults per lane

Starting values taken from the reviewed kits (sources in brackets; see `docs/kit-review.md`).
They are starting points. Re-measure on your own reference videos with the `new-style` method, then update the style or format card, not this file.

| | Maps | Explainers | Stories |
|---|---|---|---|
| Short length | 30–45 s [Finn W03] | 55–65 s [Finn W01] | 55–75 s [Finn W05]; series 60–90 s [Finn W09] |
| Long-form | ~10 min, chapters [Finn X1] | ~10 min, chapters [Finn X1] | — |
| English pace | ~175 wpm [W03] | ~190 wpm Shorts [W01]; 165–180 long-form [W02, X1] | 3.5–4.5 words/s while talking [W05] |
| Words (Short) | ~10 lines per 30 s [W03] | 140–170 [Theo explainer] | 145–250 [Finn F02, Caesar] |
| Hook | Key place on screen at frame 0, marker draws on the key word [W03] | Number spoken in the first second [Theo explainer] | 8–20 words, ~3 s, frame 0 already shows it, camera already moving [Caesar] |
| Picture change | One continuous camera, something new each sentence [W03] | New place every 2–4 s, something new every 2 s, no still over 1 s [W01, X1]; 19–30 changes/min [Theo science] | New composition every ≤2.2 s, camera moving ≥83% of frames [Caesar] |
| Cuts | None (one camera) [W03] | Hard cut when the idea changes [W01] | ≤2 hard cuts [Caesar]; ≤6 at most [W05] |
| On-screen text | Labels on the map; no word-by-word captions [W03] | Text on objects, typed ~28 letters/s [X1]; Shorts: 2–3-word pill [X2] | 1–2-word captions, 0.1 s early, quick pop [W05, Caesar] |
| Camera | Log-space zoom, quartic ease, ~1.3 s pull-outs, ±2 px drift [W03] | 2–4% push on every shot [X1] | Hold + slow push, smootherstep travels [W05, Caesar] (`camera.md`) |

## All lanes
- 30 fps. Shorts 1080×1920, long-form 1920×1080 (`render.md`).
- Voice at least 15 dB over everything else, measured [X1, W05, W07]. Music bed starts ~18 dB under the voice [Caesar, W05] (`audio.md`).
- Two-pass loudnorm to −14 LUFS integrated, true peak −1.5 dB.
- Never time-stretch the voice. If it is too long, shorten the script [W05, X1, Caesar].
- Every on-screen number appears ≤0.3 s after it is spoken and stays ≥1.2 s [Theo explainer].
- Every caption has voice under it within 120 ms [Theo story-video, W09].
- Motion blur only on fast moves.

## Where the kits disagree (and the pick)
| Topic | Range in kits | Pick |
|---|---|---|
| Music under voice | 7 dB [W02] … 20 dB [W05] | ~18 dB, gated on voice ≥15 dB over background |
| Master loudness | −11 [Theo moment-reel] … −16 [Caesar doc 04] | −14 LUFS |
| Speeding up the voice | atempo 1.14 [X2, X4] vs banned [W05, X1, Caesar] | Banned |
| Whisper prompt | script as prompt [W04] vs none [W05] | None, then match words to the script |
