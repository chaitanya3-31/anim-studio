# Blender plan (draft): uppada-sea-village

Style: `styles/lacquer-toy-3d/STYLE.md`. 1080×1920, 30 fps, Eevee. Shot lengths come from the timeline after `align`; the seconds below are estimates.
This plan feeds the `storyboard` step (shots.json + look stills for Gate 2). Build order per shot, from Finn's G01: assets and layout → materials → lighting → camera → animation → finish, then one test still before any render.
Tone: warm and serious. Light jokes land on the sea, the sand and the river, never on the families. No maps with borders: one shore diorama with painted place signs.

## Toy library (`toys.blend`, build first)
| Toy | Build | Notes |
|---|---|---|
| Family ×4 | Turned peg bodies (two adults, a child, a grandmother), sphere heads, painted faces; a towel turban and a sari-drape made from a turned cone | Generic and unnamed. Calm faces; no crying decals |
| Key | Brass-lacquer key: torus bow, cylinder shaft, two box teeth, on a thread loop | Hero prop of L1 and L18 |
| Houses ×3 | Turned box-houses with a sloped tile roof (array of half-cylinders), lac-red door, ivory walls | House 1 and 2 sink and tilt; house 3 stands back from the waves |
| Shore | A strip of sand tiles (bevelled cubes, turmeric-ivory) along the board edge | Erosion is faked: tiles drop 2 cm, shrink and fade under the water plane one by one (keyframed, seeded order). No simulation |
| Sea | Glossy indigo plane with a sine-displaced surface and turned ivory foam rings that roll onto the shore | A slow "push" keyframe moves the waterline inland across shots |
| Geotubes | A row of long capsules (cylinder + hemisphere caps), sandy grey lacquer, with a painted toy sign "THIS FAR, AND NO FURTHER" and a small "illustrative" tag | L5–L8; split open by a shape key and slump |
| Cyclone | A turned indigo spiral cone spinning over the sea, rain as falling ivory beads (instanced) | Stylised, not scary |
| Snail | A turned snail with a turmeric shell and a "NO DAYS OFF" tiny sign | L4 joke |
| River | A glossy plane coming from the back of the board, with sand beads (instanced) riding it like a conveyor | L14–L15 |
| Postman | A turned postman toy with an indigo cap and a sand sack | Rides the river in L14; stopped at the dam in L15 |
| Dam | A grey turned wall across the river, with a pile of sand sacks behind it | Generic dam, unnamed |
| Hope Island | A long curved sand arm (a curve with bevel depth, turmeric-ivory) with turned palm trees; painted sign "Hope Island" | Wave rings bend around its tip and steer onto Uppada (rings follow a curve path) |
| Place signs | Painted signposts "Uppada", "Kakinada", "Godavari" | Signs only, never a map outline |
| Temple | A small generic turned temple (stepped tower of stacked discs), ivory and lac red | Shown with respect: far away in the shallows, ripples around it, never broken on screen |
| Acre tiles | A field of 127 small green-and-sand tiles | L17: they slip under the water plane in a slow wave |

## Shots
| # | Line | Est. s | Set and action | Camera |
|---|---|---|---|---|
| 1 | L1 | 4.6 | Macro on the brass key in a toy hand; behind it, out of focus, a house stands in the waves; focus racks to the house on "sea" | Starts macro on the key, rack focus and slow pull back (arrival 0.4 s) |
| 2 | L2 | 3.3 | The village diorama: boats on the sand, the "Uppada" sign spins in on "Uppada", the "Kakinada" sign far off | Wide, 8° orbit |
| 3 | L3 | 5.0 | A measuring tape unrolls along the shore; a row of sand tiles drops under the water on "metres"; a "1.23 m a year" toy sign | Low, side tracking along the shore |
| 4 | L4 | 3.0 | The snail crawls beside the waterline; the water edges past it | Macro, push-in |
| 5 | L5 | 3.6 | The geotubes roll into place along the shore on "sausages"; a "2010" sign | Crane down onto the row |
| 6 | L6 | 2.8 | The painted sign plants itself in front of the tubes (tilt-talk wobble) | Face-on to the sign, quick push |
| 7 | L7 | 2.2 | Far out at sea, the cyclone cone spins up on "cyclones" | Slow pull back to show it |
| 8 | L8 | 3.4 | The cyclone passes; tubes split and slump on "tear"; "2016" then "2019" signs flick by | Side tracking, slight shake (3 px) |
| 9 | L9 | 2.5 | The family stands beside house 1; it tilts and sinks on "first" | Wide two-shot |
| 10 | L10 | 1.5 | Cut to house 2, further back; it tilts and sinks on "second" | Snap arrival, same framing |
| 11 | L11 | 1.8 | The family steps up onto the porch of house 3; the child hangs the key on a nail | Push-in to faces |
| 12 | L12 | 4.5 | A big slab of shore tiles slides under at once; a "2017–18: about 26 m" sign | Crane up to a wide top-down |
| 13 | L13 | 3.4 | The grandmother looks out at the waves; a wave ring rolls in with a "chomp" shape key on "biting" | Face, slight roll |
| 14 | L14 | 3.1 | The river conveyor: the postman rides a sand sack down to the beach and tips it out on "postman" | Tracking alongside |
| 15 | L15 | 3.9 | The dam slides down across the river; the postman bumps into it on "dams"; the sand pile behind it grows; the beach sand halves on "half" | Wide, slow 10° orbit |
| 16 | L16 | 4.0 | Hope Island's sand arm grows out; wave rings bend around its tip and steer onto Uppada on "bends" | Top-down, rotating 15° |
| 17 | L17 | 6.0 | The acre tiles slip under in a slow wave; the small temple stands in the far shallows on "temple" | Pull out to the widest shot, then a slow drift |
| 18 | L18 | 3.7 | Back to the key in a hand, the house in the sea behind; matches frame 1 for the loop | Ends on the frame-1 composition |

## Render notes
- One test still per shot at quarter size, then full-size stills of shots 1, 12, 16 and 17 for Gate 2.
- All erosion, waves and the cyclone are keyframed meshes and shaders (seeded tile order); no fluid or cloth simulation.
- Shot 17 (127 tiles plus the sea surface) is the heaviest; test it first and keep under 3 s a frame.
- Captions, sound and the mix are added in Remotion, not Blender. Hindi re-voice uses the same renders.
