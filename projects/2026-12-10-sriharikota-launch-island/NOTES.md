# NOTES: sriharikota-launch-island

## 2026-12-10
- Created from pitch #12 in `docs/pitches/andhra-pradesh.md`. The user asked for character-driven story scripts built for Blender + Claude, not fact lists.
- Channel: india-history-hi with Hindi as the lead language (Chandrayaan-3 and Mangalyaan are big for Indian viewers). The pitch's format was short-explainer-60s; it is told here as short-story-60s. The English script comes first for Gate 1.
- Style: draft `lacquer-toy-3d` (Blender route). Its look frame isn't approved yet.
- Title idea: "Why Every Indian Moon Rocket Leaves From This One Island" · "चंद्रयान और मंगलयान एक ही टापू से क्यों उड़े?"
- Script draft `script.en.json`: 17 lines, 225 words, about 62–64 s at the format's pace. Arc: Chandrayaan-3 and Mangalyaan leave from one island → 1968, maps → a grain of rice between lagoon and sea → no roads → jeep, boat → hand-pushed trolley all night → sunrise to watch the tide → a plane rented from a newspaper → 1969, the job → a rocket small enough for your living room → "why all that for one island?" → Earth's spin, about 1,600 km/h here → launch east for free speed → sea to the east → Mars 2013 → Moon 2023 → loop to the trolley island.
- "Wait" lands at about 60% of the estimated runtime (L11 starts at ~39 s of ~64 s).
- Format deviation: the "mocker" beat is the island itself (no roads, row 6), not a quoted doubter.
- Facts handled: Sriharikota is now in Tirupati district (formerly Nellore); SHAR's own page still says Nellore (row 3). The script says only "in Andhra". Nothing is said about people who lived on the island or any relocation (not sourced; left out on purpose).
- No personal names. The 1968 team leader (Pramod Kale in ThePrint) is a generic toy called "the leader"; his wish to see the tide is paraphrased, not quoted.
- **Dramatised:** the team poring over maps in a room, the "nervous house-hunters" look in the plane, the snail overtaking the trolley, the toy living room. The journey steps themselves are from ThePrint (row 6).
- No map of India: a local coastline card and a borderless globe only.
- **Gate 1: not passed yet.** Before showing the approval table:
  1. Find a second site for the 1968 expedition and the rented plane (row 6), ideally a Pramod Kale interview or an ISRO history, and a better second site for 1968 (row 4).
  2. Find a second site for the RH-125's size (row 9) or soften the living-room joke.
  3. Re-check the "about 1,600 km/h" calculation (row 11) against a launch-physics source that gives a latitude formula.
  4. Confirm the format change (short-explainer → short-story) and the channel (india-history-hi, Hindi lead) with the user.
- Hindi script waits for English approval (same line IDs). Measure its length: Hindi usually runs longer, so trim L8 or L13 first if needed.

