# Render

## Sizes
| Output | Size | When |
|---|---|---|
| Shorts / Reels master | 1080×1920, 30 fps | Default |
| Long-form master | 1920×1080, 30 fps | Default |
| Long-form hero | 2560×1440 | Only if a video needs it; re-render the whole Remotion comp with `--scale` |
| Preview | 50% size | Every iteration |
| Look stills | Full size, single frames | Gate 2 |

Never crop 16:9 into 9:16 or the reverse. Re-lay out per aspect (Theo science-shorts method): shots are defined as areas to fit, not fixed coordinates.

## Speed on a 16 GB Apple Silicon Mac
- Stills and half-size previews before any full render.
- Remotion: start with `--concurrency 4`, use hardware encoding where possible; lower concurrency if memory runs short.
- Re-render only the frame ranges that changed.
- Cache frames that repeat (animating on twos, held frames).
- Motion blur only on fast moves; it multiplies render time.

## Blender (phase 2, hero shots only)
- Eevee for stylised looks; Cycles only for photoreal hero shots, with the denoiser and fewer samples.
- 1080p, 3–6 s shots. Render one test still, measure seconds per frame, then set the budget.
- Headless: `blender -b --factory-startup --python build.py -- MODE OUT [F0 F1]`; absolute output paths; colours converted to linear 0–1; constant interpolation on every key [Finn W04/W08].

## Encode
- Master: H.264, CRF 16–18, `yuv420p`, `+faststart`.
- Upload copy: CRF 19–21 if size matters.
- Audio: see `audio.md`.
