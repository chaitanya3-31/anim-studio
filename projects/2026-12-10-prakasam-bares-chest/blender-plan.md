# Blender plan (draft): prakasam-bares-chest

Style: `styles/lacquer-toy-3d/STYLE.md`. 1080×1920, 30 fps, Eevee. Seconds are estimates until `align`.
Build order per shot (Finn G01): assets and layout → materials → lighting → camera → animation → finish, then one test still before any render.

**Rules for this video.**
- **Violence:** nothing is fired on screen. No muzzle flash, no blood and no body. Rifles are held upright across the chest the whole time and lowered in L16. The dead protester is never shown. A dropped black flag on the road under a soft light stands for him, and the crowd backs away from it.
- **Neutral tone:** police and commission members are generic toys with calm, neutral face decals. No villain brows, sneers or caricature of the British. The tension comes from staging (distance, light, the empty road), not from making anyone a cartoon villain.
- **No likeness:** the hero is a generic turned toy with a name tag, shown only at the end. No maps.

## Toy library (`toys.blend`, build first)
| Toy | Build | Notes |
|---|---|---|
| Hero (adult) | Broad turned peg in ivory khadi, a sphere head with a moustache decal, shirt front as two hinged panels (open 25° on "shirt"); the chest under them is plain ivory lacquer | Name tag "Tanguturi Prakasam" hidden until L18 |
| Hero (boy) | The same toy at 0.6× scale, no moustache, a school slate | L2–L5 |
| Barrister shell | A black lacquer coat shell plus two small ivory "bands" cards at the collar | Swaps on in L6–L7, hung on a peg in L8 |
| Mother | Peg in a lac-red sari wrap (a torus band plus a draped plane with Simple Deform), sphere head, bun | Generic, respectful |
| Eating house | Small turned house with an open front, a brass pot (turned), stacked leaf-plate discs, three customer toys | L3 |
| Village | Two turned huts, a palm (leaf cards), a well; a dimming lamp for the father | L2: the lamp dims on "dies"; no figure shown |
| Stage | Small proscenium with lac-red curtains (stiff curved cards with a shape-key sway), footlight bulbs; the boy in a turmeric wrap with a flower decal; an audience of 6 toys that clap | L4; the same curtains reappear in the courtroom (L7) |
| Pleader sign and gate | A painted sign "SECOND-GRADE PLEADER · LOWER COURTS ONLY" (illustrative tag) and a tall closed gate on a generic domed court building | L5 |
| Steamer | Turned hull, two funnels, ripple rings on a glossy indigo sea | L6; no map |
| Courtroom | Turned judge's bench, rails and the lac-red curtains behind it | L7 gag: the courtroom is a stage |
| Coat peg | A wall peg; the black coat shell hops onto it | L8 |
| Spinning wheel | A turned charkha (spoked wheel plus a spindle) the hero sits at | L8: the freedom movement, with no flags or party symbols |
| Press and money box | A turned printing press with three paper trays in three colours; each tray "chomps" coins (open/close shape key) from a money box that empties | L9 gag |
| Madras street | A long street diorama: arcaded ivory buildings with lac-red roofs, shop shutters that roll down (a scaled plane), a road with a centre line | Frame 1, L10, L13–L18 |
| Black flags | Stiff curved black cards on turned poles, with a shape-key wave (no cloth sim) | L10, L13 |
| Commission table | A long table with 7 identical toys in dark coats and sola topis; a painted toy scoreboard "Members 7 · Indians 0" (illustrative) | L12; calm faces |
| Police line ×8 | Khaki pegs, sola topis, rifles as thin wooden rods held upright | Never aimed, never fired |
| Lion | A turned lacquer lion toy (turmeric with a lac-red mane of torus rings) | L17 |
| Road sign | Painted street sign "PRAKASAM SALAI" on a turned post | L18 |
| Plaques | Turned discs "1921", "1928", "1953" | Spin in on the year words |

