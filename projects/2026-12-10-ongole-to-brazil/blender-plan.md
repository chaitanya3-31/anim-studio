# Blender plan (draft): ongole-to-brazil

Style: `styles/lacquer-toy-3d/STYLE.md`. 1080×1920, 30 fps, Eevee. Seconds are estimates until `align`.

## Toy library
| Toy | Build | Notes |
|---|---|---|
| Ongole cattle ×2 | Turned barrel body, cone hump, four peg legs, drooping ear discs, short horns, ivory lacquer, painted eyes | The hero toys. Hop and bob, never walk cycles |
| Herd | The same cow instanced with geometry nodes (random scale ±6%, rotation, a few spotted variants) | For the 200M shot |
| Viatina toy | The hero cow on a turned pedestal with a gold ribbon | |
| Ship | Turned hull, two masts with card sails, lac-red trim; rocks on the waves | |
| Ocean globe | A big ivory-and-indigo turned globe with **no country borders**; a dotted route arc grows from the "Nellore" pin to the "Salvador" pin | Pins labelled with town names only |
| European cow | A boxy brown toy cow; sweats (bead drops) and gets toy ticks (black beads) | Gag for L6 |
| Price board | Flip-digit toy board: "$1.44M", then "≈ $4.4M" | |
| Painting | A gilded frame on an easel | L2 joke |
| Sign | "NELORE" painted signboard on a ranch gate | L10 |

## Shots
| # | Line | Est. s | Set and action | Camera |
|---|---|---|---|---|
| 1 | L1 | 3.2 | Auction ring: the white cow on a pedestal; the price board flips to millions on "million" | Macro on the flipping digits → pull back to the cow |
| 2 | L2 | 2.5 | A gilded painting slides in beside the cow; the cow munches a grass tuft | Two-shot, push-in |
| 3 | L3 | 4.5 | Camera rides along the cow's shadow onto the ocean globe; it spins to the Nellore pin | Fast arc (0.5 s), then drift |
| 4 | L4 | 4.8 | The ship sails across the globe, two cattle on deck; it docks at the Salvador pin on "Salvador" | Tracking the ship |
| 5 | L5 | 2.4 | The cattle hop off down a plank; a toy buyer tips his hat | Low, wide |
| 6 | L6 | 2.6 | A European cow sweats under a huge toy sun, and ticks hop onto it | Face, wobble |
| 7 | L7 | 2.6 | The Ongoles stand calm, with blinks and an ear flick | Two-shot, slow push |
| 8 | L8 | 2.2 | A second ship arrives; more cattle hop off | Wide, crane |
| 9 | L9 | 2.8 | A flood of 318 toy cattle pours off a big ship (instanced) | Very wide, pull-out |
| 10 | L10 | 2.9 | The ranch gate sign is painted "NELORE" with a brush stroke on "Nelore" | Macro on the sign |
| 11 | L11 | 2.8 | A rancher toy scratches his hat (tilt-talk) | Face |
| 12 | L12 | 3.1 | Split diorama: the European cow wilts in the heat; the Nelore grazes with ticks bouncing off | Side truck across the split |
| 13 | L13 | 4.0 | The herd fills the whole tabletop; an "80%" pie-chart toy fills in | Pull out to the widest shot |
| 14 | L14 | 4.9 | The auction again: a toy cow sliced into thirds like a cake (gag); one third lifts on "third" | Macro → wide |
| 15 | L15 | 2.3 | The pieces rejoin; the board shows "≈ $4.4M" | Push-in |
| 16 | L16 | 4.5 | Back to the ship at Salvador: the two cattle step off, matching the frame-3 globe for the loop | Ends on the globe spin |

## Render notes
- The herd shots (9, 13) are the heaviest. Test them first and lower the instance count if a frame goes over 3 s.
- Never show country outlines on the globe. If a later edit adds a map of India, it must follow `doctrine/policy.md`.
