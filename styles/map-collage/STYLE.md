# Style: map-collage

Status: draft. Starting values come from the Trey/Bruce kits; change palette and type before launch so the look is ours.
Lanes: maps (also explainer beats that need places).

## Look in one line
An engraved paper map that the camera flies over, with halftone cut-outs, a yellow paint accent, marker ink and paper tags slapped on.

## Rules
- Palette (`tokens.json`): warm paper board, near-black ink, one yellow accent. Never a dark background. No other colours except a red marker for emphasis.
- Map: coast-parallel ripple lines at 8/19/32/48 px, sea wave lines every 22 px, land hatching every 22 px, cross-hatching every 13 px on the featured region [Bruce kit].
- Cut-outs: halftone 45° dot screen applied **at final on-screen size**, white scissor edge, soft drop shadow (5, 7) px.
- Motion: everything boils ±1.5 px / ±0.4° every 8 frames; pieces slap in (1.1 → 0.98 → 1.0), never fade.
- Camera: `doctrine/camera.md` → Maps. Shots are lon/lat boxes to fit.
- Text: serif labels on the map, marker handwriting for notes, typewriter tags. Labels are separate layers per language, never baked into the map image.
- Captions: none.

## Bans
Dark backgrounds, photos of real people, brand logos, invented facts, any frame where nothing moves.

## Build
- **Now (16:9 English):** `vendor/map-collage/` (Bruce) can render as-is after fixes: video length from the audio, Whisper word times, `PYTHONHASHSEED=0`, halftone after resize.
- **Target (Remotion, 9:16 + 16:9, Hindi):**
  - Python asset baker (port of `atlas.py`, `figures.py`, `lib.cutout`) outputs map tiles per zoom level, `map.json` (projection constants), and cut-out PNGs.
  - Remotion draws: tiles moved by the camera, SVG borders and region fills (multiply blend, animated sweep), per-language labels, ink via stroke-dashoffset with 3 pre-jittered variants, tags, stamps, ransom letters split by grapheme.
  - Establishing dives can use Theo's three.js globe (`vendor/theo/history-i-guess/`, `globe.js`, NASA textures with no political borders).
- **Data:** Natural Earth India point-of-view boundaries; 10m admin-1 for Indian states; check Andaman & Nicobar and Lakshadweep are drawn.
- **Hindi:** Tiro Devanagari Hindi for labels, Kalam for marker notes, Rozha One for ransom letters; no letter-spacing.

## Measured from
Trey/Bruce kit constants. Re-measure with `new-style` before launch.
