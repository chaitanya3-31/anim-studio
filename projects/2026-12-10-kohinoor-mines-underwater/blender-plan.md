# Blender plan (draft): kohinoor-mines-underwater

Style: `styles/lacquer-toy-3d/STYLE.md`. 1080×1920, 30 fps, Eevee. Shot lengths come from the timeline after `align`; the seconds below are estimates.
This plan feeds the `storyboard` step (shots.json + look stills for Gate 2). Build order per shot, from Finn's G01: assets and layout → materials → lighting → camera → animation → finish, then one test still before any render.
No maps. The ancient-river shot (L12) is a long tabletop diorama, two boards joined by a lacquered river ribbon, with place names on toy signs only. No outlines of any state or country, no borders.

## Toy library (`toys.blend`, build first)
| Toy | Build | Notes |
|---|---|---|
| Reservoir slab (main set) | A 6 cm thick glass-like water slab (glossy indigo top, transmission 0.5 so the field below shows), turned ripple rings on top | The water level is the slab's Z position, animated, no fluid sim |
| Drowned field (hero, a place) | The riverbank board under the slab: gravel-clay tiles (ochre and wood tones), round pit holes, a few clear glints; a low turned mound with a painted face (two dot eyes, mouth line) as the riverbank's "face" | The hero. Face decals only show when the camera is close |
| Boat | Turned hull (half-ellipsoid), one oar, a lac-red stripe | Bobs on a sine offset, ±3° roll |
| Diggers ×60 | Instanced pegs: men with tiny shovels (cylinder + flat blade), women and children carrying turned baskets on their heads | 1600s scene; 4 colour sets |
| Gem dealer | Peg in an indigo travelling coat and a wide feathered hat, holding a ledger card "60,000" | Generic, no name tag |
| Stadium gag | A turned ring stadium in ivory with stepped seats; every seat holds a tiny shovel | Lands on "shovel" |
| Koh-i-Noor toy | An oval, shallow-cut clear gem on an indigo cushion, small "believed" tag | No crown in L5; its crown appears only in L14 |
| Hope toy | A cushion-cut blue glass gem (#2E3A87 tint) on a second cushion, "believed" tag | |
| Golconda fort | A turned hill with crenellated wall rings and a gate arch, a market stall in front with a hanging sign "GOLCONDA DIAMONDS" and a small "Telangana" sign post | Generic fort, not a replica |
| Pit cutaway | A square pit in cross-section, 4 strata slabs, a water plane rising from the bottom on "seeps" | |
| Abandoned pits | The field board with grass tufts (green cones) growing in the pits, a fallen basket | |
| Dam | A long ivory block with 6 gate slots, sliding in from the side; turned village houses (lac-red roofs) on a tray that slides away on toy wheels | "Villages moved out" is the tray leaving, no people dragged |
| Deep-earth column | A vertical cutaway card (layered colours) with a diamond glint at the bottom | For "born deep underground" |
| Volcanic pipe | A carrot-shaped cone of dark blue-green "kimberlite" (roughness 0.5) on a second board at the far end of the table; a sign "Wajrakarur" | Glints ride up the pipe on "volcanic" |
| Ancient river | A long lacquered-blue ribbon (curve with a scrolling texture) running the length of the table from the pipe board to the Kollur board, carrying tiny glints | The ribbon is a river toy, not a map line |
| Hitchhiker gag | The Koh-i-Noor toy with a turned thumb and a card sign "KRISHNA, PLEASE", riding the river ribbon | Lands on "hitchhiker" |
| Crown and case | A generic crown (turned band, arches as torus segments, ivory-clear stones) on a velvet cushion in a glass case, a turned tower card backdrop | Generic crown, not a replica of a real one |
| Old village | Roofless turned houses along one street, mud-brown shader with wet roughness | Rises as the water slab lowers |

## Shots
| # | Line | Est. s | Set and action | Camera | Motion layers |
|---|---|---|---|---|---|
| 1 | L1 | 3.5 | The boat bobs on the reservoir; through the glassy water, the drowned field and a faint glint sit below; on "Koh-i-Noor" the glint pulses | Already moving at frame 0: slow descending arc from the boat down through the water surface; second beat at 2.5 s: the glint pulses | environment, props, parallax |
| 2 | L2 | 2.7 | Under the slab: macro on the mud of the field; the riverbank's face decals blink | Macro, slow truck along the mud | faces, environment |
| 3 | L3 | 5.3 | Water drains away (slab lifts out of frame); 1600s: diggers fill the field; the gem dealer writes "60,000" in his ledger on "sixty" | Rise from macro to a wide over the crowd | action, reactors, environment |
| 4 | L4 | 3.0 | Cut to the stadium gag: every seat's shovel lifts at once on "shovel" | Whip pan in, quick pull-back | action, props |
| 5 | L5 | 4.6 | Two cushions slide in: the Koh-i-Noor toy on "Koh-i-Noor", the Hope toy on "Hope", each with a "believed" tag | Push in between the two cushions | props, parallax |
| 6 | L6 | 4.3 | The stones roll along a road to the fort; the "GOLCONDA DIAMONDS" sign drops over them on "Golconda"; the "Telangana" post spins on "Telangana" | Track along the road, then tilt up to the sign | action, props, environment |
| 7 | L7 | 3.0 | Back at the riverbank, the mound's face shrugs (tilt-talk) and a digger pulls out another glint | Face, slow push | faces, action |
| 8 | L8 | 3.5 | Pit cutaway: a digger hits the water on "seeps" and hops out | Side cross-section, slight crane down | action, environment |
| 9 | L9 | 2.5 | Grass tufts pop up in the empty pits; a basket tips over on "abandoned"; "1830s" sign | Wide, slow pull-back | environment, props |
| 10 | L10 | 4.8 | The dam block slides in; the village tray rolls away; the water slab rises over the field on "rises"; a small "Kollur" sign goes under | Low and wide, slow push as the water climbs past the lens | action, environment, parallax |
| 11 | L11 | 3.8 | Deep-earth column: the camera drops down the layers to a diamond glint at the bottom, then snaps back up to a pile of river gravel; the riverbank's face frowns | Fast vertical crane down and back (one move) | environment, faces |
| 12 | L12 | 6.1 | The long table: glints ride up the volcanic pipe on "volcanic", spill onto the river ribbon and travel the length of the table to the Kollur board on "ancient"; "2024 study (possible)" card | Long tracking shot along the ribbon, then rising arrival over the riverbank | action, environment, parallax |
| 13 | L13 | 2.5 | The Koh-i-Noor toy rides the ribbon, thumb out, holding its "KRISHNA, PLEASE" sign | Side tracking, matched speed | action, props, faces |
| 14 | L14 | 3.0 | The crown in its glass case before the tower card; the Koh-i-Noor toy settles into the front of the crown on "crown" | Slow push to the case | props, parallax |
| 15 | L15 | 4.0 | Back at the reservoir: the water slab lowers on "drops"; the old village rises out of the mud on "village", dripping | Crane down as the water falls, ending low on the street | environment, action |
| 16 | L16 | 3.3 | The water slab rises again; the boat glides back over the field | Ends on the frame-1 composition for the loop | environment, props, parallax |

## Render notes
- One test still per shot at quarter size, then one full-size still of shots 1, 3, 12 and 15 for Gate 2.
- The see-through water slab is the cost driver: one transmission material, screen-space refraction on, no volumetrics. Measure shot 1 first; target under 3 s per frame.
- Shot 12 is the widest set (two boards and the ribbon). Keep it to one shot with a long camera move instead of cutting.
- Captions, sound and the mix are added in Remotion, not Blender.
