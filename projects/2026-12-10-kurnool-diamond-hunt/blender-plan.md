# Blender plan (draft): kurnool-diamond-hunt

Style: `styles/lacquer-toy-3d/STYLE.md`. 1080×1920, 30 fps, Eevee. Shot lengths come from the timeline after `align`; the seconds below are estimates.
This plan feeds the `storyboard` step (shots.json + look stills for Gate 2). Build order per shot, from Finn's G01: assets and layout → materials → lighting → camera → animation → finish, then one test still before any render.
One set does most of the work: "your field", a single tabletop diorama that fills up rain by rain. No maps; place names appear only on painted toy signs.

## Toy library (`toys.blend`, build first)
| Toy | Build | Notes |
|---|---|---|
| Your field (main set) | 60 × 40 cm board of black-soil tiles (ink-brown lacquer, roughness 0.28), 8 rows of seedlings (leaf-green cones on short stalks), turned boundary stones at the corners | Tiles carry a "wet" shader mix (roughness 0.1) for after-rain shots |
| You (field owner) | Turned peg body, sphere head, ivory towel as a torus on the head, painted face decals; holds a plough handle | Generic composite, no name tag. Expression swaps: calm, eyebrow-raise, squint |
| Plough + bullocks | Turned bullock pair (the craft's own family: barrel bodies, cone horns in lac red), a wooden plough beam | Bob preset while ploughing |
| Hunters ×24 | Instanced pegs in 6 colour sets, torso tilted 35° forward (bent at the hips), tiny hands behind backs or holding sticks | Instances on a path so they "walk" in rows; vary scale ±6% so the crowd doesn't look stamped |
| Neighbour gang ×3 | Pegs with umbrellas (half-sphere canopies on dowels) | First-rain arrivals |
| Tents ×6 | Half-cylinders and cones in turmeric, indigo and lac red, with a dowel pole and a tiny cooking pot | Second-rain arrivals; pop up with a squash |
| Wedding gag | A string of marigold torus beads between two tent poles, a small shamiana roof card | Lands on "wedding" |
| Traders ×2 | Pegs at a folding stool with a tiny balance scale and a cash box (closed, no money shown) | Third-rain arrivals; no prices anywhere |
| Sign | Painted card on a dowel: "PLEASE KEEP OFF THE CROP" with a crossed-footprint pictogram | English plus pictogram; no Telugu text unless a native speaker checks it |
| Railway station gag | A tiny platform card with a station sign "YOUR FIELD JN." and a departures board | Joke visual, clearly a toy |
| Rain cloud | Cluster of 9 ivory spheres; rain as 200 thin indigo cylinders falling on a looped offset | No particle or fluid sim |
| Soil cutaway | The field board split as a cross-section: 3 stacked slabs (light topsoil, mid, dark), tiny glossy stones (icospheres, clear glass, bloom) embedded in the lower slab | The top slabs slide off on "washes" |
| Blanket gag | A quilted plane (shape keys, no cloth sim) in turmeric-and-indigo checks, pulled off the field by a toy cloud with stubby arms | Lands on "blanket" |
| Keys gag | A ring of 3 turned keys dropping onto the field from above | Top-down shot only |
| Farmer (payoff) | Peg in a lac-red sari shape (turned cone skirt, draped band), sphere head, plough and bullocks | Real reported person, unnamed: no name tag, no likeness |
| Found stone | One clear glass icosphere, 4 mm at toy scale, with a small bloom glint | Never shown with a price |
| Sun | A turmeric disc with turned rays on a dowel at the backdrop's edge, plus the warm key light | The glint on "sun" is a light flare keyed to the anchor |

## Shots
| # | Line | Est. s | Set and action | Camera | Motion layers |
|---|---|---|---|---|---|
| 1 | L1 | 3.3 | The field full of bent-over hunters walking slow rows, all heads down; wet soil glistens | Already moving at frame 0: low and wide, trucking along the rows; second beat at 2.5 s: one hunter stops and peers | action, reactors, parallax |
| 2 | L2 | 3.3 | Top-down: the whole crowd bent over; on "keys" a toy key ring drops into frame | Crane up to top-down, slow 10° rotation | action, props |
| 3 | L3 | 5.1 | The crowd fades to an empty field; "you" stand at the edge with the plough; a sign spins in: "Tuggali, 2021: 3 diamonds in 48 hours (reported)" | Push in from wide to "you" (arrival 0.4 s) | faces, props, environment |
| 4 | L4 | 3.8 | Dawn light; the rain cloud rolls off; strangers' heads pop up over the boundary stones on "breakfast" while "you" hold a steel tumbler | Face of "you", then whip to the boundary | action, reactors, environment |
| 5 | L5 | 2.5 | A railway-platform card slides in beside the seedlings; hunters stream through the rows like commuters | Side tracking, fast | action, props, parallax |
| 6 | L6 | 2.0 | One hunter tilt-talks at "you", tiptoeing between rows; on "mostly" his foot lands on a seedling | Two-shot, slight push | faces, action |
| 7 | L7 | 2.2 | "You" hammer the sign into the soil, turn and push the plough on | Face, then follow the plough | action, faces, body |
| 8 | L8 | 1.4 | Rain 1: the neighbour gang arrives under umbrellas | Quick snap arrival, macro | action, environment |
| 9 | L9 | 4.6 | Rain 2: tents pop up one by one along the field; the marigold string drapes between poles on "wedding"; "you" peer from behind the plough | Lateral dolly along the tents | action, props, reactors |
| 10 | L10 | 3.8 | Rain 3: traders unfold stools beside the tents and set out a tiny balance scale | Push in to the scale | action, props |
| 11 | L11 | 3.8 | Dusk: hunters straighten up one by one, holding their backs, and trudge off with empty hands | Slow pull-back to wide | faces, body, environment |
| 12 | L12 | 2.2 | "You" look up at a rain cloud, then down at the soil, squinting | Face, slight roll | faces, environment |
| 13 | L13 | 6.1 | Cutaway of the field: rain falls, the top slab slides off on "washes", a stone is left on the surface; the sun disc flares on "sun" and the stone glints | Side cross-section, slow truck, then macro on the glint | action, environment, props |
| 14 | L14 | 3.3 | The cloud with stubby arms pulls the quilt off the field like a bedsheet | Wide, slight orbit | action, props |
| 15 | L15 | 3.5 | Montage of toy farm workers in rows (weeding, carrying a basket), each lit by a soft rim | Pan across, a new arrival every 1.2 s | action, parallax |
| 16 | L16 | 4.0 | The farmer behind her bullocks; the plough share turns a clod and a stone glints on "turns"; she bends to pick it up; "2025 (reported)" sign | Follows the plough, then macro on the glint | action, faces, props |
| 17 | L17 | 3.8 | Pull out: around her field, the crowd of bent-over hunters keeps walking the rows | Crane out to the frame-1 composition for the loop | action, reactors, parallax |

## Render notes
- One test still per shot at quarter size, then one full-size still of shots 1, 9, 13 and 16 for Gate 2.
- The crowd is instances on curves: keep it under 30 hunters per shot so Eevee stays under 3 s per frame. Measure shot 1 first.
- Rain is animated geometry, not a sim. Wet soil is a roughness change, not a displacement.
- No rupee amounts appear anywhere: not on signs, scales or cash boxes (channel ban on get-rich framing).
- Captions, sound and the mix are added in Remotion, not Blender.
