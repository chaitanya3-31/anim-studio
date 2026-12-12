# NOTES: uppada-sea-village

## 2026-12-10
- Created from pitch #16 in `docs/pitches/andhra-pradesh.md`, as a story script for the Blender route. The pitch listed `world-maps-en` + hi with `short-map-40s`; this uses `short-story-60s` at the user's request.
- Channel: `world-maps-en` (the pitch's channel, and long-form idea 3 lives there). Its card lists only map formats and the `map-collage` style, so this is a deviation: **confirm the channel at Gate 1**; `stories-shorts` is the alternative.
- Style: draft `lacquer-toy-3d`. Its look frame isn't approved yet.
- Script draft `script.en.json`: 18 lines, 229 words (house tokenizer), about 62 s at the format's pace. Arc: imagine holding the key to a house in the sea → Uppada → a state study's 1.23 m a year → slower than a snail but never stops → 2010 sand-tube wall promises "no further" → the sea waits for cyclones → 2016 and 2019 cyclones tear it → one family's first house, second, now the third → 26 m in a single year → "same old sea, why is it biting harder?" → the river's sand used to arrive like post; dams trap it, sediment falls by over half → Hope Island bends the waves onto Uppada → about 127 acres, houses, a temple → someone still has the key (loop).
- "Wait…" lands at about 61% of the word count (L13).
- Tone: warm and serious. Jokes are light and land on the sea, the snail, the "sand sausages" and the postman river, never on families or lost homes. The middle (L8–L12) has no joke on purpose; that is a deliberate deviation from "a joke every 10 s".
- No personal names. "Imagine you" and a generic, unnamed family. Real residents are not named or quoted on screen.
- Hedges:
  - 1.23 m a year is "a state study says ... about ... on average" (row 3). The study's abstract reportedly also gives 35.7 m a year; unresolved, so open the paper.
  - The two causes are attributed: "the sediment falls" (researchers, row 7) and "scientists say" for Hope Island (row 8). Port dredging is left out (no blame on named projects).
  - About 127 acres is "reports put the loss at about" (row 9); houses and the temple are "residents say" (row 10).
- Show text carries small source tags that aren't spoken: "(1989–2018)" in L3, "since the 1970s" in L15, "(as reported)" in L17. Check at Gate 1 that these are OK as on-screen attributions.
- **Dramatised** (invented for generic characters or props): the sea wall's painted sign "This far, and no further." (L6, shown with an "illustrative" tag); the family's three houses are a composite of residents' accounts in PARI and Gaon Connection (row 5), not one real family; the postman metaphor (L14–L15).
- Format deviation: the "mocker" is the sea wall's promise, not a person's quote.
- **Gate 1: not passed yet.** Before showing the approval table:
  1. Open the APSAC paper (indianjournals.com, row 3) and resolve 1.23 vs 35.7 m a year.
  2. Find a second site for the 2016 and 2019 cyclone years (row 4), or drop the years from L8.
  3. Open the later Godavari sediment paper (150.2 → 57.2 million tons, row 7).
  4. Confirm Uppada's current district (Kakinada district after the 2022 reorganisation?) before any on-screen district name; the script only says "near Kakinada".
  5. Get a coastal-science source for the refraction mechanism beyond the PARI quote and the 1992 CWPRS summary (row 8).
- Hindi script waits for English approval.

## 2026-12-10: Hindi and Telugu scripts
- Wrote `script.hi.json` (220 words, hook 16) and `script.te.json` (160 words, hook 11). Same line IDs, beats, sources and anchor names as the English draft; `check_lang.py` prints 0 problems. Both sit at the top of their word range because this script has eight spoken numbers, and each costs three or four words. They follow the unapproved English draft: if Gate 1 changes the English, both change with it.
- **Pace is unmeasured.** `estSeconds` is only words ÷ 3.2 (Hindi) and words ÷ 2.3 (Telugu), about 69 s; measure on the first Hindi and Telugu voice takes.
- Tone kept warm and serious. L8–L12 (the cyclones, the three houses, the 26 m year) carry no joke in either language, and no line blames an official, a party or a project.
- Transcreated, not translated. What changed from the English (no fact, number or hedge changed):
  - "sand sausages" → "रेत भरे विशाल तकिये" / "ఇసుక నింపిన భారీ దిండ్లు" (giant sand-filled pillows): sausages don't travel. The anchor is still named `sausages`; the caption keeps the real word, "जियोट्यूब" / "జియోట్యూబ్".
  - "biting harder" → Telugu "ఎందుకింత గట్టిగా కోస్తోంది" ("కోత" is the everyday Telugu word for coastal erosion); Hindi "ज़्यादा क्यों काट रहा है".
  - The postman stays ("डाकिये की तरह" / "పోస్టుమ్యాన్ లాగా"); "the post" → "डाक" / "ఉత్తరాలు".
  - "sediment" → "रेत-मिट्टी" / "ఒండ్రుమట్టి"; "sand spit" → "रेतीली पट्टी" / "ఇసుక మేట"; "cyclones" → "चक्रवात" / "తుఫాన్లు".
  - "1.23" is spoken "एक पॉइंट दो तीन" / "ఒకటి పాయింట్ రెండు మూడు"; "2016 and 2019" as "दो हज़ार सोलह और उन्नीस" / "రెండు వేల పదహారు, పంతొమ్మిది"; "2017 to 18" as "दो हज़ार सत्रह-अठारह" / "రెండు వేల పదిహేడు పద్దెనిమిదిలో".
  - Every attribution carried over: "राज्य की एक स्टडी कहती है … औसतन क़रीब" / "ఒక రాష్ట్ర అధ్యయనం ప్రకారం … సగటున దాదాపు"; "वैज्ञानिक कहते हैं" / "శాస్త్రవేత్తలు చెబుతున్నారు"; "ख़बरों के मुताबिक़ क़रीब" / "వార్తల ప్రకారం దాదాపు"; "लोग बताते हैं" / "ఊరివాళ్లు చెబుతారు". The captions use the same attribution as the spoken line ("वैज्ञानिक" / "శాస్త్రవేత్తలు"), where the English caption says "researchers".
  - The hook speaks to the viewer: "सोचो … तुम्हारे पास" / "ఊహించండి … మీ దగ్గరే". Telugu tells the dated events (2010, the cyclones, the houses) in the past tense; Hindi keeps the English present tense.
- Title options, Hindi:
  1. उप्पाडा: वो गाँव, जिसके घर समंदर में खड़े हैं
  2. उप्पाडा में समंदर इतना ज़ोर से क्यों काट रहा है?
  3. घर समंदर में, चाबी अब भी हाथ में: उप्पाडा
- Title options, Telugu:
  1. ఉప్పాడ: ఇళ్లు సముద్రంలో, తాళం చెవులు చేతిలో
  2. ఉప్పాడ తీరాన్ని సముద్రం ఎందుకింత గట్టిగా కోస్తోంది?
  3. ఉప్పాడలో సముద్రం ముందుకొస్తోంది, కారణం గోదావరిలో ఉందా?
- Not done here: `scripts/reading_copy.py` was not re-run, so the reading copies in `docs/stories/` don't include these scripts yet.

## 2026-12-12: recheck before the Mac build
- Captions (`show`) rewritten to match the spoken words exactly, numbers as digits: en L2, L3, L5, L6, L8, L9, L12, L14, L15, L16, L17; hi L2, L3, L5, L6, L8, L9, L12, L14, L15, L16, L17; te L2, L3, L5, L6, L8, L9, L12, L14, L15, L16, L17. Any extra on-screen detail they carried (exact dates, precise figures, labels) moved to the line's `card` field.
- Spoken text changed: hi L8, te L8 (two years were run together, "2016 and '19"; both now said in full).
- `python scripts/check_scripts.py` reports 0 problems. Gate 1 is still open.
