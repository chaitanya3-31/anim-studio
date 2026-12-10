# Blender plan (draft): subbarow-forgotten-scientist

Style: `styles/lacquer-toy-3d/STYLE.md`. 1080×1920, 30 fps, Eevee. Seconds are estimates until `align`.
Build order per shot (Finn G01): assets and layout → materials → lighting → camera → animation → finish, then one test still before any render.

**Rules for this video.** The scientist is a generic turned toy with a name tag; no likeness of the real man. Harvard, Lederle and the 1950 magazine are generic toy buildings and objects with no crests, logos or real mastheads. The death is stated, not shown (a desk lamp goes out). Nothing medical is gory: no needles, blood or sick children on screen. Patients appear only as a row of small toys who stand up.

## Toy library (`toys.blend`, build first)
| Toy | Build | Notes |
|---|---|---|
| Scientist | Slim turned peg body in indigo, an ivory lab-coat shell (a lathe profile over the body), sphere head, round spectacles (two torus rings plus a bridge), a calm brow decal | Name tag "Yellapragada Subbarow" hidden until L15 |
| Night-porter kit | A turned mop (cylinder plus a fringe of 20 thin capsules), a tin bucket (open cylinder), a bedpan (flattened turned bowl with a handle) | Swaps onto the scientist in L1, L4 and L16 |
| Hospital corridor | Long ivory floor tile, turned wall lamps, a clock disc on the wall, a window card with a moon and stars | Night set; the mop leaves a glossy wet stripe (roughness 0.05) |
| University building | Generic brick-red card front with four turned ivory columns and a dome; no crest | Day set; doors open on "Harvard" |
| Professor | Older peg with a grey moustache decal and waistcoat | Generic, unnamed |
| Home diorama | A small Andhra house (turned walls, a palm tree of leaf cards), two small lamps on the step | L3: the two lamps dim together on "two". No people shown ill |
| Pillow | A plump rounded cube with a face decal holding a tiny "MISSING" poster | L4 gag |
| Muscle battery | A turned toy runner whose leg holds a glossy turmeric capsule labelled "ATP" that drains and refills; a tiny turned bus pulling away | L5: runner sprints after the bus |
| Door | A tall door with a brass plaque "PERMANENT POST" (illustrative tag) that never opens; it slides shut by 2 cm on "permanent" | L6 |
| Suitcase | Turned box with straps | L7 |
| Drug-company lab | Generic long building card ("LABORATORIES", no company name) plus benches with flasks (turned glass, transmission 0.9) | Lederle is not named on screen |
| Folic-acid flask | Round flask whose liquid fills from empty with turmeric-yellow glossy material | L8 |
| Spinach mountain | Instanced leaf-green leaf cards piled into a hill; the top leaf leans back on a tiny deckchair on "relax" | L8 gag |
| Soil scoop | Turned wooden scoop of brown granules (instanced spheres) with a golden fuzz of 200 small glossy spheres growing on top | L9; emission 0.3 on the gold |
| Molecule twins | Two near-identical ball-and-stick toys (sphere atoms, cylinder bonds); the twin has one atom swapped for lac red and a painted villain moustache | L10 gag; a stylised shape, not an exact chemical diagram |
| Cell and lock | A big glossy sphere "cell" with a turned brass lock on its face; folic-acid key turns and the cell buds into two; the twin key sticks and the lock freezes with a small shake | L12 explanation prop |
| Medicine box | Plain ivory box with a lac-red stripe and the word "methotrexate" | No brand, no real packaging |
| Desk lamp | Turned brass lamp with an emissive bulb | L14: goes out on "stops" |
| Magazine | Generic 1950-style magazine card, no real masthead, the quote line on the cover, "illustrative" tag | L15 |

## Shots
| # | Line | Est. s | Set and action | Camera |
|---|---|---|---|---|
| 1 | L1 | 4.3 | Night corridor: the scientist mops, bucket and bedpan beside him; on "Harvard" the corridor wall slides away to reveal the university doors in daylight and he hops through, mop swapping for books | Frame 0 is already a macro on the mop and wet stripe, already pulling back; whip-pan to the doors |
| 2 | L2 | 4.5 | A turned steamer slides across a glossy sea from a palm-tree island card to a snowy city card; he steps off holding a framed degree, which a clerk's stamp turns into a student's cap on "student" | Side tracking along the sea, push-in on the stamp |
| 3 | L3 | 3.0 | Home diorama at dusk: the two step lamps dim together on "two" | Slow push-in, warm light drops 30% |
| 4 | L4 | 3.1 | His bed corner: the pillow alone holds up a tiny "MISSING" poster on "pillow" | Face on the pillow, quick push |
| 5 | L5 | 6.0 | Lab bench with the professor: a phosphorus colour test goes blue in a row of tubes; the scene opens into the toy runner, whose ATP capsule drains as he sprints after the tiny bus on "bus" | Macro on the tubes → crane up to the runner, tracking alongside |
| 6 | L6 | 2.3 | The "PERMANENT POST" door stays shut; he waits beside it, the clock spins | Locked symmetrical frame with a slow 3% push |
| 7 | L7 | 3.5 | He clicks the suitcase shut, hops onto a toy train that slides to the drug-company lab; the lab lights come on in a row on "company" | Tracking with the train, arrive on a wide |
| 8 | L8 | 5.5 | The flask fills turmeric-yellow on "folic"; cut to the spinach mountain, the top leaf reclines on "relax" | Macro on the flask, whip to a wide of the mountain |
| 9 | L9 | 5.1 | A scoop digs into a turned Missouri field; golden fuzz blooms on "golden"; a vial lights up on "antibiotic" | Low macro at soil level, rising with the scoop |
| 10 | L10 | 2.0 | The two molecule twins spin in side by side; the twin's moustache decal appears on "twins" | Snap arrival, 180° spin-in |
| 11 | L11 | 2.3 | A row of lab toys turn to the camera and tilt their heads | Quick push on the faces, slight roll |
| 12 | L12 | 4.3 | The cell-and-lock prop: the folic-acid key turns and the cell starts to bud on "grab"; the twin key slides in on "lock" and freezes the lock with a shake on "jams" | Macro on the lock, then pull back to the stopped cell |
| 13 | L13 | 2.8 | The medicine box drops onto a modern pharmacy shelf among other boxes; a "still in use" tag swings on "today" | Dolly along the shelf |
| 14 | L14 | 3.0 | His lab at night, empty chair, the desk lamp goes out on "stops"; a "1948" plaque | Locked frame with a slow 2% drift; no figure falls |
| 15 | L15 | 4.0 | The magazine card lands on a newsstand toy; his name tag flips face-up on "Subbarow" | Push-in on the cover, tilt to the tag |
| 16 | L16 | 2.5 | Back to the night corridor: the scientist mops the same wet stripe, matching frame 1; he looks up at camera on "mop" | Ends on the frame-1 composition for the loop |

## Render notes
- Test shot 12 (the lock) first: it carries the "Wait" explanation and must read at phone size with no words.
- Shot 14 is near-static by design. Keep the drift so it isn't a dead frame (≤4% dead frames).
- The degree-to-cap stamp in shot 2 is the only invented "document". Give it a small "illustrative" tag.
- One quarter-size test still per shot, then full-size stills of shots 1, 9, 12 and 16 for Gate 2. Target under 3 s per frame on the Mac.
- Captions, sound and the mix go in Remotion, not Blender.
