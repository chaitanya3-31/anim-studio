# Blender plan (draft): lambasingi-snow-myth

Style: `styles/lacquer-toy-3d/STYLE.md`. 1080×1920, 30 fps, Eevee. Shot lengths come from the timeline after `align`; the seconds below are estimates.
This plan feeds the `storyboard` step (shots.json + look stills for Gate 2). Build order per shot, from Finn's G01: assets and layout → materials → lighting → camera → animation → finish, then one test still before any render.

## Toy library (`toys.blend`, build first)
| Toy | Build | Notes |
|---|---|---|
| "You" (the tourist) | Turned peg body in a lac-red puffer jacket (stacked tori), turmeric woolly hat (half-sphere with a pom-pom sphere), sphere head, painted face decals with an "excited" and a "puzzled" swap | The hero. Gender-neutral |
| Friend | Peg body in a leaf-green T-shirt, sunglasses decal | L6 only, appears inside a toy phone screen card |
| Suitcase | Rounded box with a turned handle; packed with a toy sledge, a carrot (cone, lac-red-orange), two coal-bead eyes, gloves | Frame 0 prop and the loop prop |
| Sledge | Two curved runners (bezier tubes) and slats, wood grain unpainted | Gets an "embarrassed" decal (two blush dots) in L8 |
| Hills set | Rolling turned hills in leaf green, a small cluster of turned village houses with clay-red roofs, a toy car | No real landmarks, no signboards naming a real business |
| Weather station | A white louvred box on a turned post with a "CHINTAPALLI" painted tag and a dial reading "1.5" | Generic, no logo |
| "?" station | An empty post with a question-mark tag in Lambasingi | L4 gag: the missing station |
| Phone | A flat card phone showing a painted "SNOW!" website tile (invented, labelled "illustrative") | L5; no real site names or logos |
| Night sky | Indigo dome card with instanced star beads | L9 |
| Frost | A shader layer on grass tiles and car roof: a noise-driven ivory crystal mask animated from 0 → 1 (plus tiny instanced ice-flake cards on edges) | No simulation |
| Cold air | A translucent pale-indigo "syrup" mesh that slides down the hill and fills the valley bowl (shape keys + a flowing noise texture) | L12 metaphor; no fluid sim |
| Thermometer pair | Two turned thermometers: one at face height (red bead above 0), one at grass height (bead dropping below 0) | L13 |
| Cloud blanket | A puffy ivory cloud mesh shaped like a quilt with a stitched edge | L15: drawn over the village (warm) vs pulled away (frost) |
| Bonfire | Turned logs and three lacquer flame cones (turmeric, lac red) with an emission shader flicker driven by seeded noise | L16 |
| Curry pot | A brass-coloured turned pot with a ladle; the carrot nose drops in | L16 loop gag |

## Shots
| # | Line | Est. s | Set and action | Camera | Motion layers |
|---|---|---|---|---|---|
| 1 | L1 | 4.5 | Frame 0: "you" stuffs a sledge into a suitcase; the carrot nose pops on "carrot" | Macro on the carrot, pull back to the suitcase (arrival 0.4 s) | action, props, parallax |
| 2 | L2 | 5.0 | Bus ride up winding hills; a painted card "Kashmir of Andhra" swings on a hairpin bend on "Kashmir" | Tracking alongside the toy bus, rising | environment, parallax |
| 3 | L3 | 4.3 | The Chintapalli weather station; its dial spins down to "1.5" on "five" | Push-in on the dial | props |
| 4 | L4 | 4.3 | Over the hill: Lambasingi's empty post with a "?" tag; a "≈ 0 °C" card on a string swings in | Whip pan from station to post (joke lands on "estimate") | props, reactors |
| 5 | L5 | 2.7 | "You" scrolls the phone; a "SNOW!" tile glows; confident decal | Over-the-shoulder, slow push | faces, props |
| 6 | L6 | 3.5 | Phone screen: the friend in sunglasses laughs (tilt-talk) | Face on the phone card | faces |
| 7 | L7 | 1.6 | "You" stuffs gloves in the suitcase anyway | Face, quick push | faces, action |
| 8 | L8 | 4.0 | Bright green hills by day; the sledge leans on a fence, blush decal on "embarrassed" | Wide, slow 8° orbit | environment, props |
| 9 | L9 | 4.6 | Night: star dome, "you" points up counting, then tucks frozen fingers under arms | Low angle looking up, slow tilt | faces, environment |
| 10 | L10 | 4.6 | Dawn: the frost mask spreads over grass on "grass", the car roof on "roofs"; "you" grabs the sledge on "grab" | Crane down from the sky to grass level | environment, action |
| 11 | L11 | 3.8 | "You" looks up at an empty, cloudless sky, then down at white grass (puzzled decal) | Face, slight roll | faces, body |
| 12 | L12 | 5.0 | Cutaway diorama (cross-section of a hill): pale-indigo syrup slides down both slopes and pools in the valley bowl | Side cross-section, slow truck | environment, props |
| 13 | L13 | 4.8 | The thermometer pair beside "you": face-height bead stays above 0, grass-height bead sinks below 0 on "below" | Vertical tilt from face to feet | props, faces |
| 14 | L14 | 2.7 | Macro: tiny ice crystals grow on a grass blade on "frost" | Extreme macro, rack focus | environment |
| 15 | L15 | 3.9 | The quilt cloud is pulled off the village like a blanket on "none", stars appear, frost spreads | Wide, crane up | props, environment |
| 16 | L16 | 4.2 | Bonfire with other tourists; the carrot nose drops into the curry pot; ends on the suitcase by the fire, matching the frame-1 composition | Push-in, ends on the frame-1 macro | action, reactors, parallax |

## Render notes
- One test still per shot at quarter size, then one full-size still of shots 1, 10, 12 and 15 for Gate 2.
- Frost and cold air are shader masks and shape-keyed meshes only (style bans fluid and cloth simulations).
- Keep the village kind: villagers, if shown, are friendly background toys; no joke is at a local's expense.
- No map: hills are a local diorama. The phone's "SNOW!" tile is invented and carries a small "illustrative" tag.
- Captions, sound and the mix are added in Remotion, not Blender.
