# Blender plan (draft): mud-fridge

Style: `styles/lacquer-toy-3d/STYLE.md`. 1080×1920, 30 fps, Eevee. Shot lengths come from the timeline after `align`; the seconds below are estimates from the Telugu script (lead language).
This plan feeds the `storyboard` step (shots.json + look stills for Gate 2). Build order per shot, from Finn's G01: assets and layout → materials → lighting → camera → animation → finish, then one test still before any render.

**Rules for this video.**
Fiction: a small "కథ / कहानी" tag sits top-left for the first 3 s. Clay is the one matte material in a glossy world (clearcoat 0.1), so the two pots read at once. No brand on the shop fridge.

## Toy library (`toys.blend`, build first)
| Toy | Build | Notes |
|---|---|---|
| Gowri | Small turned peg, turmeric frock, two plaits (thin tapered cylinders), painted face decals | Calm half-smile decal as default |
| Mother | Peg with a lac-red sari drape (turned cone), sphere head | Stays at the pushcart |
| Pushcart | Box on four disc wheels, slatted wood top, a cloth awning plane | Carries 3 baskets |
| Tomatoes | Instanced lac-red spheres with a green star cap | Soft ones: squashed, darker, a wrinkle normal map |
| Goats ×2 | Turned body, cone horns, ear discs | Reaction characters; they hop when soft tomatoes drop |
| Shop owner | Wide peg, moustache decal, an indigo shirt | Pat = one hand prop tapping the fridge |
| Shop fridge | Ivory box, indigo door, a 2 px scale wobble for the hum | No logo |
| Big pot, small pot | Lathe-turned terracotta, matte | The small one drops inside with a 12-frame hop |
| Sand ring | A grainy beige ring between the pots; darker when wet | Animated fill (scale Z) |
| Wet cloth | A plane with shape keys for drape | No cloth sim |
| Vapour and heat | Tiny ivory beads rising off the outer pot along curves; turmeric arrows leaving with them | Explanation shots only |
| Sun and "45°" sign | Turmeric disc with turned rays; a toy thermometer sign | The sign returns in the last shot |

## Shots
| # | Line | Est. s | Set and action | Camera |
|---|---|---|---|---|
| 1 | L1 | 5.2 | Blazing street; Gowri presses wet sand around a pot; the "45°" sign wobbles in the heat; on "mud" the camera reveals the pot inside a pot | Starts macro on her hands, pulls back fast (arrival 0.4 s) |
| 2 | L2 | 5.2 | The pushcart rolls in under a huge sun; mother arranges tomato baskets | Low tracking shot along the cart |
| 3 | L3 | 3.9 | Time-lapse: one basket in three slumps; soft tomatoes roll off; two goats hop over and eat | Top-down on the three baskets, then drop to goat height |
| 4 | L4 | 4.3 | The shop owner pats his fridge on "pats"; cold mist beads spill from the door | Face, push-in 0.3%/frame |
| 5 | L5 | 3.9 | Gowri turns away and walks back carrying two pots taller than her head | Side tracking, she enters frame left |
| 6 | L6 | 3.9 | Small pot drops into the big pot; sand pours into the gap | Cross-section cutaway, slow truck |
| 7 | L7 | 3.9 | Tomatoes go in, the wet cloth drapes on "cloth", the pot slides into shade and a breeze flag flutters | Three snap arrivals, then a slow orbit |
| 8 | L8 | 3.5 | Neighbours lean in from both sides; nothing happens; one yawns | Wide, very slow push (the joke is the slowness) |
| 9 | L9 | 4.3 | Split screen on "three": left, the cart's leftover tomatoes collapse; right, the lid lifts on firm tomatoes | Locked split, a counter sign "Day 3" spins in |
| 10 | L10 | 1.7 | Counter flips to "Day 6"; Gowri squeezes one tomato; it stays round | Macro on the tomato |
| 11 | L11 | 3.5 | The shop owner looks left and right, sneaks a hand into the pot; his eyebrows jump on "cool" | Face, quick push |
| 12 | L12 | 1.7 | Everyone turns to the pot; a big question mark toy pops out of it | Whip to the pot |
| 13 | L13 | 6.1 | Cutaway pot wall: water beads creep through the clay, lift off as vapour, turmeric heat arrows leave with them; cut to a peg wiping sweat, same beads | Macro along the wall, then match-cut to the forehead |
| 14 | L14 | 6.1 | A hot wind arrow blows across the pot; vapour beads fly off faster; the sun that wilted the cart now powers the pot | Pull out to show sun, wind and pot in one frame |
| 15 | L15 | 4.3 | Down the whole street every cart now carries two pots; the goats stare at an empty road | Long dolly down the street, ends on the goats |
| 16 | L16 | 7.0 | The shop owner reads a long paper bill (labelled illustrative); beside him the mud fridge sits under the "45°" sign; matches frame 1 | Ends on the frame-1 composition |

## Render notes
- One test still per shot at quarter size, then full-size stills of shots 1, 6, 13 and 15 for Gate 2.
- Shot 13 carries the science: keep it readable with captions off.
- The electricity bill in shot 16 is an invented document; label it illustrative (`doctrine/policy.md`).
- Captions, sound and the mix are added in Remotion, not Blender.
