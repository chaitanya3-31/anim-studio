# Blender plan (draft): rrr-heroes-never-met

Style: `styles/lacquer-toy-3d/STYLE.md`. 1080×1920, 30 fps, Eevee. Seconds are estimates until `align`.
Build order per shot (Finn G01): assets and layout → materials → lighting → camera → animation → finish, then one test still before any render.

**Film rule.** We name the film in narration and captions only. Nothing here may recreate its posters, costumes, colour scheme, scenes or poses. That means no fire-and-water pairing, no raised clasped hands, no bow-drawing hero in saffron, no motorbike or bridge set pieces. Both heroes are our own generic turned toys with name tags.
**Dignity rule.** Adivasi figures are the same toy family as everyone else: plain turned bodies, everyday cloth wraps in natural-dye colours, the same face decals. No feathers, no headdresses, no costume shorthand. They are the actors of this story, never set dressing.
**Violence rule.** Nothing is fired on screen. No muzzle flash, no blood, no falling bodies. Guns are carried, racked or stacked only. Deaths are stated by the narrator over a quiet set (a lamp goes out).
**No maps.** The two regions are two dioramas on one long wooden board, with plain wood between them. No outlines, borders or state shapes.

## Toy library (`toys.blend`, build first)
| Toy | Build | Notes |
|---|---|---|
| Hero one | Slim turned peg body in ivory, a leaf-green shawl (a torus band plus a draped plane with a Simple Deform bend), a sphere head with a short beard decal, a turned walking staff, a small herb pouch (squashed sphere) | Name tag "Alluri Sitarama Raju" stays face-down until L10. No bow, no saffron |
| Hero two | Sturdier peg in indigo with a turmeric shawl, sphere head, moustache decal | Name tag "Komaram Bheem" appears in L13. No cap, no film look |
| Adivasi farmers ×6 | Peg bodies in lac red, turmeric, leaf green and indigo wraps; two carry turned baskets, one a hoe (cylinder plus wedge) | Instanced with decal swaps (smile, focus, tired). Respectful, ordinary clothes |
| Forest guard / officials ×4 | Pegs in khaki with a white sola topi (half-sphere plus brim disc) | Generic, no faces of real officers |
| Special forces ×10 | Small khaki pegs in two groups: Malabar (red band on the topi) and Assam (green band) | Slide in from the two short ends of the board; no weapons raised |
| Godavari hills | Stacked turned discs with soft bevels, leaf-green lacquer; turned cone and sphere trees (instanced, 3 sizes); a glossy indigo river ribbon at the base | Set A |
| Jodeghat hills | Same kit with a different silhouette (taller, ochre rock caps) and a teak-brown palette | Set B, on the far end of the same board |
| Podu plot | A slope tile that tweens from forest green to tilled brown; tiny turned millet stalks | L2: a ban sign drops onto it |
| Forest-law sign | Painted toy sign "FOREST ACT 1882" with a red bar, plus a small "illustrative" tag | In-world document (policy) |
| Road | A curved ribbon of turned ivory pebbles that extends along a curve (geometry nodes trim) | Farmers carry pebbles to its end |
| Pay coin | One tiny gold disc that shrinks to a speck on "pay" | Gag |
| Police station ×3 | Small turned house, red tile roof (a flattened cone), a painted board "POLICE STATION", a gun rack of 6 thin wooden rods | Each station has a different roof colour so the three read as three |
| Arrow with chillies | Thin cylinder shaft, cone tip, two fin cards; a bunch of 5 bent green capsules (the chillies) tied with a turmeric thread; a rolled paper note | L7 hero prop |
| Station diary | Thick turned book that opens; a pen; a scribbled signature decal; a library-style due-date card slides out on "library" | L8 gag; "illustrative" tag |
| Report file | Card folder with a red seal; the words "SECRET SOCIETY?" stamp on in ink, plus an "illustrative" tag | L9 |
| Shrugging trees | Three trees from the set whose canopies tilt ±8° in turn | L9 "news to the forest" |
| Calendar plaques | Turned discs: "1922", "1924", "1940" | Spin in (180° over 10 frames) |
| Film frame | A wooden rectangle with sprocket-hole cut-outs on both sides, ivory with an ink border, big enough to hold both heroes side by side | L1 and L15 only. A generic film-strip frame, not the film's imagery |
| Slogan card | Card with three painted icons (water drop, tree, field furrows) | L14; the words come from captions |
| Lamp | Small turned clay lamp with an emissive flame (shape-keyed flicker) | L11: goes out on "killed" |

