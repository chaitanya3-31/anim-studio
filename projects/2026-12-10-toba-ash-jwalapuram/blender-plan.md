# Blender plan (draft): toba-ash-jwalapuram

Style: `styles/lacquer-toy-3d/STYLE.md`. 1080×1920, 30 fps, Eevee. Shot lengths come from the timeline after `align`; the seconds below are estimates.
This plan feeds the `storyboard` step (shots.json + look stills for Gate 2). Build order per shot, from Finn's G01: assets and layout → materials → lighting → camera → animation → finish, then one test still before any render.

## Toy library (`toys.blend`, build first)
| Toy | Build | Notes |
|---|---|---|
| Mum | Turned peg body (lathe profile, Screw modifier), sphere head, a leaf-green wrap as a flattened torus, hair bun sphere, painted face decals | The hero. Holds a stone in a mitten hand (sphere) |
| Dad | Taller peg body, indigo wrap, beard decal | Doubles as the "measuring stick" in L8–L10 |
| Kid | Small peg body, turmeric wrap, big dot eyes | Says the L6 line (tilt-talk) |
| Stone tools | Low-poly flakes: an icosphere with 6–8 faces cut by Boolean planes, ivory-grey lacquer with sharp bevel highlights | Same tool mesh above and below the ash, with a ±10% scale variant |
| Buffalo | Turned barrel body, curved horn tubes, ink lacquer; a tuft of hair (curve with thickness) that gets "trimmed" | L3 gag |
| Volcano (far) | Painted card cone on the horizon with a turned smoke column (stacked spheres scaling up) | Never closer than the backdrop |
| Globe | Ivory-and-indigo turned globe with **no borders and no country shapes**: one lac-red dot for the valley, one tiny smoking cone for Toba, a dotted arc between them | L1 cutaway only |
| Ash fall | Instanced grey flake cards (geometry nodes, seeded noise for drift, frame-driven Z); not a particle sim | Grey #8C8A86 kept outside the palette count as "weather" |
| Ash layer | A grey plane with a displacement texture; its Z rises by keyframes (ankle → knee → over Dad's head) | No simulation. A soft-grey shader ramp keeps the lacquer look |
| Rain | Thin ivory streak cards falling on a loop; ripple rings on the ash surface | L9 |
| Trench cut | A cross-section block: wood-brown soil, a grey ash band, wood-brown soil on top, with tool meshes embedded in the lower and upper soil | L11–L14; built like a layer cake on the board |
| Bookmark | A long lac-red ribbon card with a turned tassel that slides into the ash band | L13 metaphor prop |
| Archaeologists ×3 | Peg bodies in khaki-turmeric with caps, brushes and a turned trowel | Generic; no name tags (no names in this script) |
| Bones sign | A small painted sign "BONES FOUND: 0" with a question mark hanging off it | L16 gag |

## Shots
| # | Line | Est. s | Set and action | Camera | Motion layers |
|---|---|---|---|---|---|
| 1 | L1 | 5.0 | Valley diorama, family chipping stone; the first grey flakes drift in and one lands on the kid's nose on "ash"; on "volcano" a quick cutaway to the borderless globe with the dotted arc, then back | Frame 0 macro on the kid's nose and a flake, pull back to the family (arrival 0.4 s); whip to globe and back | action, props, parallax |
| 2 | L2 | 3.9 | Wide valley: river, turned trees, the family in front; a painted "~74,000 years ago" sign spins in | Slow crane down into the valley | environment, props |
| 3 | L3 | 4.1 | Mum knaps a stone (three chip sparks); cut-in: a buffalo gets a neat haircut from a stone tool on "haircut" | Macro on the stone → whip to the buffalo two-shot | action, faces, props |
| 4 | L4 | 3.8 | Horizon card: the volcano puffs a huge smoke column on "erupts"; the family turn their heads together | Push-in from behind the family toward the horizon | action, reactors, environment |
| 5 | L5 | 4.3 | Sky card tweens to grey; ash flakes fill the frame; Mum tries to brush a flake off and it won't melt (gag) | Low angle looking up at the falling ash, slow roll 4° | environment, faces |
| 6 | L6 | 4.0 | The kid looks at grey hills, tilt-talks the line, face decal switches to worried | Face, push-in 0.3%/frame | faces, body |
| 7 | L7 | 1.7 | Mum, calm decal, picks up another rock and taps it | Face, quick push | faces, action |
| 8 | L8 | 2.0 | Ash plane rises to Dad's ankles; a painted tick mark appears on Dad | Side, track left | environment, props |
| 9 | L9 | 3.0 | Rain streaks wash grey down the hills; the ash rises to Dad's knees on "knee-deep" | Wide, crane up 10° | environment, action |
| 10 | L10 | 3.0 | The ash rises past Dad's head; only his hand with a stone pokes out (gag); the family has hopped up onto a ledge | Pull back to wide (joke lands on "Dad") | environment, reactors |
| 11 | L11 | 4.3 | Hard cut 1 of 2 to the present: the same valley with green fields; three archaeologists cut a trench; the camera drops into the trench wall | Crane down into the trench | action, environment |
| 12 | L12 | 3.6 | An archaeologist scratches her cap, looking at the layered wall (tilt-talk) | Face, slight roll | faces, body |
| 13 | L13 | 4.3 | The red bookmark ribbon slides into the grey band; labels "older" (below) and "younger" (above) pop in on their words | Side cross-section, slow truck right | props, environment |
| 14 | L14 | 4.4 | Brushes reveal a tool below the band, then a tool above it; both tools float up and turn side by side, matching | Macro, tilt from bottom to top of the wall | action, props |
| 15 | L15 | 5.2 | Split diorama: on one side the family toys grown into a bigger family group, on the other a new group arriving; two archaeologist toys argue (tilt-talk) | Truck across the split | reactors, faces |
| 16 | L16 | 4.2 | The "BONES FOUND: 0" sign swings in; an archaeologist shrugs | Face, push-in | props, faces |
| 17 | L17 | 3.8 | Hard cut 2 of 2 back to the ancient valley: grey flakes falling, Mum picks up another rock; matches the frame-1 composition for the loop | Ends on the frame-1 macro | action, reactors, parallax |

## Render notes
- One test still per shot at quarter size, then one full-size still of shots 1, 10, 13 and 17 for Gate 2.
- The ash-fall instancer is the heaviest layer: cap it at ~4,000 flakes and test shot 5 first. Target under 3 s per frame on the 16 GB Mac.
- Ash, rain and the rising layer are keyframed meshes and shaders only (style bans fluid and cloth simulations).
- The globe in shot 1 carries no borders or country shapes (`doctrine/policy.md`).
- Captions, sound and the mix are added in Remotion, not Blender.
