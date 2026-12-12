# NOTES: kursura-beach-submarine

## 2026-12-10
- Created from pitch #19 in `docs/pitches/andhra-pradesh.md`, as a story script for the Blender route.
- Channel `stories-shorts`, lead language English.
- Style: draft `lacquer-toy-3d`. Its look frame isn't approved yet.
- Research on the move: no page I opened describes **how** the submarine was moved from the water onto the beach and set on its concrete bed. Sources give only the outcome (hauled ashore, concrete foundation), the time (18 months) and the cost (about ₹5.5 crore). Wikipedia's "towed 600 metres" is uncited, and the NSDRC / ONGC / Port Trust involvement is a search excerpt. So, as briefed, the story is built on its service life and second life, and the "Wait…" explains how any submarine sinks and rises (ballast tanks).
- Script draft `script.en.json`: 17 lines, 229 words (house tokenizer), about 61 s at the format's estimate. Arc: a submarine on a city beach with a queue → commissioned in Riga, 1969 → longer than a jumbo jet, built to hide → 31 years at sea → retired in 2001, a scrap dealer eyes it → its big sister, India's first submarine, scrapped but for her fin → "this one has other plans" → haul it out as a museum → 18 months → about ₹5.5 crore for a parking spot → a concrete bed on RK Beach → "how does a submarine sink and rise?" → ballast tanks flood, air blows them out → museum since August 2002, billed as South Asia's first → INS Kursura → it never dives again, but people queue to climb inside (loop).
- "Wait…" lands at about 66% of the word count (L12).
- No personal names. The vessel's name, INS Kursura, is held to L16.
- Hedges:
  - "Billed as South Asia's first" (row 14): the sources disagree (South Asia, Asia, "fourth in the world").
  - Dates: decommissioning 27 or 28 Feb 2001 and opening 14 or 24 Aug 2002 differ by source; the screen shows only "2001" and "Aug 2002".
  - 18 months rests on yovizag and an uncited Wikipedia line (row 9).
  - Big sister: INS Kalvari (row 7) is not named on screen; "big sister" means the older lead boat of the same class.
- **Dramatised** (invented lines for generic characters): the scrap dealer's "That's a lot of pressure cookers." (L5) and the generic scrap dealer himself; the tourist kid's head tilt (L12); "this one has other plans" (L7) personifies the submarine.
- Format deviation: the "mocker" is a generic scrap dealer plus the real fate of its sister boat, not a real person's quote.
- **Gate 1: not passed yet.** Before showing the approval table:
  1. Look for a 2001–02 press report (The Hindu, Times of India, Navy press release) on how she was brought ashore; if found, consider making the move the "Wait…" turn.
  2. Find a primary or press source for "18 months" (row 9).
  3. Re-try the Indian Navy page (indiannavy.nic.in/node/1077) to upgrade rows 2 and 6 from search excerpts to read.
  4. Open the Boeing 747-8 length page (row 4) or keep the comparison as yovizag's.
  5. Check the museum's current opening days before keeping "people still queue" as a daily claim (Incredible India lists it closed on Mondays; the line doesn't say "every day").
- Hindi script waits for English approval.

## 2026-12-10: Hindi and Telugu scripts
- Wrote `script.hi.json` (220 words, hook 16) and `script.te.json` (160 words, hook 12). Same line IDs, beats, sources and anchor names as the English draft; `check_lang.py` prints 0 problems. Both sit at the top of their word range. They follow the unapproved English draft: if Gate 1 changes the English, both change with it.
- **Pace is unmeasured.** `estSeconds` is only words ÷ 3.2 (Hindi) and words ÷ 2.3 (Telugu), about 69 s; measure on the first Hindi and Telugu voice takes.
- Transcreated, not translated. What changed from the English (no fact, number or hedge changed):
  - "rush-hour train" → "ऑफ़िस टाइम की लोकल" (Hindi) and "రద్దీ సిటీ బస్సు" (Telugu, a crowded city bus): the crush each audience knows.
  - "prowls the sea" → "समंदर नापती है" / "సముద్రంలో తిరిగింది"; "scrap dealer" → "कबाड़ी" / "స్క్రాప్ వ్యాపారి"; "That's a lot of pressure cookers" → "ढेरों प्रेशर कुकर बनेंगे!" / "బోలెడు ప్రెషర్ కుక్కర్లు అవుతాయి!" (still a dramatised line).
  - "concrete bed" → "कंक्रीट के बिस्तर पर लेट जाती है" / "కాంక్రీట్ పరుపు మీద సెటిలైంది"; "quite a price for one parking spot" → "एक पार्किंग का महँगा सौदा" / "ఒక్క పార్కింగ్ కోసం కాస్త ఎక్కువే".
  - "Weeks pass, then months" → Telugu "వారాలు గడిచాయి, నెలలు గడిచాయి"; "compressed air" → "प्रेशर वाली हवा" / "కంప్రెస్డ్ గాలి కొడుతుంది" (the tyre-pump verb); the whale burp stays.
  - "city beach in Vizag" → "विशाखापट्टनम शहर के समंदर किनारे" (in Hindi "बीच" also means "middle", so the beach is "समंदर किनारे"; "आरके बीच" stays as a name) / "విశాఖపట్నం సిటీ బీచ్ మీద". The full city name is used in place of "Vizag".
  - The hedge is exact: "बताया जाता है, दक्षिण एशिया का पहला" / "దక్షిణాసియాలోనే మొదటిదని చెబుతారు". "क़रीब साढ़े पाँच करोड़" / "దాదాపు ఐదున్నర కోట్ల" keeps "about".
  - "fin" and "vents" stay as "फ़िन", "वेंट" / "ఫిన్", "వెంట్లు": the picture has to carry them.
  - Telugu tells the history in the past tense; Hindi keeps the English present tense. Telugu says "సబ్‌మెరైన్" (what people say in Vizag), not the bookish "జలాంతర్గామి".
- "సబ్‌మెరైన్" and "యూనియన్‌లోని" carry a zero-width non-joiner (U+200C); "సబ్‌మెరైన్" is also the `sub` anchor in L1. The aligner must normalise it the same way on both sides.
- Title options, Hindi:
  1. विशाखापट्टनम के समंदर किनारे पनडुब्बी क्यों खड़ी है?
  2. रिटायर हुई पनडुब्बी, जो कबाड़ बनने से बच गई
  3. 18 महीने और क़रीब ₹5.5 करोड़ की 'पार्किंग': विशाखापट्टनम की पनडुब्बी
- Title options, Telugu:
  1. విశాఖపట్నం బీచ్ మీద సబ్‌మెరైన్ ఎందుకుంది?
  2. రిటైరైన సబ్‌మెరైన్ తుక్కు కాకుండా ఎలా తప్పించుకుంది?
  3. 18 నెలలు, దాదాపు ₹5.5 కోట్లు: విశాఖపట్నం బీచ్ మీద ఒక 'పార్కింగ్'
- Not done here: `scripts/reading_copy.py` was not re-run, so the reading copies in `docs/stories/` don't include these scripts yet.

## 2026-12-12: recheck before the Mac build
- Captions (`show`) rewritten to match the spoken words exactly, numbers as digits: en L2, L3, L4, L5, L6, L9, L11, L13, L14, L15, L16; hi L2, L4, L5, L6, L9, L11, L13, L14, L15, L16; te L2, L4, L5, L6, L8, L9, L11, L13, L14, L15, L16. Any extra on-screen detail they carried (exact dates, precise figures, labels) moved to the line's `card` field.
- `python scripts/check_scripts.py` reports 0 problems. Gate 1 is still open.
