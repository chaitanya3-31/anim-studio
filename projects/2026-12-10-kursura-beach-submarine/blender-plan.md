# Blender plan (draft): kursura-beach-submarine

Style: `styles/lacquer-toy-3d/STYLE.md`. 1080×1920, 30 fps, Eevee. Shot lengths come from the timeline after `align`; the seconds below are estimates.
This plan feeds the `storyboard` step (shots.json + look stills for Gate 2). Build order per shot, from Finn's G01: assets and layout → materials → lighting → camera → animation → finish, then one test still before any render.
The submarine is the hero: a toy with a face. No maps: Riga is a painted sign, Vizag is the beach diorama.
**The haul-out method is unsourced**, so shots 8–11 show it as toy hops, a flipping calendar and a price board, never as a specific engineering method (no rails, cranes, trench or tide shown as fact).

## Toy library (`toys.blend`, build first)
| Toy | Build | Notes |
|---|---|---|
| Submarine (the hero) | Lathe-turned hull (a long capsule profile, Screw modifier), a rounded slab fin with a periscope rod, a turned propeller, hydroplane fins as flat discs; painted eyes and brow on the bow | Ink-black lacquer with a lac-red waterline band and ivory pennant number "S20". Moves by slide, tilt and bob; blinks on the bow |
| Ballast cutaway | The same hull with a clear side panel (alpha shader) showing two tanks; indigo water beads and ivory air beads (instanced) swap places | L13–L14. Vents as small turned caps that pop open |
| Big sister | A second, slightly older-looking sub (paler lacquer, a few chips), later reduced to just her fin on a plinth | L6 |
| Scrap dealer | Peg body, cap, a big horseshoe magnet; a tower of turned pressure cookers beside him | L5 joke. Generic, no name |
| Crew ×8 | Small peg sailors in ivory caps, packed shoulder to shoulder inside a cutaway | L4 joke |
| Jumbo jet | A generic turned airliner (no airline livery or logos) laid beside the sub for scale | L3 |
| Sea | Glossy indigo plane with a sine-displaced surface and turned ripple rings | Dive and surface are keyframed, no fluid sim |
| RK Beach | Sand board, a beach road with turned lamp posts and palms, a grey concrete bed (bevelled slab) | Painted sign "RK Beach, Vizag" |
| Queue | 10 tourist toys (families, a child with an ice cream cone) in a line at a small entry stair | L1, L17 |
| Riga sign | A painted card "Riga, 1969" on a dockside post with a turned crane in the background | L2; no map |
| Calendar | A flip-calendar toy whose pages flutter: weeks, then months, then "18" | L9 |
| Price board | Flip-digit toy board "₹5.5 crore", and a blue "P" parking sign | L10 |
| Museum sign | Painted toy sign "MUSEUM, since 2002" | L15 |
| Name plate | Brass-lacquer plate "INS KURSURA" that spins in | L16 |

## Shots
| # | Line | Est. s | Set and action | Camera |
|---|---|---|---|---|
| 1 | L1 | 4.4 | RK Beach at golden hour: the sub on its concrete bed, a queue of tourist toys hopping one by one up the stair on "queue"; the sub's bow eyes blink | Starts macro on the bow's eye, pulls back along the queue (arrival 0.4 s) |
| 2 | L2 | 4.0 | Riga dock at dusk: the sub slides off a slipway into the water; the "Riga, 1969" sign spins in on "Riga" | Low, side tracking |
| 3 | L3 | 3.8 | The jumbo jet toy rolls in beside the sub and comes up short on "jet"; the sub sinks below the surface on "hiding" | Top-down, slow rotate |
| 4 | L4 | 3.8 | Cutaway of the hull: crew toys squeezed like a crowded train carriage on "packed"; "31 years" sign | Side cross-section, slow truck |
| 5 | L5 | 4.6 | A dockyard: the scrap dealer circles the sub with his magnet; the pressure-cooker tower wobbles on "cookers" | Orbit 20° around the dealer |
| 6 | L6 | 4.0 | The big sister sub fades to just her fin on a plinth on "scrapped"; the hero sub looks at it | Two-shot, slow push |
| 7 | L7 | 1.6 | The hero sub's brow lifts (decal swap 2 frames before "plans") | Face, quick push |
| 8 | L8 | 3.3 | A plan card unrolls: a sketch of the sub on the beach with a "MUSEUM" label | Macro on the card → rise to the sea |
| 9 | L9 | 3.6 | The calendar flips weeks, then months, landing on "18"; the sub inches up the sand in small toy hops | Side, wide, slow pull |
| 10 | L10 | 4.2 | The price board flips to "₹5.5 crore" on "crore"; a "P" parking sign pops up beside the sub on "parking" | Macro on digits → whip to the sign |
| 11 | L11 | 2.8 | The sub settles onto the concrete bed with a small dust puff on "bed" | Crane down to beach level |
| 12 | L12 | 2.7 | A tourist kid tilts her head at the sub (tilt-talk) | Face, slight roll |
| 13 | L13 | 4.2 | Ballast cutaway at sea: vents pop, water beads rush into the tanks, the sub sinks on "down" | Side cross-section, tracking down |
| 14 | L14 | 4.8 | Air beads blast in, water beads shoot out, the sub bobs up and lets out a bubble "burp" ring on "burping" | Tracking up with the sub |
| 15 | L15 | 3.8 | Back on the beach: the "MUSEUM, since 2002" sign spins in; a ribbon across the stair snaps open | Wide, slow 8° orbit |
| 16 | L16 | 1.8 | The "INS KURSURA" name plate spins in on "Kursura" | Macro on the plate |
| 17 | L17 | 3.9 | The queue climbs in again; ends on the frame-1 composition for the loop | Ends on the frame-1 framing |

## Render notes
- One test still per shot at quarter size, then full-size stills of shots 1, 5, 13 and 14 for Gate 2.
- The dive and surface are keyframed object moves plus instanced beads; no fluid simulation.
- Shot 13–14's bead cutaway is the heaviest; test it first and lower the bead count if a frame goes over 3 s.
- Captions, sound and the mix are added in Remotion, not Blender. Hindi re-voice uses the same renders.
