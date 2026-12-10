# Blender plan (draft): lepakshi-hanging-pillar

Style: `styles/lacquer-toy-3d/STYLE.md`. 1080×1920, 30 fps, Eevee. Shot lengths come from the timeline after `align`; the seconds below are estimates.
This plan feeds the `storyboard` step (shots.json + look stills for Gate 2). Build order per shot, from Finn's G01: assets and layout → materials → lighting → camera → animation → finish, then one test still before any render.

**Respect rules for every shot:** no deity, no shrine interior, no Nandi. The pillars carry floral and geometric panels only, never figures. Visitors are kind and curious; the jokes are about the pillar, the cloth and the guesses, never about the people who pass a cloth for good fortune. Legend shots sit inside a sepia story-card frame with a small "they say" tag.

## Toy library (`toys.blend`, build first)
| Toy | Build | Notes |
|---|---|---|
| Hero pillar | Square base block, tiered turned rings, a shaft of bevelled boxes with floral relief insets (boolean-free: inset faces + bevel), ivory-grey lacquer, roughness 0.3. The base sits 4 mm above the floor on three corners and touches on one | The one corner is the whole story: model it exactly |
| Neighbour pillars ×11 | Same pillar without the gap (Array), fading into haze behind | We show some, not all 70 |
| Roof slab | Long bevelled slab with a painted underside pattern, resting on the neighbours | |
| Floor | Large stone tiles (bevelled boxes) in wood-grey with a soft gloss | |
| Tea glass gag | A tiny ivory "cutting chai" glass with turmeric tea and two steam curls, set beside the hero pillar's base | Joke L4 |
| Engineer (legend) | Peg toy in a khaki coat with a white sola topi (half-sphere + brim disc) and a crowbar (thin cylinder); no name tag | Legend figure, inside the story-card frame |
| Visitors ×3 | Peg toys in turmeric, leaf green and indigo, with a kneeling pose (tilt plus a lowered body) | Generic, warm faces |
| Cloths | Handkerchief (thin plane), sheet of paper (thin plane, ivory), long dupatta (plane with a curve-deform along a path) | Animated meshes, no cloth sim |
| Bus gag | A turned lac-red toy bus; the dupatta wraps round it twice | Joke L10 |
| Ballerina gag | A peg ballerina with a turned tutu disc, rising onto one toe beside the pillar | Joke L13 |
| Guess cards | Two painted toy signs: "showpiece?" held by two builder pegs, "earthquake?" on a board that shakes | Both carry a "?" so they read as guesses |
| Place sign | Painted toy sign "Lepakshi · Sri Sathya Sai district" | No map |

## Shots
| # | Line | Est. s | Set and action | Camera | Motion layers |
|---|---|---|---|---|---|
| 1 | L1 | 4.2 | A visitor's hands slide a scarf under the hero pillar's base, already moving at frame 0 | Starts floor-level macro on the gap, rises along the pillar (arrival 0.4 s) | action, props, parallax |
| 2 | L2 | 5.0 | Pull out to the hall: 11 neighbour pillars and the roof; a "70" counter ticks past the rows; the place sign swings in on "Lepakshi" | Crane up and back | environment, props |
| 3 | L3 | 4.6 | The neighbours give a tiny proud bob in turn (no faces); the roof sits on them | Slow lateral truck along the row | environment, parallax |
| 4 | L4 | 3.4 | The tea glass steams beside the hero pillar on "tea"; a "since the 1500s" toy sign | Push-in to the base | props |
| 5 | L5 | 4.6 | Story-card frame: the engineer arrives, wedges the crowbar, heaves on "move" | Side, slight Dutch angle | action, faces |
| 6 | L6 | 3.6 | The pillar shifts 2 mm with a dust puff; the engineer freezes, puts the crowbar down, tiptoes away on "alone" | Face, then pull-back | action, faces, reactors |
| 7 | L7 | 1.8 | Back to today: the hero pillar, still, warm light | Slow orbit 10° | environment |
| 8 | L8 | 2.6 | Morning light: a visitor slides a handkerchief through | Floor-level, tracking with the cloth | action, props |
| 9 | L9 | 2.2 | Noon light: a sheet of paper slides through | Same angle, light shifts | action, props |
| 10 | L10 | 2.8 | Evening light: a dupatta slides through and keeps coming, wrapping the toy bus on "bus" | Whip pull-back to a wide shot | action, props, reactors |
| 11 | L11 | 3.0 | Each cloth stops at the same corner and bunches up on "corner" | Macro, rack focus to the corner | props |
| 12 | L12 | 3.8 | X-ray style cutaway: the base turns translucent; three corners glow with a gap, one corner glows red where it touches | Side cross-section, slow truck | props, environment |
| 13 | L13 | 3.8 | The ballerina rises onto one toe beside the pillar, matching its corner on "tiptoe" | Low angle, slight roll | action, reactors |
| 14 | L14 | 4.8 | The "showpiece?" sign pops up on "showpiece"; the "earthquake?" board shakes on "earthquake"; a builder peg shrugs on "slip" | Two quick arrivals, then a wide | props, reactors |
| 15 | L15 | 4.8 | A visitor kneels and slides a scarf under the base; matches frame 1 for the loop | Ends on the frame-1 composition | action, props, parallax |

## Render notes
- One test still per shot at quarter size, then one full-size still of shots 1, 10, 12 and 13 for Gate 2.
- Expected Eevee time on a 16 GB Apple Silicon Mac: measure shot 2 first (most pillars and haze), then scale. Target under 3 s per frame.
- The gap must read on a phone: keep it at least 6 px tall at 1080×1920 in shots 1, 11 and 15 (cheat the scale if needed).
- Captions, sound and the mix are added in Remotion, not Blender.