## 2026-12-10: Hindi and Telugu scripts
- Wrote `script.hi.json` (17 lines, **220 words**, hook 14 words, est. 68.9 s) and `script.te.json` (17 lines, **160 words**, hook 10 words, est. 69.4 s). Both sit at the top of their word targets (Hindi 170–220, Telugu 115–160). `check_lang.py`: 0 problems. `brief.json` languages are now en, hi, te.
- Written before Gate 1 on the English. If the English changes at Gate 1, these change with it (same line IDs, beats, sources and anchor names).
- **The pace is unmeasured.** The seconds are words ÷ 3.2 (Hindi) and words ÷ 2.3 (Telugu), not timed against a voice. Measure on the first recorded read.
- Transcreated, not translated. What changed from the English:
  - "Skinny island" (L1, L11) → "दुबला-पतला टापू" / "బక్కపలచని దీవి", the words used for a skinny person.
  - L2: "need a launch site, so they pore over maps" is one clause (the scientists comb maps for a launch site) to save words.
  - L3: "lagoon" → "झील" / "సరస్సు". The lagoon is Pulicat Lake, a "lake" in both languages; neither has an everyday word for lagoon.
  - L4: "दिक़्क़त बस एक" / "ఒకటే చిక్కు".
  - L7: Hindi says "किनारे" (the shore) for the beach. The leader is "लीडर" / "లీడర్".
  - L8: the house-hunters joke is kept: "जैसे घर ख़रीदने निकले घबराए लोग" / "ఇల్లు కొనేముందు కంగారుపడేవాళ్లలా".
  - L9: "gets the job" → "टापू की नौकरी पक्की" / "దీవికి ఉద్యోగం ఖాయం".
  - L10: "living room" → "आपके कमरे में" (your room) / "మీ హాల్లో" (the hall, which is what a living room is called). A joke only, no number.
  - L11: "why go through all that" → the Hindi idiom "इतने पापड़ क्यों बेले?" / "ఇన్ని తిప్పలెందుకు?".
  - L13: the bus-and-ball picture is kept. The Hindi is clipped to "तो यह रफ़्तार मुफ़्त" (the earlier note said to trim L8 or L13 first).
  - L14: "splashes down far from anyone's roof" → "छपाक, किसी की छत से कोसों दूर" / "నీళ్లలో బుడుంగ్" (splash sound words; బుడుంగ్ matches the well-pebble script).
  - L15–L16: "मंगल को रवाना" / "चाँद को रवाना" as a repeated headline phrase; Telugu uses "చందమామ" for the Moon.
  - L17: Telugu says the trolley before the island (the natural order). Anchors are by name, so each still lands on its own word.
- Nothing is added about people who lived on the island or any relocation. Nothing says which way Mangalyaan or Chandrayaan-3 flew. The place is "आंध्र" / "ఆంధ్ర" only, as in the English.
- L12 "about 1,600 km/h" is "क़रीब सोलह सौ किलोमीटर प्रति घंटा" / "గంటకు దాదాపు పదహారు వందల కిలోమీటర్ల వేగంతో"; the `speed` anchor sits on "सौ" / "వందల" (English: "hundred").
- "Chandrayaan-three" is "चंद्रयान-तीन" / "చంద్రయాన్-మూడు", hyphenated into one word like the English, so the `moon` anchor in L1 is the whole hyphenated word.
- `show` mirrors the English `show` line by line (the dates on L10, L15 and L16; L8 without the simile), with digits, no danda and no closing full stop.
- Lines to listen to: Hindi L8 (20 words, the longest); Hindi L13 (verbless middle); Telugu L7 ("పోటు" for the tide coming in may be less familiar inland); Telugu L8 (14 words).
- Title options, Hindi:
  1. चंद्रयान और मंगलयान एक ही टापू से क्यों उड़े?
  2. जिस टापू पर एक सड़क तक नहीं थी, वहाँ से भारत के रॉकेट क्यों उड़ते हैं?
  3. श्रीहरिकोटा ही क्यों? चावल के दाने जैसे टापू का राज़
- Title options, Telugu:
  1. చంద్రయాన్, మంగళయాన్ రెండూ ఒకే దీవి నుంచి ఎందుకు ఎగిరాయి?
  2. రోడ్డే లేని దీవిని రాకెట్ల కోసం ఎందుకు ఎంచుకున్నారు?
  3. శ్రీహరికోటే ఎందుకు? బియ్యపు గింజలాంటి దీవి కథ

## 2026-12-12: recheck before the Mac build
- Captions (`show`) rewritten to match the spoken words exactly, numbers as digits: en L2, L4, L8, L9, L10, L12, L15, L16; hi L8, L10, L15, L16; te L8, L10, L12, L15, L16. Any extra on-screen detail they carried (exact dates, precise figures, labels) moved to the line's `card` field.
- `python scripts/check_scripts.py` reports 0 problems. Gate 1 is still open.
