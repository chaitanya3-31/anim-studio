# Blender plan (draft): cotton-milk-statue

Style: `styles/lacquer-toy-3d/STYLE.md`. 1080×1920, 30 fps, Eevee. Shot lengths come from the timeline after `align`; the seconds below are estimates.
This plan feeds the `storyboard` step (shots.json + look stills for Gate 2). Build order per shot, from Finn's G01: assets and layout → materials → lighting → camera → animation → finish, then one test still before any render.

## Toy library (`toys.blend`, build first)
| Toy | Build | Notes |
|---|---|---|
| Farmer ×4 | Turned peg body (lathe profile, Screw modifier), sphere head, turban as a torus stack, painted face decals | Lac red, turmeric, leaf green, indigo turbans so each reads alone |
| Engineer | Peg body in a red coat, a white sola topi (half-sphere plus a brim disc), side-whisker decals | Name tag "Arthur Cotton" appears only in L16 |
| Juniors ×2 | Smaller pegs, same coat in a lighter red | |
| Statue | The engineer toy scaled 1.6×, ivory lacquer, on a turned plinth | |
| Milk pour | A bezier tube with an animated end, ivory glossy material, plus a small splash crown of 8 spheres | No fluid sim |
| River | Glossy indigo plane with turned ripple rings sliding down the river | Flood = plane scale Z up and colour toward muddy brown; dry = plane scaled down, cracked tile texture shows |
| Anicut | 4 long turned-stone blocks (ivory with grain) that slide in one by one | |
| Fields | Square tiles that tween from cracked brown to leaf green (colour attribute animation) | |
| Canals | Thin indigo strips that grow along curves (geometry nodes "trim curve") | |
| Rice bowl | Giant lac-red bowl heaped with ivory rice grains (instanced) set on the delta | Hyperbole shot |
| Letter | Paper card with a red stamp: "SANCTIONED: 1 ENGINEER, 2 JUNIORS", plus a small "illustrative" tag | Invented document; label it (policy) |
| Football pitches | 30 flat green turned discs in a row beside the wall | Joke visual |

## Shots
| # | Line | Est. s | Set and action | Camera | Motion layers |
|---|---|---|---|---|---|
| 1 | L1 | 3.6 | Village square; 4 farmers tip brass pots, milk pours over the statue on "milk" | Starts macro on the milk splash, pulls back to the statue (arrival 0.4 s) | action, reactors, props, parallax |
| 2 | L2 | 3.8 | River diorama: "drowning", the river swells over the fields; "ignoring", it shrinks and cracks | Wide, slow 8° orbit | environment, props, parallax |
| 3 | L3 | 3.9 | Farmers hop back from the flood, then stand on cracked earth; an empty rice pot tips over on "famine" | Low and wide, push-in | action, faces, props |
| 4 | L4 | 4.3 | The engineer unrolls a plan on a desk; a ghost wall draws across the river on "wall" | Macro on the plan → rise up to the river | action, props, parallax |
| 5 | L5 | 3.0 | The engineer writes; "6 engineers" and "2,000 masons" counters pop up as toy signs | Face, push-in 0.3%/frame | faces, props |
| 6 | L6 | 4.3 | The letter slaps down with its stamp; 1 engineer and 2 juniors hop in beside a wall as long as 30 pitch discs | Whip pull-back to a very wide shot (the joke lands on "pitches") | action, reactors, props |
| 7 | L7 | 1.3 | The engineer puts his topi on and turns to the river | Face, quick push | faces, body |
| 8 | L8 | 4.9 | Block 1 slides in; flood water rushes through the gaps on "gaps" | Side tracking shot | action, environment, parallax |
| 9 | L9 | 2.2 | Blocks 2 and 3 land on "two" and "three", with a dust puff each | Three snap arrivals, macro | action, props |
| 10 | L10 | 2.6 | Block 4 seals; the water level behind the wall rises; a "1852" toy sign spins in | Crane up | action, environment |
| 11 | L11 | 3.0 | A farmer looks up at a cloudless sky and shrugs (tilt-talk) | Face, slight roll | faces, body, environment |
| 12 | L12 | 4.0 | Cutaway diorama (a cross-section): water rises behind the wall and spills into a canal mouth instead of running to a toy sea | Side cross-section, slow truck | action, environment |
| 13 | L13 | 3.3 | Canals grow across the delta and climb to fields on a raised step; "25 ft" marker | Top-down, rotating 15° | environment, props, parallax |
| 14 | L14 | 3.5 | Tiles flip brown → green in a wave; the giant rice bowl drops onto the delta on "bowl" | Pull out to the widest shot | environment, props, reactors |
| 15 | L15 | 1.8 | A generic retiring toy gets a tiny coin bag (gag) | Face | action, faces |
| 16 | L16 | 4.4 | Back to the square: milk pours, the name tag "Sir Arthur Cotton" swings on "Cotton"; matches frame 1 for the loop | Ends on the frame-1 composition | action, reactors, parallax |

## Render notes
- One test still per shot at quarter size, then one full-size still of shots 1, 6, 12 and 14 for Gate 2.
- Expected Eevee time on a 16 GB Apple Silicon Mac: measure shot 1 first, then scale. Target under 3 s per frame.
- Captions, sound and the mix are added in Remotion, not Blender.
