# Blender plan (draft): well-pebble

Style: `styles/lacquer-toy-3d/STYLE.md`. 1080×1920, 30 fps, Eevee. Shot lengths come from the timeline after `align`; the seconds below are estimates from the Telugu script (lead language).
This plan feeds the `storyboard` step (shots.json + look stills for Gate 2). Build order per shot, from Finn's G01: assets and layout → materials → lighting → camera → animation → finish, then one test still before any render.

**Rules for this video.**
Fiction: a small "కథ / कहानी" tag sits top-left for the first 3 s. Safety: the well has a waist-high wall and the boy never leans over it; he reaches out an arm from behind the wall. The phone shows a plain stopwatch face, no brand, no real app.

## Toy library (`toys.blend`, build first)
| Toy | Build | Notes |
|---|---|---|
| Chinna | Small turned peg, leaf-green shirt, a cap (half-sphere with a brim), painted face decals | One arm prop that reaches over the wall |
| Rope seller | Peg with a thick rope coil (torus stack) over one shoulder, a moustache decal | Tilt-talk when he scoffs |
| Villagers ×6 | Simple pegs in four colours | They lean in and hold their breath together (a 4-frame squash) |
| Well | A ring of ivory turned-stone blocks with a pulley frame; a second version cut in half to show the shaft and the water | The cutaway is used for every falling shot |
| Pebbles ×3 | Small grey spheres, slightly uneven | Animated on a ½gt² curve: use the real numbers, at 30 fps |
| Phone | A flat rounded box with an emissive stopwatch face; the digits are a texture strip (2.1, 1.9, 2.0) | No logo |
| Frog | A leaf-green half-sphere with two eye spheres on a floating leaf disc | Hops on the third splash, holds a tiny paper |
| String and stone | A thin curve with a stone on the end and a knot every metre | Goes slack at the water |
| Depth pole | A turned pole beside the cutaway shaft with a band every 5 m, labelled 5, 10, 15, 20 | Explanation shots |
| Rope coils | A huge 60 m torus stack and a modest 25 m one, with price tags (illustrative) | Before and after |

## Shots
| # | Line | Est. s | Set and action | Camera |
|---|---|---|---|---|
| 1 | L1 | 4.8 | A pebble leaves a small hand over the well wall and falls down the cutaway shaft; the whole village leans in | Starts macro on the fingers opening, then races down the shaft with the pebble |
| 2 | L2 | 4.3 | The old well with a frayed, snapped rope on its pulley; villagers shrug at each other | Slow orbit round the well |
| 3 | L3 | 5.2 | The rope seller unrolls a giant "60 m" coil that keeps rolling out of frame; a basket of vegetables shrinks on a balance toy | Wide, following the coil as it rolls |
| 4 | L4 | 3.5 | Chinna picks a pebble off the ground and taps the phone; a stopwatch face lights up | Macro on the phone face |
| 5 | L5 | 3.0 | The rope seller laughs; a tiny cricket-scoreboard toy pops over the phone | Face, tilt-talk |
| 6 | L6 | 4.8 | Drop one: the cutaway shaft, the pebble falls, the village squashes down holding its breath, splash, the phone shows 2.1 | Split: the shaft on the left, the phone on the right |
| 7 | L7 | 2.2 | Drop two: same framing, faster cut, 1.9 | Same split, tighter |
| 8 | L8 | 3.9 | Drop three: 2.0; the frog on its leaf holds up a tiny complaint paper | Same split, then a snap to the frog |
| 9 | L9 | 3.5 | Chinna holds up both hands: a "20 m" sign, then a "25" sign beside the small coil | Face, push-in |
| 10 | L10 | 3.9 | Two villagers lower the knotted string hand over hand; the knots count past a marker | Side-on at the wall, then down the shaft |
| 11 | L11 | 2.6 | The string goes slack just before the 20 knot; the rope seller's jaw decal drops | Macro on the slack string, then his face |
| 12 | L12 | 2.6 | Freeze on a pebble in mid-air; a question mark toy pops beside it | Macro, pebble centred |
| 13 | L13 | 6.1 | The depth pole beside the shaft: the pebble passes the 5 m band at one tick and the 20 m band at two ticks of a big clock hand | Tall vertical frame, slow tilt down with the pebble |
| 14 | L14 | 5.2 | A boulder and a pebble fall side by side down two shafts and splash on the same tick | Locked split, both shafts |
| 15 | L15 | 5.2 | The depth pole turns into a tape measure that was inside the well all along; a small "gravity" label hangs on it | Pull up and out of the shaft |
| 16 | L16 | 3.5 | The village carries off the small 25 m coil; the vegetable basket on the balance toy fills back up | Wide, light and quick |
| 17 | L17 | 2.6 | Behind a pillar, the rope seller taps a phone; a tiny stopwatch face glows on it | Sneaky over-the-shoulder |
| 18 | L18 | 4.3 | Another well, another crowd; a small hand opens over the wall and one pebble falls; matches frame 1 | Ends on the fingers opening, the frame-1 composition |

## Render notes
- One test still per shot at quarter size, then full-size stills of shots 1, 6 and 13 for Gate 2.
- The fall must be honest: 19.6 m in 2.0 s on the real curve, so the pebble visibly speeds up. Don't ease it by eye.
- The splash sound lands on the anchor word ("plop" / "బుడుంగ్" / "छपाक") from the timeline.
- Price tags on the rope coils are invented; label them illustrative (`doctrine/policy.md`).
- Captions, sound and the mix are added in Remotion, not Blender.
