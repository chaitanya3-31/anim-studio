# NOTES: nagarjunakonda-moved-uphill

## 2026-12-10
- Created from pitch #17 in `docs/pitches/andhra-pradesh.md`. The user asked for character-driven story scripts built for Blender + Claude, not fact lists.
- Style: draft `lacquer-toy-3d` (Blender route). Its look frame isn't approved yet.
- Title idea: "They Carried An Ancient City's Monuments Up A Hill Before The Flood".
- Script draft `script.en.json`: 15 lines, 218 words, about 60–62 s at the format's pace. Arc: archaeologists carry monuments up a hill before a dam floods the valley → 1954, the ruins of Vijayapuri → a lake is coming (good for fish) → a five-year deadline → a 1955 writer: "How can any one think that the monuments can be transported?" → the team picks up shovels anyway → 1955 foundation stone, 100+ sites, 1967 the valley goes under → "how do you carry a building up a hill?" → piece by piece, apart and back together → the world's heaviest stacking toy → nine monuments rise on the hilltop → the hill becomes an island → loop to the team carrying the last piece.
- "Wait" lands at about 61% of the estimated runtime (L10 starts at ~38 s of ~62 s).
- Hedges and facts: the island is in Palnadu district, Andhra Pradesh; the dam straddles Telangana and Andhra, and Nagarjuna Sagar town is in Telangana (row 2), so the script never places the town or the whole dam in Andhra. The museum founding year conflicts (1966 vs 1978) and is left out. "Five years" is one magazine's figure (row 6). "Taken apart piece by piece" is inferred from "rebuilt" (row 9).
- Format deviation: the "mocker" is a real 1955 magazine writer, quoted in his own printed words (row 6) with a middle phrase cut ("…" on screen). He is a generic toy with no name tag. No words are invented for him.
- One personal name, held late: the team leader's name tag "R. Subrahmanyam" appears on screen in the last shot only, never spoken, no invented words (row 3).
- **Dramatised:** the team picking up shovels "anyway", the hourglass, the sandcastle and the cheering fish, the near-drop of a ring, the leader's gestures. The dig, the deadline, the dates, the nine monuments and the island are sourced.
- No map: the valley and dam are one local diorama; the state border is never drawn or labelled.
- **Gate 1: not passed yet.** Before showing the approval table:
  1. Find how the monuments were moved (dismantled, numbered, reassembled) in the ASI guidebook or the *Nagarjunakonda 1954–60* excavation memoir (row 9). If numbering is confirmed, the ring tags in the blender plan can carry numbers; if not, they stay blank chalk marks.
  2. Find a second site for "about five years" (row 6), "100+ sites" (row 8) and "nine monuments" (row 10; esamskriti couldn't be opened).
  3. Confirm that the reservoir had covered the valley by 1967 (row 7 gives completion and water release, not the filling date) or soften L9 to "by the late 1960s".
  4. Re-open a source for Nagarjuna Sagar town being in Telangana (only the pitch file says so here).
- Hindi script waits for English approval (same line IDs).

## 2026-12-10: Hindi and Telugu scripts
- Wrote `script.hi.json` (15 lines, **218 words**, hook 19 words, est. 68.1 s) and `script.te.json` (15 lines, **153 words**, hook 13 words, est. 66.6 s). Both are inside their word targets (Hindi 170–220, Telugu 115–160). `check_lang.py`: 0 problems. `brief.json` languages are now en, hi, te.
- Written before Gate 1 on the English. If the English changes at Gate 1, these change with it (same line IDs, beats, sources and anchor names).
- **The pace is unmeasured.** The seconds are words ÷ 3.2 (Hindi) and words ÷ 2.3 (Telugu), not timed against a voice. Measure on the first recorded read.
- Transcreated, not translated. What changed from the English:
  - Running words: dam → "बाँध" / "ఆనకట్ట"; monuments → "स्मारक" / "కట్టడాలు"; monks → "भिक्षु" / "భిక్షువులు". Hindi uses one verb for carrying, "ढोना" (L1, L5, L11, L15), so the loop lands; Telugu uses "మోయడం" and, for putting back together, "పేర్చడం" (to stack), which sets up L12.
  - L2: Hindi says "कृष्णा नदी" (adds the word "river" so Krishna isn't heard as a person's name).
  - L3 joke: "great news for fish, terrible news for ruins" → "मछलियों की मौज, खंडहरों की शामत" / "చేపలకు పండగ, శిథిలాలకు గండం" (rhythmic pairs).
  - L4: "deadline" → "मोहलत" / "గడువు".
  - L5 quote: translated plainly from the printed 1955 English, still inside quote marks, nothing added: "कोई कैसे सोच सकता है कि स्मारकों को ढोया जा सकता है?" / "కట్టడాలను తరలించవచ్చని ఎవరైనా ఎలా అనుకోగలరు?". The `show` line keeps the "…" where the middle phrase is cut and the "(a magazine writer, 1955)" tag. The on-screen words are now a translation of an English original: decide at Gate 1 whether the captions should show the original English quote instead.
  - L8: "Stone Age" → "पाषाण युग" / "రాతియుగం" (the school words); "the diggers uncover" → "खुदाई में … निकलती हैं" / "తవ్వకాల్లో … బయటపడతాయి".
  - L9: "a sandcastle at high tide" → "ज्वार में रेत का घरौंदा" / "సముద్రం పోటుకు ఇసుక గూడులా" (the sand houses children build). The Hindi is clipped: "बाँध तैयार, और घाटी ग़ायब".
  - L12: "stacking toy" → "जोड़ने वाला खिलौना" (a put-together toy) / "పేర్చే బొమ్మ"; "nobody's allowed to lose a piece" → "एक भी टुकड़ा खोना मना है" (signboard phrasing) / "ఒక్క ముక్కా పోగొట్టకూడదు".
  - L13: "in the same shape they had in the valley" → "हूबहू वैसे, जैसे घाटी में थे" / "లోయలో ఎలా ఉండేవో అచ్చం అలాగే".
- No state is named in either script, and nothing is added about the border, the town or the museum year.
- Numbers and hedges kept: about five years ("क़रीब पाँच साल" / "దాదాపు ఐదేళ్లు"), more than a hundred sites ("सौ से ज़्यादा" / "వందకు పైగా"), nine monuments, 1954, 1955, 1967.
- `show` mirrors the English `show` line by line (10 Dec 1955; "3rd–4th century CE" on L2 as "3री–4थी सदी ईस्वी" / "క్రీస్తు శకం 3–4 శతాబ్దాలు"; L9 "under the lake"; L13 "original form"), with digits, no danda and no closing full stop.
- Lines to listen to: Hindi L12 ("जोड़ने वाला खिलौना": Hindi has no everyday word for a stacking toy); Hindi L2 (19 words); Telugu L2 (two possessives before "నగరం"); Telugu L5 ("పైకే అనేస్తాడు" for "doubts it out loud").
- Title options, Hindi:
  1. डूबने से पहले नागार्जुनकोंडा के स्मारक पहाड़ी पर कैसे चढ़े?
  2. बाँध आने वाला था, तो पुरातत्वविदों ने इस घाटी के साथ क्या किया?
  3. नागार्जुनकोंडा के स्मारक देखने लोग नाव से क्यों जाते हैं?
- Title options, Telugu:
  1. ఆనకట్ట నీళ్లు రాకముందు నాగార్జునకొండ కట్టడాలను ఏం చేశారు?
  2. నాగార్జునకొండ కట్టడాలు కొండ మీదికి ఎలా ఎక్కాయి?
  3. నాగార్జునకొండకు పడవలో ఎందుకు వెళ్తారు?

## 2026-12-12: recheck before the Mac build
- Captions (`show`) rewritten to match the spoken words exactly, numbers as digits: en L2, L4, L5, L7, L8, L9, L11, L12, L13, L14, L15; hi L2, L4, L5, L7, L8, L9, L11, L12, L13, L14, L15; te L2, L4, L5, L7, L8, L9, L11, L12, L13, L14. Any extra on-screen detail they carried (exact dates, precise figures, labels) moved to the line's `card` field.
- `python scripts/check_scripts.py` reports 0 problems. Gate 1 is still open.
