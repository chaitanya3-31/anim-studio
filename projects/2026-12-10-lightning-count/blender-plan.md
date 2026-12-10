# Blender plan (draft): lightning-count

Style: `styles/lacquer-toy-3d/STYLE.md`. 1080×1920, 30 fps, Eevee. Shot lengths come from the timeline after `align`; the seconds below are estimates from the Telugu script (lead language).
This plan feeds the `storyboard` step (shots.json + look stills for Gate 2). Build order per shot, from Finn's G01: assets and layout → materials → lighting → camera → animation → finish, then one test still before any render.

**Rules for this video.**
Fiction: a small "కథ / कहानी" tag sits top-left for the first 3 s. Safety comes first: nobody is hurt, nobody is near the palm when it is hit, and the crew shelters **inside** the school, never on a veranda or under a roof edge. An on-screen card in shot 14 reads "30 సెకన్లలోపు ఉరుము వినిపిస్తే లోపలికి వెళ్లండి / 30 सेकंड से पहले गरज सुनाई दे, तो अंदर जाइए".

## Toy library (`toys.blend`, build first)
| Toy | Build | Notes |
|---|---|---|
| Chitti | Small turned peg, indigo school pinafore, a satchel box on her back, painted face decals | Counting = number discs popping above her raised hand |
| Uncle | Peg with a towel turban (torus), a sickle prop | Tilt-talk ±4° when he scoffs |
| Workers ×11 | Simple pegs in four colours, instanced | With the uncle they make the 12 |
| Paddy field | Rows of instanced turmeric cones on a leaf-green board; cut rows lie flat | Flat, so the palm reads as the tallest thing |
| Palmyra palm | A tall dark cylinder with a fan of leaf discs | Splits along a pre-cut seam; an emissive crack, no fire |
| Storm bank | Stacked indigo-to-ink spheres sliding in on a rail | Sky colour animates turmeric dusk → ink |
| Lightning | An emissive zigzag mesh shown for 2 frames, plus a 1-frame ivory flash on the world light | No strobing: at most 3 flashes a second (photosensitivity) |
| School | A brick-red box with a tiled roof, a painted board "బడి / SCHOOL", one window | Shelter; interior shot through the window |
| Distance board | A long wooden ruler with pegs at 5, 3 and 2 km, and a small cloud toy that hops along it | Explanation shots only |
| Sound ring | An expanding turmeric torus that crawls along the ruler, 1 km per 3 beats | Shows sound being slow |

## Shots
| # | Line | Est. s | Set and action | Camera |
|---|---|---|---|---|
| 1 | L1 | 4.8 | Dark cloud bank over a golden field; Chitti stands with one hand up, fingers folding one by one; behind her, 12 sickles freeze mid-swing | Starts macro on her fingers, pulls back to the frozen field (arrival 0.4 s) |
| 2 | L2 | 4.3 | Golden-hour field, most rows cut; a "12" sign hops over the crew; one uncut field glows | High wide, slow 8° orbit |
| 3 | L3 | 3.9 | A tiny flash on the far horizon; number discs 1, 2, 3 pop above her hand | Over her shoulder toward the horizon |
| 4 | L4 | 1.3 | Discs race to 15; a soft rumble ring rolls in across the field | Push in on the "15" disc |
| 5 | L5 | 3.9 | The uncle wipes his sickle and waves her off; three tiny toy villages sit on the horizon on "three" | Face, tilt-talk |
| 6 | L6 | 3.5 | Chitti keeps her hand up, eyes on the sky | Low angle, slight push |
| 7 | L7 | 1.7 | The cloud bank slides over; the sky turns ink; a buffalo toy looks up | Crane up into the sky, then drop to the buffalo |
| 8 | L8 | 2.6 | Flash; discs stop at 9 | Snap zoom on the "9" |
| 9 | L9 | 1.3 | Flash; discs stop at 6; the crew glance at each other | Snap zoom on the "6", wider than the last |
| 10 | L10 | 5.7 | The uncle points at the tall palm like a seat number; a cinema-ticket toy pops over it | Whip pan from the uncle to the palm |
| 11 | L11 | 3.0 | Chitti shouts; a "2 km" disc flashes red; her arm points at the school | Face, hard push, then whip to the school |
| 12 | L12 | 2.2 | Freeze; a big question mark toy lands on her counting hand | Macro on the hand |
| 13 | L13 | 6.1 | Distance board: the flash crosses in one frame, the sound ring crawls after it, 3 beats per kilometre | Side-on truck along the ruler |
| 14 | L14 | 6.5 | The cloud toy hops 5 → 3 → 2 km toward a tiny field toy; the 30-second safety card appears | Same ruler, pull back to show how close it is |
| 15 | L15 | 4.8 | Diagram of the flat field with one tall palm; a dotted line drops from the cloud to the palm top | Low wide, palm centred |
| 16 | L16 | 3.9 | The crew runs into the school; through the window, a bolt splits the far palm along its seam; everyone inside jumps | Tracking with the run, then locked behind the window frame |
| 17 | L17 | 4.8 | Inside, the next flash lights 12 faces; 12 hands go up with hers; discs 1, 2, 3 pop over all of them; matches frame 1 | Ends on her raised hand, the frame-1 composition |

## Render notes
- One test still per shot at quarter size, then full-size stills of shots 1, 13 and 16 for Gate 2.
- Flashes: cap at 3 a second and keep the full-frame white to 1 frame. Check the cut against a photosensitivity guideline before Gate 3.
- Thunder is sound design in Remotion: it must land on the counted word, so cue it from the timeline anchors, never by hand.
- Captions, sound and the mix are added in Remotion, not Blender.
