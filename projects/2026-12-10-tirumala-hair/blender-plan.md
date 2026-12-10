# Blender plan (draft): tirumala-hair

Style: `styles/lacquer-toy-3d/STYLE.md`. 1080×1920, 30 fps, Eevee. Shot lengths come from the timeline after `align`; the seconds below are estimates.
This plan feeds the `storyboard` step (shots.json + look stills for Gate 2). Build order per shot, from Finn's G01: assets and layout → materials → lighting → camera → animation → finish, then one test still before any render.

**Respect rules for every shot:** no deity, no sanctum interior, no idol. The temple is seen only from outside (gopuram on the hill). Pilgrims are seen from behind or in profile at a distance, never as a gag. Tonsure itself is never shown close up: the braid is already in the tray at frame 0.

## Toy library (`toys.blend`, build first)
| Toy | Build | Notes |
|---|---|---|
| Braid (hero) | Bezier curve, 3 strands of ellipsoid beads (Array along curve) twisted with a Simple Deform, ink #1B1B1F lacquer, clearcoat 0.8; tied at the end with a lac-red torus thread | No face. The red thread marks it in every shot |
| Tray | Turned ivory dish (lathe profile + Screw modifier), metallic 0.5 | |
| Hill set | Painted card hills in leaf green, a turned gopuram (stacked tapered boxes, turmeric gold) on top, seen from outside | No sanctum, no deity |
| Pilgrims ×6 | Turned peg bodies in turmeric, leaf green and indigo, seen from behind in a short queue | Backs only |
| Barber | Peg body from behind with an ivory towel on the shoulder | Never shown at work close up |
| Store room | Wooden shed diorama with turned sacks (cylinders cinched at the top) and a hair mound (displaced sphere plus instanced ink "noodle" curves) | |
| Blue whale + balance | Turned indigo whale (lathe body, flattened-sphere fins) on one pan of a toy balance, the hair mound on the other; the beam levels on "worth" | Joke shot L4 |
| Black gold sign | Painted toy sign, turmeric letters on ink | |
| Sorting table | Five bins with painted length tags (31"+, 16–30", 10–15", 5–9", under 5") and a turmeric tape-measure toy (coiled strip + case) | Tags match row 11 |
| Trader pegs ×4 + laptops | Peg toys with toy laptops (two bevelled boxes); a painted price board with flipping digit cards | Digits only from rows 7 and 10 |
| Vats + comb | Turned tubs with glossy indigo water and ivory foam spheres; a wide-tooth comb (box + Array of teeth) | No fluid sim |
| Bride gag | Generic bride peg with a lac-red sari decal; a comb hovers, hesitates, then barely touches | Joke L8 |
| Plane | Turned toy plane with an open cargo hatch, flying over a plain lacquered sea | No land outlines, no borders |
| Wig shop | Ivory mirror frame with a reflective plane, a faceless turned wig stand, a stranger toy with face decals | The stranger is generic, invented |
| Assembly gag | 10 small child pegs in a row, all facing one way; one hops round to match | Joke L12 |

## Shots
| # | Line | Est. s | Set and action | Camera | Motion layers |
|---|---|---|---|---|---|
| 1 | L1 | 4.6 | The braid in its tray on the hill, gopuram behind; on "world" a small turned globe (sea only) rolls into frame beside it | Starts macro on the red thread, pulls back to the tray and hill (arrival 0.4 s) | props, environment, parallax |
| 2 | L2 | 5.4 | The tray slides into a row of identical trays; a "12,43,063" toy counter spins up on "lakh" | Side tracking shot along the row | props, environment |
| 3 | L3 | 2.6 | Pilgrims' backs walk off; the braid is lifted into a sack, the sack hops onto a cart | Low wide, push-in | action, props |
| 4 | L4 | 4.6 | Store room: sacks pile up into the mound; the whale drops onto the balance and the beam levels on "worth" | Crane up and out to the widest shot (the joke lands on "whale's") | action, props, reactors |
| 5 | L5 | 2.5 | The "black gold" sign swings down in front of the mound; a glint runs along the braid | Macro on the sign, rack focus to the braid | props, faces |
| 6 | L6 | 4.5 | Sorting table: the tape measure snaps along the braid, it lands in the 31"+ bin; trader laptops light up on "bid" | Top-down, rotating 15° | action, props |
| 7 | L7 | 4.4 | The price board flips to "2011" and "₹133 crore" on "crore" | Push-in on the board | props |
| 8 | L8 | 4.6 | Vats bubble; the braid dunks and rises; the comb glides; cut to the bride peg, whose comb is less careful | Side truck, quick whip to the bride | action, reactors |
| 9 | L9 | 3.8 | The plane flies over the plain sea; luggage tags multiply on the cargo on "miles" | Follow-cam behind the plane | action, environment, parallax |
| 10 | L10 | 4.8 | Two price boards drop side by side: "₹25,000+/kg" and "₹37/kg"; a trader toy tilts its head | Face, slight roll | props, faces |
| 11 | L11 | 4.8 | The tape measure unrolls past 31 inches beside a long braid, then barely reaches a short snip | Macro tracking along the tape | props, action |
| 12 | L12 | 4.6 | X-ray style cutaway: the braid's strands drawn as small arrows all pointing one way; cut to the assembly gag on "assembly" | Macro → wide | props, reactors |
| 13 | L13 | 4.4 | Wig shop far away: the stranger tries the wig, turns to the mirror, smile decal swaps on "smiles" | Over-the-shoulder into the mirror | faces, body, props |
| 14 | L14 | 4.0 | Match cut from the wig's red thread (kept on the inside of the wig) to the braid in its tray on the hill; matches frame 1 for the loop | Ends on the frame-1 composition | props, environment, parallax |

## Render notes
- One test still per shot at quarter size, then one full-size still of shots 1, 4, 10 and 13 for Gate 2.
- Expected Eevee time on a 16 GB Apple Silicon Mac: measure shot 4 first (the mound has the most instances), then scale. Target under 3 s per frame.
- The hair mound uses instancing with a low curve count and a normal-mapped lacquer shell; no hair particles or physics.
- Captions, sound and the mix are added in Remotion, not Blender.
