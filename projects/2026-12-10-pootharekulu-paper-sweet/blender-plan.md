# Blender plan (draft): pootharekulu-paper-sweet

Style: `styles/lacquer-toy-3d/STYLE.md`. 1080×1920, 30 fps, Eevee. Shot lengths come from the timeline after `align`; the seconds below are estimates.
This plan feeds the `storyboard` step (shots.json + look stills for Gate 2). Build order per shot, from Finn's G01: assets and layout → materials → lighting → camera → animation → finish, then one test still before any render.
The heroes are the sweet-maker's hands and one sheet. Most shots are macro on the pot, so the toy-table scale must read through depth of field (f/2.8). No maps: Atreyapuram is a painted village sign.

## Toy library (`toys.blend`, build first)
| Toy | Build | Notes |
|---|---|---|
| Sweet-maker | Turned peg body, a sari drape as a turned cone with a lac-red border band, sphere head, painted face | Generic and unnamed. Calm, focused brow decal |
| Hands | Two oversized toy mitts with three separate turned finger pegs each (a simple bone-free hierarchy of three cylinders) | Macro hero. The three-finger peel is a keyframed pinch |
| Upturned pot | Turned dome (lathe profile), terracotta from the wood swatch warmed toward lac red, a round hole on one side | Smoke wisps: three ivory sphere chains drifting up on a seeded curve |
| Fire | Flat leaf cards (coconut fronds, leaf green → wood as they burn) and three flame cones with an emissive turmeric shader that flickers on seeded noise | Seen through the hole; no fire sim |
| Batter plate | Turned shallow dish holding an ivory glossy batter disc | |
| Cloth | A thin plane with shape keys for dip, lift and press; ivory with an indigo border stripe | No cloth sim |
| Rice sheet | A 0.2 mm plane with a translucent ivory shader (translucency + low roughness) so the key light glows through it; shape-key curl for the peel | The "paper" hero. A crumble variant breaks into 12 flat shards |
| Sheet stack | Instanced sheets that grow in height (0 → 90 → 200), and a tower of sweet boxes with marigold garlands for 500 | Escalation in L10–L12 |
| Visiting kid | Small peg toy with a cap and a backpack; frown and sneeze decals | Mocker (L5) and the sneeze gag (L9) |
| Legend woman | Same peg body as the maker in a paler palette under a warm vignette, with a small "legend" tag | L3, an illustrative flashback |
| Starch cutaway | A magnified slice of the batter layer on the pot: ivory beads (starch grains) that scale up 1.6× and merge, indigo beads (water) that rise and turn into ivory steam puffs | L15. Instanced, seeded |
| Puddle gag | A glossy indigo puddle disc that shrinks to nothing while a toy clock's hands spin | L15 joke |
| Fillings | A turned brass ghee pot with a brush, a bowl of turmeric-brown jaggery grains (instanced) | L16 |
| Finished sweet | A folded rectangle parcel of sheet layers with jaggery showing at the edge | L16 |
| GI seal | A turned medal on a ribbon: "GI · 2023" | L17 |
| Cotton statue | Reuse the statue toy from `2026-12-10-cotton-milk-statue` (engineer scaled 1.6×, ivory, on a plinth) with a small milk pour and a name tag "Sir Arthur Cotton" | L18 callback |
| Village sign | Painted toy sign "Atreyapuram" on a post, with turned coconut palms | L2 |

## Shots
| # | Line | Est. s | Set and action | Camera |
|---|---|---|---|---|
| 1 | L1 | 5.0 | Macro: three fingers lift a glowing, see-through sheet off the smoking upturned pot; on "paper" the sheet catches the light; on "pot" the camera reveals the pot is upside down | Starts macro on the sheet edge, arcs over the pot (arrival 0.4 s) |
| 2 | L2 | 4.6 | The village sign spins in on "Atreyapuram"; rows of houses with pots and smoke behind | Wide, slow crane down |
| 3 | L3 | 4.6 | Legend flashback (warm vignette): the legend woman tips a bowl of starch over a hot pot; it sets into a sheet on "sheet" | Side, slow push |
| 4 | L4 | 2.2 | The legend woman holds the sheet up to the light and grins | Face, quick push |
| 5 | L5 | 2.4 | Present day: the visiting kid frowns at a stack of sheets (tilt-talk) | Kid's eye level, slight roll |
| 6 | L6 | 1.9 | The sweet-maker lights the coconut leaves; flames glow through the pot's hole on "lights" | Low, macro on the hole |
| 7 | L7 | 3.7 | The cloth dips into the batter on "dips" and presses onto the pot on "presses"; a puff of smoke | Macro tracking the cloth |
| 8 | L8 | 2.4 | Three finger pegs pinch the sheet edge and peel it in one curl on "peel" | Extreme macro, rack focus to the sheet |
| 9 | L9 | 4.0 | A second sheet crumbles into shards on "crumbles"; the kid sneezes and a sheet flutters off the stack on "sneeze" | Two-shot, quick whip between them |
| 10 | L10 | 1.9 | The stack grows; a toy clock shows one hour; "90" sign on "ninety" | Side, push-in |
| 11 | L11 | 1.8 | Light turns to evening; the stack reaches 200; "200" sign | Same framing, light change (cut-free) |
| 12 | L12 | 2.4 | Festival boxes with marigold garlands pile up into a tower; "500" sign on "five" | Crane up the tower |
| 13 | L13 | 3.0 | The kid peers at the pot, puzzled | Face, slow push |
| 14 | L14 | 3.9 | Cutaway of the pot: fire inside, heat glow on the dome's outside; it reads as a dome stove on "stove" | Side cross-section, slow truck |
| 15 | L15 | 5.0 | Magnified batter layer: starch beads swell on "swell", water beads rise as steam on "steams"; the puddle gag shrinks beside it | Macro → pull to the puddle |
| 16 | L16 | 3.0 | Ghee brushed on, jaggery scattered, the sheet folds into a parcel on "folded" | Top-down, rotating 15° |
| 17 | L17 | 3.0 | The GI seal drops onto a pootharekulu box on "GI" | Macro, snap arrival |
| 18 | L18 | 4.2 | Far behind the village, the Cotton statue gets its milk pour; the name tag swings on "Cotton" | Rack focus from the box to the statue |
| 19 | L19 | 3.0 | Back to the three fingers lifting a sheet off the upside-down pot; matches frame 1 for the loop | Ends on the frame-1 composition |

## Render notes
- One test still per shot at quarter size, then full-size stills of shots 1, 8, 14 and 15 for Gate 2.
- The translucent sheet is the key look: test its shader first under the 3200–3800 K key so the light reads through it without looking like plastic.
- Fire, smoke and steam are emissive and instanced meshes on seeded noise; no smoke or fluid simulation.
- Captions, sound and the mix are added in Remotion, not Blender. Hindi re-voice uses the same renders.
