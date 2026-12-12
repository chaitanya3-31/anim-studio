# NOTES: lambasingi-snow-myth

## 2026-12-10
- Created from pitch #14 in `docs/pitches/andhra-pradesh.md`. The user asked for character-driven story scripts built for Blender + Claude, not fact lists.
- Channel: india-history-hi with Hindi as the lead language ("Kashmir of Andhra" is an Indian travel question). The pitch's format was short-explainer-60s; it is told here as a second-person short-story-60s. The English script comes first for Gate 1.
- Style: draft `lacquer-toy-3d` (Blender route). Its look frame isn't approved yet.
- Title idea: "Does It Really Snow In Andhra Pradesh?" · "क्या आंध्र प्रदेश में सच में बर्फ गिरती है?"
- Script draft `script.en.json`: 16 lines, 227 words, about 62–64 s at the format's pace. Arc: you pack a sledge and a carrot nose → Lambasingi, "Kashmir of Andhra" → Chintapalli reads 1.5 °C → Lambasingi's zero is an estimate → websites promise snow → friend: "you'll come home with a suntan" → you pack the gloves anyway → day one green, night one clear, dawn everything white → "nothing fell, so where did the white come from?" → cold air pools in low ground → grass below zero while air stays above → moisture freezes onto grass: frost → snow needs clouds, frosty nights have none → bonfire, carrot into the curry (loop to the suitcase).
- "Wait" lands at about 62% of the estimated runtime (L11 starts at ~39 s of ~64 s).
- Hedges: there is no official (IMD) station at Lambasingi and its 0 °C is an estimate (L4, row 4); 1.5 °C is Chintapalli's reading, not Lambasingi's (L3). Tourism "snowfall" claims are treated as claims (row 5). The script never says it has never snowed there; it explains why this white is frost.
- Tone: kind to the village and its visitors. The only joke at anyone's expense is the friend teasing "you"; the ending is warm (bonfire), not a "gotcha".
- No personal names.
- **Dramatised:** "you", the friend and the friend's line ("Snow, in Andhra? You'll come home with a suntan."), the sledge and carrot, the day-by-day trip, the clear starry night, the curry. The frost on grass and car roofs, the bonfires and the tourists are from row 6.
- No map: local hill dioramas only.
- **Gate 1: not passed yet.** Before showing the approval table:
  1. Open a second site for 1.5 °C on 31 Dec 2018 (row 3): The Hindu via inkl refused access; try The Hindu directly, The Times of India or The Hans India.
  2. Open a second site for the 0 °C estimate (row 4).
  3. Find a second site for frost/ice on grass and vehicles in the area (row 6).
  4. Check that "the nearest weather station, in Chintapalli" is fair wording for the RARS station (it records with an automatic weather station but is not IMD's).
  5. Confirm the format change (short-explainer → short-story) and the channel (india-history-hi, Hindi lead) with the user.
- Hindi script waits for English approval (same line IDs). Measure its length: Hindi usually runs longer, so trim L2 or L9 first if needed.

## 2026-12-10: Hindi and Telugu scripts
- Wrote `script.hi.json` (16 lines, **220 words**, hook 19 words, est. 68.8 s) and `script.te.json` (16 lines, **160 words**, hook 12 words, est. 69.4 s). Both sit at the top of their word targets (Hindi 170–220, Telugu 115–160). `check_lang.py`: 0 problems. `brief.json` languages are now en, hi, te.
- Written before Gate 1 on the English. If the English changes at Gate 1, these change with it (same line IDs, beats, sources and anchor names).
- **The pace is unmeasured.** The seconds are words ÷ 3.2 (Hindi) and words ÷ 2.3 (Telugu), not timed against a voice. Measure on the first recorded read.
- Second person is the respectful "आप" / "మీరు"; the friend talks the way a friend does ("लौटोगे" / "తిరిగొస్తావు").
- Transcreated, not translated. What changed from the English:
  - L1: the carrot nose is named as the snowman's ("स्नोमैन की गाजर वाली नाक" / "స్నోమ్యాన్ క్యారెట్ ముక్కు"), and the place moves to the end of the hook as the surprise ("…बर्फ़ देखने जाना है, आंध्र प्रदेश" / "…వెళ్లేది మాత్రం ఆంధ్రప్రదేశ్‌కి").
  - Snow and frost words. Hindi: snow is "बर्फ़", frost is "पाला". Telugu has one everyday word, "మంచు", for snow, frost, dew and mist, so falling snow is "మంచు వర్షం" (L5, L6, L15) and frost is "మంచు పొర", a frost layer (L14), on "గడ్డకట్టే రాత్రులు", freezing nights (L15). No textbook term is used.
  - L3: 1.5 → "डेढ़ डिग्री" / "ఒకటిన్నర డిగ్రీలు". L4: zero → "ज़ीरो" / "సున్నా"; "official" → "आधिकारिक" / "అధికారిక"; the estimate hedge is "एक अंदाज़ा है" / "ఒక అంచనా".
  - L6 friend's joke: "come home with a suntan" → "धूप में तपकर लौटोगे" / "ఎండకు కమిలిపోయి తిరిగొస్తావు" (come back sun-baked; no skin-colour word).
  - L8: "embarrassed" → "झेंप रही है" / "సిగ్గుతో పడి ఉంది".
  - L10: "dawn" → "तड़के" / "తెల్లారేసరికి"; "grab" → "लपक लेते हैं".
  - L12: "syrup in a bowl" → "कटोरी में चाशनी" / "గిన్నెలో పాకంలా" (sugar syrup, the same picture). Telugu "clear, still nights" is "మబ్బుల్లేని, గాలి ఆడని రాత్రుల్లో" (cloudless, no breeze) and the low ground is "పల్లం".
  - L15: "have none" → "बादल नदारद" / "మబ్బులే ఉండవు".
  - L16: "warm up by a bonfire" → "अलाव तापते हैं" / "చలిమంట కాచుకుంటారు"; "curry" → "सब्ज़ी" / "కూర".
  - Tightened: Hindi L2 drops "your"; Telugu L2 is "జనం నోట ఆంధ్రా కాశ్మీర్" (on people's lips); L9 drops "you"; Hindi L13 and L16 have no verb in the second half. No fact dropped.
- Tone: nothing mocks the village or its visitors. The websites "promise" (वादा / మాటిస్తున్నాయి), the only teasing is the friend's, and the ending is the bonfire. The script still never says it has never snowed there. It stays with frost, near-zero nights, an estimate and no official station.
- Place spellings: लंबासिंगी, चिंतापल्ली, पूर्वी घाट; లంబసింగి, చింతపల్లి, తూర్పు కనుమలు.
- `show` mirrors the English `show` line by line (L3 is only the station, the date and 1.5 °C), with digits, no danda and no closing full stop.
- Telugu "ఆంధ్రప్రదేశ్‌కి" (L1, not an anchor) carries a zero-width non-joiner (U+200C).
- Lines to listen to: Hindi L3 (three commas); Hindi L16 (ending without a verb); Telugu L1 (12 words, long for a hook); Telugu L14–L15 (check that a listener hears "మంచు పొర" as frost and "మంచు వర్షం" as snow).
- Title options, Hindi:
  1. क्या आंध्र प्रदेश में सच में बर्फ़ गिरती है?
  2. 'आंध्र का कश्मीर' लंबासिंगी: सुबह घास सफ़ेद क्यों हो जाती है?
  3. लंबासिंगी का ज़ीरो डिग्री: बर्फ़ है या कुछ और?
- Title options, Telugu:
  1. లంబసింగిలో నిజంగా మంచు వర్షం కురుస్తుందా?
  2. ఆంధ్రా కాశ్మీర్ లంబసింగి: తెల్లారేసరికి గడ్డి ఎందుకు తెల్లబడుతుంది?
  3. లంబసింగి సున్నా డిగ్రీలు: మంచు వర్షమా, ఇంకేదైనానా?

## 2026-12-12: recheck before the Mac build
- Captions (`show`) rewritten to match the spoken words exactly, numbers as digits: en L2, L3, L4, L6, L8, L10, L13; hi L2, L3, L4, L6, L8, L9, L10, L13; te L2, L3, L4, L6, L8, L9, L10, L13. Any extra on-screen detail they carried (exact dates, precise figures, labels) moved to the line's `card` field.
- `python scripts/check_scripts.py` reports 0 problems. Gate 1 is still open.
