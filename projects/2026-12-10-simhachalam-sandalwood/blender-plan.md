# Blender plan (draft): simhachalam-sandalwood

Style: `styles/lacquer-toy-3d/STYLE.md`. 1080×1920, 30 fps, Eevee. Shot lengths come from the timeline after `align`; the seconds below are estimates.
This plan feeds the `storyboard` step (shots.json + look stills for Gate 2). Build order per shot, from Finn's G01: assets and layout → materials → lighting → camera → animation → finish, then one test still before any render.

**Respect rules for every shot:** the deity is never shown, as a toy, a silhouette, a mound or a shape. Inside the doors there is only warm light. Devotees are seen from behind. Priests and staff appear only as hands at the grinding stone. The temple is open every day, so the "hidden" visual is a glow behind half-open doors, never a locked or closed-temple sign.

## Toy library (`toys.blend`, build first)
| Toy | Build | Notes |
|---|---|---|
| Sanctum doors | Two thick wood slabs (bevelled boxes, wood grain), turmeric brass studs (sphere Array), lac-red frame; open about 15° with an emission plane behind (warm 3200 K, bloom small) | The hero frame for L1 and L14. No figure inside |
| Hill temple | Painted card hill, turned gopuram tiers in ivory and turmeric, steps as stacked boxes | Exterior only |
| Paste bowls ×3 | Turned brass bowls (turmeric, metallic 0.6) heaped with paste (displaced sphere, wood #C89B6D blended toward ivory, roughness 0.5, no clearcoat) | Paste is matte so it reads apart from the lacquer |
| Layer discs ×4 | Thin wood-and-ivory discs that stack in front of the doors on "four" | An abstract counter, never shaped like the deity |
| Hanging scale | Toy spring scale with a painted dial "~125 kg" and a paste sack on the hook | |
| Legend card set | Sepia painted card backdrop with a "legend" tag; a generic crowned king peg (legendary, no likeness); a mound of earth that glows from within; the voice is a soft beam of light from above | The found image is never shown |
| Mixer-grinder gag | Lac-red toy mixer (cylinder jar + dome lid), spins, sputters a puff of ivory spheres and droops (Simple Deform bend), face decal goes from determined to defeated | Joke L6 |
| Grinding stone | Flat grey slab with a shallow well, a sandalwood stick, two pairs of peg hands from behind | Hands only |
| Storeroom logs | Wood-grain cylinders stacked on a shelf; one hops down | |
| Queue | Switchback railings (curve + Array), 20 peg devotees from behind with small lamps, a night card sky; a rooster toy asleep on a wall with a "Z" decal | Joke L9 targets the rooster |
| Packets | Tiny ivory sachets (flattened boxes) with a lac-red stripe; a counter window; a toy plane flying one sachet over a plain sea | No land outlines, no borders |
| Crowd light | A wash of warm light that sweeps over the backs of the queue; heads tilt up (rotate X 6°) in a ripple | Reaction only |

## Shots
| # | Line | Est. s | Set and action | Camera | Motion layers |
|---|---|---|---|---|---|
| 1 | L1 | 4.4 | Half-open doors, glow behind, three paste bowls on the threshold; a wisp of scent (thin ivory curve) drifts out on "sandalwood" | Starts macro on a bowl, pulls back to the doors (arrival 0.4 s) | props, environment, parallax |
| 2 | L2 | 4.4 | Crane from the doors out to the hilltop temple; on "four" the four layer discs stack in the foreground | Crane up and out | environment, props |
| 3 | L3 | 3.2 | Legend card: the king digs; the mound begins to glow on "earth" | Slow push on the card set | action, environment |
| 4 | L4 | 3.8 | A beam of light falls on the king; he bows; a bowl of paste slides in beside him | Low angle, slight roll | action, props |
| 5 | L5 | 3.8 | The scale drops into frame with a paste sack, dial lands on "~125 kg" | Macro on the dial → tilt to hands grinding | props |
| 6 | L6 | 3.2 | The mixer-grinder spins, sputters, droops on "up" | Face push-in on the mixer, quick | action, faces |
| 7 | L7 | 2.2 | The mixer slides out; hands set a stick on the grinding stone | Over-the-shoulder, from behind | action, props |
| 8 | L8 | 4.6 | A log hops off the storeroom shelf; sticks grind on stone, paste gathers in the well on "stone" | Side truck along shelf → macro on the stone | action, props, parallax |
| 9 | L9 | 4.2 | Night: the queue winds down the switchbacks, lamps bob; the rooster sleeps on "roosters" | Wide, slow drift down the hill | environment, reactors |
| 10 | L10 | 3.0 | The doors from outside; the glow brightens step by step (three pulses) as the layers come off | Locked angle with a slow push | environment |
| 11 | L11 | 2.8 | A full paste bowl at the threshold; a devotee from behind glances at it | Face-height, slight roll | props, reactors |
| 12 | L12 | 5.4 | The bowl's paste is spooned into sachets at the counter; the stack shrinks fast; one sachet boards the toy plane on "flying" | Macro on sachets → whip to the plane | action, props, environment |
| 13 | L13 | 6.6 | Dawn card sky; the doors swing wide, light floods out over the queue from behind; heads tilt up in a ripple on "lakh" | Biggest shot: low behind the crowd, crane up toward the light | environment, reactors, parallax |
| 14 | L14 | 3.6 | Night again; the doors ease back to 15°, a fresh bowl of paste is set at the threshold; matches frame 1 for the loop | Ends on the frame-1 composition | props, environment |

## Render notes
- One test still per shot at quarter size, then one full-size still of shots 1, 3, 6 and 13 for Gate 2.
- Expected Eevee time on a 16 GB Apple Silicon Mac: measure shot 13 first (crowd instances plus the light sweep), then scale. Target under 3 s per frame.
- Keep bloom small on the door glow (style card); the light must read as warm and calm, not as a flash.
- Captions, sound and the mix are added in Remotion, not Blender.