## Shots
| # | Line | Est. s | Set and action | Camera |
|---|---|---|---|---|
| 1 | L1 | 4.3 | Black board, a soft spotlight: the two heroes stand side by side inside the film frame, both waving (seesaw tilt). On "never" the frame splits down the middle and the halves slide apart across the table | Already moving at frame 0: slow push-in 0.3%/frame, then a quick pull-back as the halves separate |
| 2 | L2 | 5.3 | Set A, Godavari hills: hero one's half of the frame lands as a doorway into the set. A farmer family tends a podu plot; the "FOREST ACT 1882" sign drops onto it on "bans" and the plot greys | Crane down from the hilltops to the plot, 12° orbit |
| 3 | L3 | 3.3 | Farmers carry pebbles to the end of the growing road; a guard toy drops one tiny coin, which shrinks to a speck on "pay" | Side tracking shot along the road, macro on the coin |
| 4 | L4 | 4.3 | Hero one sits under a tree with the farmers and hands out herb leaves; a guard toy behind him leafs through a thick plant ledger and looks lost (decal swap) on "department" | Two-shot, slow arc 20°; rack focus from the healer to the puzzled guard |
| 5 | L5 | 4.3 | Station 1 at dusk: hero one and farmers walk in through the door; they come out carrying the rack of rods on "guns". "1922" plaque spins in | Low wide, push-in; doorway frames the exit |
| 6 | L6 | 2.8 | Stations 2 and 3 hop up from the board on "second" and "third", each with a puff of turned dust | Two snap arrivals, whip between them |
| 7 | L7 | 5.0 | A station veranda: the arrow thuds into a post on "arrow"; the chilli bunch swings on "chillies"; the note unrolls on "note" (shows a day and a time, "illustrative" tag). Two guard toys stare at each other | Macro on the arrow, pull back to the guards' faces |
| 8 | L8 | 4.3 | Inside a station: the diary opens, hero one signs on "signs"; a due-date card pops out of the back cover on "library" | Top-down macro on the page, tilt up to his face |
| 9 | L9 | 4.3 | An office desk: the report folder is stamped "SECRET SOCIETY?"; cut to the forest, where three trees shrug in turn on "forest" | Desk push-in, then a 30° arc across the shrugging trees |
| 10 | L10 | 4.6 | Board edges: the Malabar group slides in from one short end on "Malabar", the Assam group from the other on "Assam"; months tick past on the hills (tree colours cycle once). Hero one's name tag flips face-up on "Raju" | Very wide top-down, then a fast drop to the name tag |
| 11 | L11 | 3.5 | Quiet hillside at night: an empty clearing, hero one's staff leans on a tree, the lamp goes out on "killed". "1924" plaque | Locked-off frame with a slow 2% drift; no action on screen |
| 12 | L12 | 2.0 | Silence beat: the camera rises off Set A and pulls back along the board on "two" | Fast crane up and pull-back (arrival 0.5 s) |
| 13 | L13 | 4.5 | The pull-back reveals Set B far along the same board, plain wood between. Hero two stands among Gond farmers; his name tag swings into view on "leader". Small card sign "Nizam's Hyderabad State (today's Telangana)", illustrative | Continuous dolly along the board, settling on Set B |
| 14 | L14 | 3.5 | The slogan card rises behind hero two on "cry"; a second lamp goes out on "forty". "1940" plaque | Slow push-in, then hold |
| 15 | L15 | 4.3 | The two frame halves slide back together from the two ends of the board; both heroes stand in the film frame again, matching frame 1 on "frame" | Ends on the exact frame-1 composition for the loop |

## Render notes
- Build Sets A and B as separate collections on one 4 m board so that shots 12–13 are one real camera move, not a cut.
- Test shot 7 first (arrow, chillies, note): it is the hero gag and must read in one glance at phone size.
- Shot 11 is the only near-static shot. Keep the camera drift so it isn't a dead frame (≤4% dead frames).
- Ask the user to check shot 1 and shot 15 side by side against the film's posters before Gate 2. If anything echoes them, change the pose.
- One quarter-size test still per shot, then full-size stills of shots 1, 7, 13 and 15 for Gate 2. Target under 3 s per frame on the Mac.
- Captions (including "RRR" and the card text), sound and the mix go in Remotion, not Blender.
