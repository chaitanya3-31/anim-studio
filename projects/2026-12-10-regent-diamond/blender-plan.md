# Blender plan (draft): regent-diamond

Style: `styles/lacquer-toy-3d/STYLE.md`. 1080×1920, 30 fps, Eevee. Shot lengths come from the timeline after `align`; the seconds below are estimates.
This plan feeds the `storyboard` step (shots.json + look stills for Gate 2). Build order per shot, from Finn's G01: assets and layout → materials → lighting → camera → animation → finish, then one test still before any render.
No maps: the journey India → London → Paris is told on a plain lacquered "ocean" board with turned pins and toy ships. No coastlines, no country outlines, no borders.

## Toy library (`toys.blend`, build first)
| Toy | Build | Notes |
|---|---|---|
| The Stone, rough (hero) | Icosphere (subdiv 2) with a Displace modifier for a lumpy pebble; glass BSDF, transmission 0.6, roughness 0.35 so it reads cloudy; two ink-dot eye decals | Used L1–L11; about the size of the worker toy's fist |
| The Stone, cut (hero) | Cushion brilliant: a beveled cylinder with a faceted crown (Decimate planar + Bevel), clear glass, clearcoat 0.8, small bloom; same eye decals | Used L11–L16; scaled to exactly 0.34× the rough stone's volume (the "a third" visual) |
| Worker | Turned peg body (lathe profile, Screw modifier), sphere head, short torus-stack turban in turmeric, ivory dhoti cone | Generic, no name. The leg is a separate turned cylinder for the bandage close-up |
| Bandage | 4 ivory torus rings around the leg cylinder; an emission point light (warm white) inside so the glow leaks through the gaps | No blood, no wound shown, only the bandage and the glow |
| Ship's captain | Peg in indigo coat, tricorn hat (3 squashed cones), side-eye decal | Leaves frame on "vanishes" with a spin-out; no violence |
| Toy ship | Turned hull (half-ellipsoid), 2 dowel masts, curved-plane sails (shape keys for wind, no cloth sim), lac-red flag without any real flag design | Rides on the ocean board |
| Ocean board | Glossy indigo plane with turned ripple rings; 3 turned pins with painted signs "Madras", "London", "Paris" | Never land outlines |
| Governor | Peg in lac-red coat, white wig as stacked torus curls, tag "Governor of Madras" | No personal name on screen |
| Son | Smaller peg; one oversized buckled shoe with a hollow heel (boolean cut) | The X-ray shot shows the stone inside the heel |
| Royal buyers ×3 | Pegs with turned crowns in different colours, each holding a painted sign "TOO EXPENSIVE" with a small "illustrative" tag | Generic, no likeness, no names |
| Jewel box | Turned ivory box with a hinged lid, indigo velvet inside | The stone "waits" here |
| Regent | Peg with a tall wig and a sash, tag "Regent of France" | A title, not a name |
| Thieves (1792) | 2 pegs with ink masks and sacks | Tiptoe hop preset |
| Paris attic | 3 wooden beams (unpainted wood with grain), slanted card roof, a gap between beams for the stone | |
| Bankers ×2 and ticket | Pegs in top hats; a card ticket stamped "SECURITY FOR LOANS" with an "illustrative" tag | Joke of the stone as a deposit |
| General / emperor | Peg with a bicorne hat (squashed half-cylinder) and a turned sword: hilt guard with a setting for the cut stone | Name tag "Napoleon" appears only in L14 |
| Cutter's workshop | Turned grinding wheel (cylinder) driven by a crank; a dust pile of instanced 1 mm spheres that grows; a coin purse | Dust grows by instance count keyed to frames, no particle sim |
| Louvre gallery | Card backdrop of a gilded arched hall painted in our own pattern, a glass display case (box, transmission 1.0) on a turned plinth | Generic gallery, not a replica |
| Thieves (2025) | 2 pegs in turmeric vests and helmets, a basket lift (box on a scissor arm of thin cylinders), 8 small jewels in their sacks | Keep it light: a comedy tiptoe past the case |

