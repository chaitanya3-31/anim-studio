# Gates

A gate is a check that must pass before the next step. Machine gates write numbers to `projects/<id>/qa/report.md`. A failed gate stops the pipeline; fix and re-run, don't waive silently. A waiver needs the user's OK and is logged in `NOTES.md`.

## Gate 1: script (user)
Machine checks first:
- Word count and estimated length inside the format card's range.
- Every claim and on-screen number has a row in `sources.md` (`policy.md`).
- **Fact gate**: every number in `show` appears in that line's sources, from 2+ distinct sites [Theo popup-book `plan_check.py`].
- Hook rule of the format is met.
Then the user approves the script table (line, say, show, beat, seconds, sources).

## Timing (after `align`)
- Every anchor resolves to exactly one heard word; unheard anchor words fail [Theo `check_cues.py`].
- Transcript vs script word match ≥95% (lower for Hindi until calibrated).

## Gate 2: look (user)
- Stills from the middle of every shot, plus a contact sheet.
- Framing checks on the stills (below). Then the user approves the look.

## Render checks (on the decoded video)
| Check | Threshold | Source |
|---|---|---|
| Size and fps | Exactly the format's resolution, 30 fps | Theo `check.py` |
| Freeze | No still stretch over 1.0 s (Stories 0.5 s) | Theo, Caesar |
| Motion density | Dead frames ≤4%; Explainers: nothing new for >2.4 s fails, >1.8 s warns | Caesar `qa_motion.py`, Theo explainer |
| Composition change | New composition every ≤2.2 s (Stories) | Caesar |
| Black and flash frames | None unplanned | Theo `check.py` |
| Single-frame jumps / flicker | None unplanned | Theo science `check.py`, Finn W05 |
| Safe zones (9:16 at 1080×1920) | No caption or key text in top 140 px, bottom 20%, or right column x 930–1080, y 880–1520 | Theo history `render.py zones` |
| Framing (scene-based) | CROP, HEADROOM, OCCLUSION, caption-band-over-face, foreground block = 0 | Finn `gates.ts` |
| Numbers on screen | ≤0.3 s after spoken, ≥1.2 s on screen | Theo explainer |
| Captions | Voice under every chunk within 120 ms; chunk-boundary rules | Theo story-video |
| Determinism | Rendering the same frame twice gives identical pixels | Theo perfect-loop |

## Audio checks
- Integrated −14 LUFS ±1, true peak ≤ −1.0 dB.
- Voice ≥15 dB over background (`audio.md`).
- Re-transcribe the final mix and diff against the script (catches clipped words).

## Gate 3: final (user)
- The `critic` agent rates the video blind from contact sheets and metrics: GOOD needs every row ≥7 and the total ≥60/80. At most 3 fix rounds.
- **A human listens once** (Claude can't hear the audio).
- The user approves the final cut.
