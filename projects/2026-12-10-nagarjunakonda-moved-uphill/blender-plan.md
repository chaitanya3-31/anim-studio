# Blender plan (draft): nagarjunakonda-moved-uphill

Style: `styles/lacquer-toy-3d/STYLE.md`. 1080×1920, 30 fps, Eevee. Shot lengths come from the timeline after `align`; the seconds below are estimates.
This plan feeds the `storyboard` step (shots.json + look stills for Gate 2). Build order per shot, from Finn's G01: assets and layout → materials → lighting → camera → animation → finish, then one test still before any render.

## Toy library (`toys.blend`, build first)
| Toy | Build | Notes |
|---|---|---|
| Archaeologists ×5 | Turned peg bodies in khaki and ivory, sphere heads, wide-brim hats (disc + half-sphere), shovels and baskets | The hero team. Hop-carry motion, never walk cycles |
| Team leader | The same peg, slightly taller, with a turned clipboard | Name tag "R. Subrahmanyam" appears only in the last shot (L15); never spoken, no invented words |
| Magazine writer | Peg body at a turned desk with a typewriter (boxes + key-cap cylinders) and a magazine card titled "1955" | Generic; no name tag. Says only his real printed words (L5) |
| Valley | Wooden-board diorama: the Krishna as a glossy indigo ribbon, ivory ruin footprints, turned palm and neem-style trees, hills on three sides | Later flooded |
| Stupa (stacking toy) | A turned drum-and-dome stupa built as 5–6 separate lathe rings plus a dome cap and a square railing ring, ivory lacquer with lac-red bands | The key prop: it un-stacks and re-stacks (L11–L12). Ring tags are blank chalk marks unless a source confirms numbering (sources row 9) |
| Other monuments | A small apsidal shrine (half-capsule), a pillared hall (peg columns on a slab), a bathing ghat (stepped blocks) | Background for the "nine" shot |
| Dam | A long lac-red and ivory masonry wall with turned sluice arches, placed downstream at the diorama's edge | One plain colour on both banks; **no state line or label** on it |
| Rising water | Glossy indigo plane keyed up in Z with turned ripple rings; the valley floor fades under it | No fluid simulation |
| Sandcastle | A turmeric sand castle (stacked cylinders + cone flags) that a ripple ring melts down | L9 gag |
| Fish | Two turned fish toys that cheer (fins up) | L3 gag |
| Foundation stone | A polished block on a rope sling with a "1955" plaque | L7 |
| Boat | A turned ferry with a striped awning and tiny tourist toys | L14 |
| Typewriter "quote card" | Paper card rising from the typewriter with the L5 quote | Real words, so no "illustrative" tag needed; source shown in captions |

## Shots
| # | Line | Est. s | Set and action | Camera | Motion layers |
|---|---|---|---|---|---|
| 1 | L1 | 4.8 | Frame 0: the team hop-carries a stupa ring up a hillside; water ripples at the bottom of frame; the dam glints in the distance on "dam" | Macro on the ring in a toy's arms, pull back up the slope to the hilltop on "hill" (arrival 0.4 s) | action, props, parallax |
| 2 | L2 | 5.6 | The dry valley in 1954: ruins dotted along the river; a "1954" sign spins in; tiny ghost toys of kings and monks fade in over the ruins on "kings" and "monks" | Wide, slow 8° orbit | environment, props |
| 3 | L3 | 5.1 | The dam wall slides in downstream; two fish toys cheer on "fish"; a ruin toy droops | Track from the dam back up the valley | props, reactors |
| 4 | L4 | 2.7 | A turned hourglass with "5 years" flips over in front of the team | Push-in | props, faces |
| 5 | L5 | 5.0 | The magazine writer types; the quote card rises out of the typewriter | Over-the-shoulder → face on "transported" | faces, props |
| 6 | L6 | 2.4 | The leader picks up a shovel; the others copy him one beat later | Face, quick push | faces, action |
| 7 | L7 | 2.6 | The foundation stone is lowered into place at the dam site with a thud and a dust puff | Low angle, crane down | action, props |
| 8 | L8 | 4.9 | Trenches open across the valley in a ripple; little finds pop up: a stone tool, a coin, a stupa ring, on their words | Top-down, rotating 15° | action, props, parallax |
| 9 | L9 | 4.7 | The water plane rises over the valley floor; a sandcastle melts on "tide"; ruins slip under | Side tracking along the shore as it climbs | environment, props |
| 10 | L10 | 3.0 | A team member stares at the big stupa, then at the steep hill, and scratches his hat (tilt-talk) | Face, slight roll | faces, body |
| 11 | L11 | 4.6 | The stupa un-stacks ring by ring on "apart"; rings hop up the hill in a line; they re-stack on top on "together" | Side cross-section of the hill, slow truck up | action, props |
| 12 | L12 | 3.7 | Macro: a toy nearly drops a ring, catches it, everyone freezes then exhales (gag) | Macro on hands, quick pull-out | faces, action |
| 13 | L13 | 4.5 | Nine monuments pop up one by one on the hilltop ("9" counter in captions), each in its valley shape | Crane up and over the hilltop | props, environment, reactors |
| 14 | L14 | 3.6 | The water rings the hill and it becomes an island; the ferry chugs in with tourists | Wide, slow pull-out to the widest shot | environment, action |
| 15 | L15 | 4.2 | Back to the slope: the team carries the last ring up; the leader's name tag "R. Subrahmanyam" swings into view; matches the frame-1 composition for the loop | Ends on the frame-1 macro | action, reactors, parallax |

## Render notes
- One test still per shot at quarter size, then one full-size still of shots 1, 9, 11 and 13 for Gate 2.
- Rising water is a keyframed plane with a shader (style bans fluid simulation). The stupa rings are simple lathe meshes, so the un-stack and re-stack is plain keyframing.
- No border anywhere: the dam is one wall on one board; never label "Telangana" or "Andhra" on screen (`doctrine/policy.md`). If the user wants the two-state fact on screen, use a caption, not a map.
- Treat the Buddhist monuments with respect: no gag lands on the stupa itself (the L12 gag is the toy's near-miss, not the monument).
- Captions, sound and the mix are added in Remotion, not Blender.
