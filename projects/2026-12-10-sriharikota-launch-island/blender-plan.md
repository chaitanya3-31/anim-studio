# Blender plan (draft): sriharikota-launch-island

Style: `styles/lacquer-toy-3d/STYLE.md`. 1080×1920, 30 fps, Eevee. Shot lengths come from the timeline after `align`; the seconds below are estimates.
This plan feeds the `storyboard` step (shots.json + look stills for Gate 2). Build order per shot, from Finn's G01: assets and layout → materials → lighting → camera → animation → finish, then one test still before any render.

## Toy library (`toys.blend`, build first)
| Toy | Build | Notes |
|---|---|---|
| The island | A long spindle of ivory-sand lacquer (a scaled, tapered capsule) on glossy indigo water: lagoon plane on the left (west), sea plane on the right (east), turned casuarina-style trees as cone stacks | The hero. Always oriented so the sea is screen-right; an "E →" painted arrow on the board edge |
| Scientists ×4 | Turned peg bodies in ivory shirts and indigo trousers, sphere heads, side-part hair decals; one "leader" with a lac-red notebook | Generic, no name tags |
| Map table | A wooden desk with a paper-card map of a **local coastline only** (lagoon, island, sea; no state or country lines) and a turned magnifying glass | L2–L3 |
| Grain of rice | One ivory rice grain the size of the island, swapped in for 12 frames on "rice" | L3 gag |
| Jeep | Boxy turned-wood jeep, leaf-green, peg wheels | L5 |
| Boat | Turned hull with a little outboard cone | L5 |
| Trolley | Flat wooden cart on four peg wheels running on two rails, pushed by two toys; a lantern sphere glows | L6, L17 |
| Small plane | Twin-engine toy plane, ivory with a lac-red stripe, card wings; a folded newspaper on the seat (no masthead, no real logo) | L8 |
| Rocket 1971 | A thin lac-red and ivory turned rocket about one toy-person-and-a-half tall, on a tiny rail stand | L10: stands in a toy living room for the gag |
| PSLV-style and LVM3-style rockets | Turned stacks with strap-on cylinders; generic shapes, no ISRO logo, painted "Mangalyaan" and "Chandrayaan-3" tags only | L1, L15, L16 |
| Spin globe | Ivory-and-indigo globe with **no borders**, one lac-red dot for the island, a turmeric arrow showing the spin direction | L12–L13 |
| Bus and ball | A turned toy bus and a red ball tossed forward from its window | L13 metaphor |
| Splash rings | Turned ripple rings that pop on the sea plane where a spent stage lands | L14 |
| Roof row | A row of turned houses on the lagoon (west) side, safe and dry | L14 gag |

## Shots
| # | Line | Est. s | Set and action | Camera | Motion layers |
|---|---|---|---|---|---|
| 1 | L1 | 3.7 | Frame 0: a rocket already lifting off the spindle island, smoke rings puffing; tags "Chandrayaan-3" and "Mangalyaan" flip on their words | Low macro on the pad, rising with the rocket, then pulling out to the whole island on "island" | action, props, parallax |
| 2 | L2 | 4.5 | Map table: four scientists lean over the map; a "1968" sign spins in | Top-down, slow rotate 10° | faces, props |
| 3 | L3 | 4.8 | Macro on the map: the island shape swaps for a giant rice grain on "rice", then back; lagoon and sea labels pop | Push-in through the magnifying glass | props, parallax |
| 4 | L4 | 3.2 | The island diorama with no road: a painted "NO ROAD" sign falls flat on "road" | Wide, slight roll | environment, props |
| 5 | L5 | 2.9 | Jeep bounces along, then the team hops into the boat | Side tracking shot | action, environment |
| 6 | L6 | 4.0 | Night: the trolley creaks along rails, two toys pushing, a snail toy overtakes it on "slowest" (gag) | Low tracking beside the wheels | action, reactors, parallax |
| 7 | L7 | 4.2 | Dawn sky card warms; the team stands on the beach; the leader holds up a hand as the tide rings roll in | Slow crane up from the sand | environment, faces |
| 8 | L8 | 5.0 | The small plane circles the island; inside, the team peers out like nervous house-hunters with a checklist | Orbit around the plane, then a POV look down | action, faces, parallax |
| 9 | L9 | 2.4 | A turned "1969" badge pins onto the island like an employee ID on "job" | Push-in to macro | props |
| 10 | L10 | 4.2 | The 1971 rocket launches from a tiny rail; cut-in: the same rocket standing in a toy living room beside a sofa on "room" | Tilt up with the rocket → hard cut 1 of 2 to the living room | action, props |
| 11 | L11 | 2.9 | A scientist toy scratches his head, looking at the island (tilt-talk) | Face, slight roll | faces, body |
| 12 | L12 | 4.8 | The spin globe turns; the island dot rides the turmeric arrow east; "≈1,600 km/h" sign pops on "hundred" | Orbit the globe at the island's latitude | environment, props |
| 13 | L13 | 4.8 | Split: a toy bus drives right and a ball tossed from its window flies on, then a rocket leans east off the island the same way | Side truck following the bus, then the rocket | action, props |
| 14 | L14 | 4.2 | A spent stage drops into the sea on "splashes" with ripple rings; the roof row on the west side stays dry; a toy waves | Wide, pan east to west | action, reactors, environment |
| 15 | L15 | 3.2 | A PSLV-style rocket lifts off; a red planet bead glints in the sky card on "Mars" | Low, tilt up | action, environment |
| 16 | L16 | 2.4 | An LVM3-style rocket lifts off; a turned moon rises on "Moon" | Low, tilt up, faster | action, environment |
| 17 | L17 | 3.2 | Hard cut 2 of 2 back to the island: the old trolley sits on the beach as the rocket rises; matches the frame-1 composition for the loop | Ends on the frame-1 macro and pull-out | action, reactors, parallax |

## Render notes
- One test still per shot at quarter size, then one full-size still of shots 1, 6, 12 and 17 for Gate 2.
- Rocket smoke is stacked lacquer spheres scaling and fading (no smoke simulation). Water is a glossy plane with turned ripple rings.
- No map of India anywhere: shot 3 is a local coastline card, shot 12 a borderless globe (`doctrine/policy.md`).
- No ISRO logo or real newspaper masthead on any prop.
- Captions, sound and the mix are added in Remotion, not Blender.
