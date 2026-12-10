# Blender plan (draft): pulasa-fish

Style: `styles/lacquer-toy-3d/STYLE.md`. 1080×1920, 30 fps, Eevee. Shot lengths come from the timeline after `align`; the seconds below are estimates.
This plan feeds the `storyboard` step (shots.json + look stills for Gate 2). Build order per shot, from Finn's G01: assets and layout → materials → lighting → camera → animation → finish, then one test still before any render.
No maps with borders: the whole story plays on one river diorama with painted place signs.

## Toy library (`toys.blend`, build first)
| Toy | Build | Notes |
|---|---|---|
| Hilsa (the hero) | Turned spindle body (lathe profile, Screw modifier) squashed to 45% in Y, forked tail of two flattened cones, fin discs, painted dot eye, brow line and a small smile decal | Ivory lacquer with an indigo back stripe. Swims with a sine wag on the tail bone-free (shape key), never a realistic fish |
| Crab | Lac-red half-sphere shell, six peg legs, two cone claws, eyes on stalks | Mocker in L5. Waves one claw on "Wrong" |
| Fishermen ×6 | Turned peg bodies, towel turbans (torus stack), lungi as a turned skirt, painted faces | Leaf green, turmeric, indigo, lac red so each reads alone |
| Nets | Subdivided plane with a Wireframe modifier, ivory cord material, cast in an arc by a shape key | No cloth sim |
| Country boats ×3 | Turned hull halves, wood with an indigo rim, a pole | Rock on a sine curve |
| Fan props | Turmeric garlands (torus chains of small spheres), a painted "WELCOME" card banner | Generic fan crowd, no film star, no film names or posters |
| River diorama | Long glossy plane on the board, curved like the delta; a shader mix from indigo to mud (wood #C89B6D darkened) driven by one keyframed value | Turned ripple rings slide downstream; flow is faked, no fluid sim |
| Bay of Bengal | Indigo glossy plane at the board's end with a sine-displaced surface | Painted card label "Bay of Bengal" |
| Place signs | Painted toy signposts: "Godavari mouth", "Yanam (Puducherry)", "Dowleswaram" | Signs only, never a map outline |
| Barrage | A row of 12 turned stone piers (ivory with grain) joined by gate slabs; a thin animated spill sheet over the top | Dowleswaram; the end of her road |
| Eggs | Geometry-nodes instances of tiny ivory beads drifting in a soft cloud | L11 |
| Name card | A painted card "ILASA" on a spindle that flips 180° to "PULASA" | L3, L13 |
| Price board | Flip-digit toy board, "₹20,000" | L2 |
| Spice gag | A tiny turned salt shaker and a chilli-red puff of beads that orbit the fish | L12 joke |
| Scale | A brass toy balance: the fish on one pan, a small black-bead and gold-disc chain on the other | L14; the saying, told warmly, no person pawning anything on screen |

## Shots
| # | Line | Est. s | Set and action | Camera |
|---|---|---|---|---|
| 1 | L1 | 4.5 | Riverbank at night-blue dusk: six fishermen with garlands and a "WELCOME" banner crane their necks at the water; the hilsa's fin cuts a ripple on "fish" | Starts macro on a garland, pulls back along the crowd (arrival 0.4 s) |
| 2 | L2 | 3.7 | The price board flips to "₹20,000" on "thousand"; one fisherman's jaw decal drops | Macro on the digits → whip to the face |
| 3 | L3 | 3.5 | Open sea: the hilsa swims among turned ripple rings; the "ILASA" card pops up beside her on "Ilasa" | Tracking alongside, slight roll |
| 4 | L4 | 3.8 | The river plane's colour sweeps from indigo to mud brown; the hilsa turns her nose towards the river mouth on "towards" | Wide, 10° orbit, then push to her face |
| 5 | L5 | 3.9 | The crab on a rock points back at the sea and yells (tilt-talk) | Low, crab's eye level, quick push |
| 6 | L6 | 3.7 | The hilsa ignores him and swims into the brown current; a tiny garland appears on her (wedding gag) on "wedding" | Follow from behind, then side |
| 7 | L7 | 2.6 | River mouth: two boats, nets arc over the water; she slips under one | Top-down, rotating 15° |
| 8 | L8 | 4.1 | The "Yanam (Puducherry)" signpost spins in; more nets crowd the frame on "thicker" | Side truck past the sign |
| 9 | L9 | 5.5 | The barrage rises out of the haze; fishermen line its top with nets ready | Crane up from water level to the barrage top |
| 10 | L10 | 3.6 | The hilsa stops and looks straight at the lens; a question-mark ripple ring | Face, slow push |
| 11 | L11 | 4.3 | Cutaway: a cloud of ivory egg beads blooms around her on "eggs"; the river bed reads as a soft cradle on "nursery" | Macro → wide pull |
| 12 | L12 | 4.7 | A split river: salt-blue half and mud-brown half; she crosses the line and her lacquer warms a shade; the salt shaker and chilli puff orbit her on "seasons" | Side truck across the split |
| 13 | L13 | 3.0 | The name card flips from "ILASA" to "PULASA" on "Pulasa" | Macro on the card, snap arrival |
| 14 | L14 | 3.7 | The brass scale tips back and forth between the fish and the chain | Two-shot of the pans, slow orbit |
| 15 | L15 | 3.6 | Back to shot 1's riverbank: the fans lift their garlands again; ends on the frame-1 composition for the loop | Ends on the frame-1 framing |

## Render notes
- One test still per shot at quarter size, then full-size stills of shots 1, 4, 9 and 13 for Gate 2.
- The river colour change and the spill over the barrage are shader and shape-key animations, no simulation.
- Net instances and the egg cloud are the heaviest; test shot 11 first and lower the bead count if a frame goes over 3 s.
- Captions, sound and the mix are added in Remotion, not Blender. Hindi re-voice uses the same renders.