## Shots
| # | Line | Est. s | Set and action | Camera | Motion layers |
|---|---|---|---|---|---|
| 1 | L1 | 3.8 | Macro on the worker's bandaged leg; the glow inside the bandage pulses on "diamond"; the leg steps forward on "leg" | Starts on the glow, pulls back to the full leg and the worker (arrival 0.4 s) | action, props, parallax |
| 2 | L2 | 4.3 | Riverbank diorama: a turned river in indigo, diggers' pits; the rough stone pops out of a basket on "valley"; a "410 ct" toy scale sign spins in on "carats" | Wide, slow 8° orbit, push to the stone | action, environment, props |
| 3 | L3 | 2.7 | The rough stone, with eye decals, holds up a tiny passport card | Face of the stone, quick push | faces, props |
| 4 | L4 | 3.3 | Night jetty: the worker hands a covered bundle up to the captain; on "vanishes" the worker toy spins out of frame and the jetty is empty; a "the story goes" card tag sits in the corner | Low angle, slow truck along the jetty | action, reactors, environment |
| 5 | L5 | 4.8 | The governor weighs the stone on a balance; cut to an X-ray of the son's shoe with the stone in the heel; the son steps onto the ocean board on "heel" | Macro balance → X-ray cutaway → rise to the ocean board | action, props, parallax |
| 6 | L6 | 2.0 | The son tiptoes up a gangplank, arms out for balance, eyes on his own shoe | Side tracking shot | action, faces |
| 7 | L7 | 3.3 | London pin: 3 royal buyers turn one by one and flip up "TOO EXPENSIVE" signs | Pan across, one arrival per buyer | reactors, props |
| 8 | L8 | 1.7 | The jewel box lid opens alone; the stone sits on velvet, sparkling (bloom glint) at an empty room | Face, slow push | faces, props |
| 9 | L9 | 3.8 | The Regent lifts the stone; a nameplate "REGENT" drops onto the box on "title"; "1717" toy sign | Crane down to the box | action, props |
| 10 | L10 | 4.3 | Thieves tiptoe out with sacks; on "attic" the camera finds the stone tucked between attic beams; "1792" sign | Fast pan, then macro between beams | action, environment, parallax |
| 11 | L11 | 4.3 | The stone sits on a banker's counter with the ticket; on "sword" it pops into the hilt of the general's sword, which he raises | Counter macro → whip to the sword | action, props, reactors |
| 12 | L12 | 3.8 | Side by side: the rough stone (ghosted, from L2) beside the small cut stone on the sword; the general squints at it; on "third" two-thirds of the ghost fades out | Locked wide, slight roll (the one near-still shot; keep 0.3%/frame push) | faces, props |
| 13 | L13 | 5.1 | Flashback (sepia grade on the card backdrop): the cutter cranks the wheel; facets appear on the stone; the dust pile grows; on "bill" he pours the dust into a coin purse | Macro on the wheel → pull out to the bench | action, props, environment |
| 14 | L14 | 4.6 | Louvre gallery: the cut stone in its glass case; the name tag "Napoleon" swings beside the sword on "Napoleon's"; "140.64 ct" label | Slow dolly down the gallery to the case | environment, props, parallax |
| 15 | L15 | 4.3 | The basket lift rises at the window; 2025 thieves fill sacks from the other cases, tiptoe past the Regent's case without a glance, leave on "leave"; "2025" sign | Wide gallery, quick pans following the thieves | action, reactors, props |
| 16 | L16 | 4.8 | Push into the stone's case; the facets dissolve into the glow inside the bandage from shot 1 on "leg"; the stone's eye decals blink on "lid" | Ends on the frame-1 composition for the loop | action, faces, parallax |

## Render notes
- One test still per shot at quarter size, then one full-size still of shots 1, 5, 13 and 15 for Gate 2.
- Glass and transmission are the expensive part in Eevee: turn on screen-space refraction only for the two stone toys and the display case; measure shot 13 first and keep under 3 s per frame.
- The flashback (shot 13) is a grade change in Remotion, not a second Blender lighting rig.
- Captions, sound and the mix are added in Remotion, not Blender.
