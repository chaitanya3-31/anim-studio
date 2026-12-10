# Blender plan (draft): afternoon-wind

Style: `styles/lacquer-toy-3d/STYLE.md`. 1080×1920, 30 fps, Eevee. Shot lengths come from the timeline after `align`; the seconds below are estimates from the Telugu script (lead language).
This plan feeds the `storyboard` step (shots.json + look stills for Gate 2). Build order per shot, from Finn's G01: assets and layout → materials → lighting → camera → animation → finish, then one test still before any render.

**Rules for this video.**
Fiction: a small "కథ / कहानी" tag sits top-left for the first 3 s. The nephew is cocky, never stupid, and nobody is in danger: the sea is calm, both wear the plain float rings fishers carry, and the shore stays in sight as a thin line.

## Toy library (`toys.blend`, build first)
| Toy | Build | Notes |
|---|---|---|
| Grandfather | Turned peg, white moustache decal, turmeric head-cloth (torus), bare ivory shirt | Calm half-smile as default |
| Nephew | Peg in a lac-red T-shirt, sunglasses decal, a cap | Swaps to wide-eye decals when the engine dies |
| Sail boat | A lathe-turned wooden hull, a mast, a sail plane with four patch decals | Sail shape keys: limp, half, full. No cloth sim |
| Engine boat | A glossy lac-red hull with an ivory engine block and a "40 HP" tag | Engine death = two smoke-puff spheres, then the block droops 5° |
| Sea | A glossy indigo plane with sliding ripple rings; flat calm = rings fade to none | No fluid sim |
| Lunch carrier | Three stacked steel cylinders with a handle, clearcoat 0.8 | Opens on a hinge; steam beads rise |
| Bucket lid | A flat blue disc | The nephew's paddle |
| Tow rope | A curve between the boats that tightens when the sail fills | Slack until shot 10 |
| Coast cutaway | A wood-brown land block and an indigo sea block on one board; a sun disc above; the land glows turmeric as it heats | Explanation shots |
| Air arrows | Turmeric arrows rising over the land, ivory arrows sliding in from the sea | Grown along curves |
| Beach | A sand board with 6 villager pegs and beached boats | Payoff |

## Shots
| # | Line | Est. s | Set and action | Camera |
|---|---|---|---|---|
| 1 | L1 | 4.3 | Open sea, a dead engine boat tied alongside; the grandfather sits down and opens a steel lunch carrier; the nephew panics behind him | Starts macro on the lunch carrier lid, pulls back to both boats (arrival 0.4 s) |
| 2 | L2 | 3.9 | Dawn beach: the patched sail goes up; beside it the "40 HP" engine gleams | Low dolly from the sail to the engine tag |
| 3 | L3 | 3.9 | The engine boat roars past, its wake rocking the sail boat; the nephew waves backwards | Whip pan following the engine boat |
| 4 | L4 | 3.5 | The grandfather lifts one hand; the sail boat drifts out, a buffalo toy crossing a tiny road in a thought bubble | Wide, very slow push |
| 5 | L5 | 3.9 | High sun; the shore is a thin line; the engine coughs two smoke puffs and droops | Top-down, then snap to the engine |
| 6 | L6 | 3.9 | The ripple rings fade until the sea is a mirror; the patched sail sags like washing on a line | Slow crane up to show nothing but flat water |
| 7 | L7 | 3.0 | He ties the boats together with one knot and opens the lunch carrier; steam beads rise | Macro on the knot, then the carrier |
| 8 | L8 | 3.5 | A "1:00" sun marker; the nephew paddles hard with the bucket lid; the boats do not move | Side-on, locked, so the stillness is the joke |
| 9 | L9 | 3.5 | A "2:00" sun marker; the grandfather wets a finger and holds it up; one ripple ring appears far off | Face and finger, shallow depth of field |
| 10 | L10 | 3.9 | The sail snaps from limp to full; the tow rope tightens; both boats slide | Camera jolts with the sail, then tracks |
| 11 | L11 | 3.0 | Freeze on the full sail; a question mark toy pops over it | Macro on the sail |
| 12 | L12 | 3.5 | Coast cutaway: the sun shines on both blocks; the land glows turmeric fast, the sea stays cool indigo | Side-on, slow truck |
| 13 | L13 | 5.2 | Turmeric arrows rise over the land; ivory arrows slide in from the sea to fill the gap | Pull back to hold land, sea and arrows |
| 14 | L14 | 4.8 | The same arrows over the real sea: they point at the shore and fill the tiny sail | Match-cut from the cutaway to the boats |
| 15 | L15 | 3.5 | Sunset: the patched sail tows the "40 HP" boat onto the sand; villagers hop | Long shot from the beach, boats arriving |
| 16 | L16 | 3.9 | Next dawn: the engine boat now carries a neat rolled sail tied beside the engine | Macro on the rolled sail |
| 17 | L17 | 4.3 | Open sea again, another dead engine somewhere behind; the grandfather opens his lunch carrier; matches frame 1 | Ends on the carrier lid, the frame-1 composition |

## Render notes
- One test still per shot at quarter size, then full-size stills of shots 1, 6, 10 and 13 for Gate 2.
- Shots 6 and 8 need real stillness: hold the camera move to a crawl and let the picture change through props, or the calm won't read.
- The sun markers ("1:00", "2:00") are toy signs; the times are the story's own.
- Captions, sound and the mix are added in Remotion, not Blender.
