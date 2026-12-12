# NOTES: toba-ash-jwalapuram

## 2026-12-10
- Created from pitch #11 in `docs/pitches/andhra-pradesh.md`. The user asked for character-driven story scripts built for Blender + Claude, not fact lists.
- Channel and format: the pitch said world-maps-en · short-explainer-60s. Moved to stories-shorts · short-story-60s so it can be told as a story with a hero family. Change back if the user prefers the explainer.
- Style: draft `lacquer-toy-3d` (Blender route). Its look frame isn't approved yet.
- Title idea: "A Volcano 2,700 km Away Buried This Andhra Valley".
- Script draft `script.en.json`: 17 lines, 225 words, about 62–65 s at the format's pace. Arc: ash about to bury a toolmaker family → 74,000 years ago → Toba erupts → grey snow → kid: "we're finished" → Mum picks up another rock → ankle, knee, over Dad's head → trench today → "how can a hole tell you anything?" → the ash is a bookmark → same tools below and above → survivors or newcomers, still argued → no bones → loop to Mum and the first flakes.
- "Wait" lands at about 60% of the estimated runtime (L12 starts at ~39 s of ~65 s).
- Hedges: survival is debated (L15, row 13); who made the tools is unknown (L16, row 14); ash depth is "in places" (L10); the distance is "roughly" and computed (row 1). Jwalapuram is in Nandyal district (formerly Kurnool).
- No personal names. The archaeologists are generic toys with no name tags.
- **Dramatised:** the family (Mum, Dad, the kid), the kid's line "That's it, we're finished", Mum picking up another rock, the sky going grey, the "week one / years later" timeline (the ash depths are sourced, the exact timing isn't), and the "great-great-grandkids" joke. No real person speaks.
- No map: the distance shot uses a borderless globe with a dot and a cone.
- **Gate 1: not passed yet.** Before showing the approval table:
  1. Open the Haslam et al. Locality 3 paper (row 1) to confirm the coordinates, and re-run the distance.
  2. Open a second site for "about 2 m" of ash (row 9): Live Science refused access; try the Jones 2010 full text or the Petraglia 2007 paper.
  3. Open the Jones 2010 full text (or another paper) for the OSL ages in row 11.
  4. Open the primary-airfall thickness source (row 7) or drop "ankle-deep" to a looser image.
  5. Check that "the biggest blast in two million years" matches the 2 sources' wording (rows 6) in the Hindi script too.
- Hindi script waits for English approval (same line IDs).

## 2026-12-10: Hindi and Telugu scripts
- Wrote `script.hi.json` (17 lines, **220 words**, hook 17 words, est. 68.7 s) and `script.te.json` (17 lines, **160 words**, hook 14 words, est. 69.4 s). Both sit at the top of their word targets (Hindi 170–220, Telugu 115–160). `check_lang.py`: 0 problems. `brief.json` languages are now en, hi, te.
- Written before Gate 1 on the English. If the English changes at Gate 1, these change with it (same line IDs, beats, sources and anchor names).
- **The pace is unmeasured.** The seconds are words ÷ 3.2 (Hindi) and words ÷ 2.3 (Telugu), not timed against a voice. Measure on the first recorded read.
- Transcreated, not translated. What changed from the English:
  - L3 joke: "give a buffalo a haircut" → "भैंस की हजामत" / "గేదెకు క్షవరం" (the barber's word in each language).
  - L5: "snow that refuses to melt" → the Hindi idiom "ऐसी बर्फ़ जो पिघलने का नाम न ले"; Telugu "ఎంతకీ కరగని మంచులా". "Soon" → "देखते-देखते" / "కాసేపటికే". Telugu says the sky "dims" (మసకబారుతుంది) instead of "goes grey": Telugu grey is "ash colour", which would repeat the `ash` anchor word in the line.
  - L6 kid's line: "बस, हम तो गए" / "అంతే, మన పనైపోయింది".
  - L7 / L17: "माँ एक और पत्थर उठाती है" / "అమ్మ (మాత్రం) ఇంకో రాయి అందుకుంటుంది", the same words both times for the loop.
  - L10: Hindi drops the repeated "ash" (it carries over from L8–L9); Telugu uses "నాన్న నిలువెత్తు కన్నా లోతు".
  - L13: older / younger → "पुराना / नया", "పాతది / కొత్తది" (plain old / new, read against the bookmark). "Bookmark" stays as the English word people use (बुकमार्क, బుక్‌మార్క్).
  - L15: "great-great-grandkids" → "पोते-परपोते" (the everyday pair for descendants) / "మునిమనవళ్లు" (great-grandchildren; neither language has an everyday word one generation further). Still a joke, not a claim.
  - L11, L12, L14, L16 tightened to fit the word target. No fact dropped: L11 keeps the team and "straight down".
- Hedges kept: "क़रीब / దాదాపు" (L1, L2), "कहीं-कहीं / కొన్నిచోట్ల" (L10), survival debated exactly as the English has it: "वैज्ञानिकों में इस पर आज भी बहस है" / "శాస్త్రవేత్తల్లో దీనిపై ఇంకా వాదన ఉంది" (L15), and nobody knows what kind of human (L16).
- Numbers: 2 million is said the Indian way, "बीस लाख साल" / "ఇరవై లక్షల ఏళ్లు" (show: 20 लाख / 20 లక్షల). For open check 5 above: both lines say "the biggest blast in 20 lakh years", which matches the two sources' wording (row 6).
- `show` mirrors the English `show` line by line (same on-screen numbers and labels: Sumatra in L4, "about 2 m" in L10), with digits, no danda and no closing full stop.
- Telugu "బుక్‌మార్క్" (L13, also an anchor) carries a zero-width non-joiner (U+200C), as the spelling needs. The aligner must keep or strip it on both sides.
- Lines to listen to: Hindi L10 (no subject, leans on L9); Hindi L11 ("पुरातत्वविदों" is a mouthful); Telugu L1 (opens on a five-word number).
- Title options, Hindi:
  1. 2,700 km दूर फटा ज्वालामुखी, और आंध्र की यह घाटी राख में दब गई
  2. आंध्र की इस घाटी में 74,000 साल पुरानी राख कहाँ से आई?
  3. ज्वालापुरम की राख के नीचे क्या मिला?
- Title options, Telugu:
  1. 2,700 km దూరంలో పేలిన అగ్నిపర్వతం, ఆంధ్ర లోయ నిండా బూడిద
  2. జ్వాలాపురం నేలలో 74,000 ఏళ్ల నాటి బూడిద ఎక్కణ్నుంచి వచ్చింది?
  3. జ్వాలాపురం బూడిద కింద ఏం దొరికింది?

## 2026-12-12: recheck before the Mac build
- Captions (`show`) rewritten to match the spoken words exactly, numbers as digits: en L1, L2, L4, L6, L8, L9, L10, L11, L13, L14, L15, L16; hi L2, L4, L6, L8, L9, L10, L11, L13, L14, L15, L16; te L2, L4, L6, L8, L9, L10, L11, L13, L14, L15, L16. Any extra on-screen detail they carried (exact dates, precise figures, labels) moved to the line's `card` field.
- `python scripts/check_scripts.py` reports 0 problems. Gate 1 is still open.