## Shots
| # | Line | Est. s | Set and action | Camera |
|---|---|---|---|---|
| 1 | L1 | 4.0 | Madras street, empty road between the hero and the police line; his shirt panels swing open on "shirt"; he takes one step forward on "dares" | Frame 0 is already a low macro on the shirt buttons, pulling back fast to a wide down the road |
| 2 | L2 | 4.0 | A rewind effect (the street spins backward on a turntable) into the village; the boy toy by the hut; the lamp dims on "eleven" | Spin-in transition, then a slow push |
| 3 | L3 | 3.3 | Mother serves at the eating house; the boy carries leaf plates | Side tracking along the counter |
| 4 | L4 | 3.3 | The boy's slate shows a big red cross on "struggles"; the curtains open on "stage", he twirls in the heroine wrap and the audience claps on "heroine" | Whip from slate to stage, arc 30° |
| 5 | L5 | 3.8 | Grown hero at the court gate; the pleader sign drops beside him and the gate stays shut on "barred" | Low angle on the tall gate |
| 6 | L6 | 2.8 | The steamer sails off and comes back; he steps off in the barrister coat on "barrister" | Tracking with the ship, spin-in arrival |
| 7 | L7 | 4.3 | Courtroom: he argues with tilt-talk; the curtains behind the bench part like a theatre on "stage" | Push-in, then a reveal pull-back |
| 8 | L8 | 4.3 | He hangs the coat on the peg and walks out on "walks"; outside he sits at the charkha. "1921" plaque | Follow shot through the door |
| 9 | L9 | 4.3 | The press chomps coins from his money box, tray by tray, until it's empty on "eats" | Macro on the trays, rack focus to his rueful face |
| 10 | L10 | 3.8 | Street: shutters roll down shop by shop on "shops"; black flags rise along the road on "flags". "1928" plaque | Long dolly down the street |
| 11 | L11 | 1.6 | Crowd toys turn and look straight at camera, heads tilted | Quick push, slight roll |
| 12 | L12 | 3.6 | The commission table slides in; the scoreboard flips to "7" on "seven" and "0" on "Indian" | Overhead, rotating 15° |
| 13 | L13 | 4.1 | A "PROTESTS BANNED" board (illustrative) on a post; the crowd gathers; on "fire" the screen cuts to birds lifting off the rooftops into the sky (one muffled drum beat in the mix, no gunshot effect), then back to the road where one black flag lies alone under a soft light, and the crowd has backed away | Wide; cutaway to the sky; slow push on the fallen flag |
| 14 | L14 | 2.6 | The police line stands still; one toy raises a hand in warning on "warn" | Static-feel wide with a 2% drift |
| 15 | L15 | 3.6 | The hero opens his shirt panels on "shirt" and walks down the empty road toward the flag on "walks" | Low tracking shot behind him, the police line in soft focus ahead |
| 16 | L16 | 1.2 | The rifles tilt down, one by one, on "Nobody" | Macro on the row of rifle tips |
| 17 | L17 | 2.6 | The crowd lifts him on their shoulders; the lion toy rises behind him on "Lion" | Crane up |
| 18 | L18 | 4.0 | Back on the same street at the frame-1 composition; the "PRAKASAM SALAI" sign spins in on "road"; his name tag turns face-up on "Prakasam"; a "1953" plaque | Ends on the exact frame-1 composition for the loop |

## Render notes
- Test shots 1 and 15 first: the shirt-panel hinge must read as "opening a shirt", not as armour or a wound.
- Shot 13 never shows the firing. The camera is on the birds and the sky at that moment, and the sound is one muffled drum beat, not a gunshot.
- Shots 14 and 16 are short and near-static. Keep camera drift so neither becomes a dead frame.
- The in-world signs ("SECOND-GRADE PLEADER", "PROTESTS BANNED", the scoreboard) are invented documents and carry the small "illustrative" tag.
- One quarter-size test still per shot, then full-size stills of shots 1, 9, 12 and 15 for Gate 2. Target under 3 s per frame on the Mac.
- Captions, sound and the mix go in Remotion, not Blender.
