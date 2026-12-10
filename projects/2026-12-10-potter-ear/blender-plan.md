# Blender plan (draft): potter-ear

Style: `styles/lacquer-toy-3d/STYLE.md`. 1080×1920, 30 fps, Eevee. Shot lengths come from the timeline after `align`; the seconds below are estimates from the Telugu script (lead language).
This plan feeds the `storyboard` step (shots.json + look stills for Gate 2). Build order per shot, from Finn's G01: assets and layout → materials → lighting → camera → animation → finish, then one test still before any render.

**Rules for this video.**
Fiction: a small "కథ / कहानी" tag sits top-left for the first 3 s. The potter's poor sight is shown with dignity: half-closed eyes and sure hands, never groping or stumbling. The joke is always on the buyer's pride.

## Toy library (`toys.blend`, build first)
| Toy | Build | Notes |
|---|---|---|
| Potter (grandmother) | Turned peg, ivory sari drape, white hair bun (sphere), half-closed eye decals, one large hand prop with a knuckle | Her hand is the hero prop: build it with care |
| Buyer | Peg in a glossy indigo shirt, sunglasses decal, a wallet prop | Tilt-talk when he scoffs |
| Shiny car | A glossy indigo box-car on disc wheels, clearcoat 0.8 | No badge |
| Pots ×40 | Instanced matte terracotta pots in rows on a packed-earth board | Matte clay in a glossy world |
| Painted pot | A bigger pot with lac-red and turmeric floral bands, clearcoat 0.6 | A hairline crack is modelled under the paint, invisible until the cutaway |
| Plain pot | Same shape, bare clay | The honest one |
| Ring and thud | Ring: three turmeric torus rings expanding from the tap. Thud: one flat grey disc that drops and stops | The audience must be able to see the two sounds with the sound off |
| Comparison props | A brass school bell; a rice sack (squashed cylinder with a tie) | Pop in beside the pots for the similes |
| Kitchen | A tiled board with a glossy indigo puddle plane spreading from the pot | Shot 11 only |
| Cutaway wall | A curved section of pot wall with a displace-wave travelling through it; a thin dark crack plane | The wave stops dead at the crack |

## Shots
| # | Line | Est. s | Set and action | Camera |
|---|---|---|---|---|
| 1 | L1 | 5.2 | The grandmother's knuckle hovers at the beautiful painted pot; she shakes her head; a "NOT FOR SALE" tag swings onto it | Starts macro on the knuckle, pulls back to her face (arrival 0.4 s) |
| 2 | L2 | 3.9 | A sunny yard: 40 pots in rows, a "40" sign hops over them | Low dolly along the rows |
| 3 | L3 | 4.3 | The shiny car noses into the yard; the buyer points at the painted pot and fans out double the notes | Reflection of the pot in the car door, then the buyer |
| 4 | L4 | 3.5 | One knuckle rap; a flat grey disc drops out of the pot on "thud" | Macro on the knuckle |
| 5 | L5 | 3.0 | She slides the painted pot behind her and holds out a plain one | Side-on, slow push |
| 6 | L6 | 4.3 | The buyer laughs and taps his own sunglasses | Face, tilt-talk |
| 7 | L7 | 4.3 | She raps the plain pot: turmeric rings spread wide; a school bell pops in beside it | Wide enough to hold all three rings |
| 8 | L8 | 4.3 | She raps the painted pot: the grey disc drops again; a rice sack lands beside it | Same framing as shot 7, for the comparison |
| 9 | L9 | 4.3 | She leans close to the painted pot as if listening to it, one finger to her lips | Face and pot, shallow depth of field |
| 10 | L10 | 3.5 | The notes change hands; the car drives off with the painted pot on the back seat; the buyer grins in the mirror | Tracking with the car, then it exits frame |
| 11 | L11 | 3.5 | A "3 days later" card; the buyer stands in a kitchen puddle holding the empty pot | Top-down on the spreading puddle, then tilt up to him |
| 12 | L12 | 2.2 | Freeze on her knuckle; a question mark toy pops off it | Macro on the knuckle |
| 13 | L13 | 5.2 | Cutaway of the plain pot's wall: the wave runs all the way round and the rings spread out | Slow orbit round the cutaway |
| 14 | L14 | 4.8 | Cutaway of the painted pot: the wave hits a hair-thin crack and stops; the grey disc drops | Push in on the crack |
| 15 | L15 | 3.5 | The paint layer peels back like a sticker to show the crack beneath; an eye icon is fooled, an ear icon lights up | Macro along the crack |
| 16 | L16 | 4.3 | She hands him the plain pot and tucks the notes away; a tiny "FEES" tag pops on them | Two-shot, slight push |
| 17 | L17 | 5.2 | The painted pot still sits in the yard under its "NOT FOR SALE" tag, the grandmother beside it; matches frame 1 | Ends on the frame-1 composition |

## Render notes
- One test still per shot at quarter size, then full-size stills of shots 1, 7, 8 and 14 for Gate 2.
- Shots 7 and 8 are a pair: identical camera and light, so the only change is ring against thud.
- The ring and the thud are recorded or licensed sounds chosen in the `sound` step; both must be free for commercial use (`doctrine/audio.md`).
- Captions, sound and the mix are added in Remotion, not Blender.
