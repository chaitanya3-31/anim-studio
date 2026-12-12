# NOTES: cotton-milk-statue

## 2026-12-10
- Created from pitch #7 in `docs/pitches/andhra-pradesh.md`. The user asked for story scripts built for Blender + Claude, not fact lists.
- Style: new draft `lacquer-toy-3d` (Blender route). Its look frame isn't approved yet.
- Script draft `script.en.json`: 16 lines, 206 words, about 57 s at the format's pace. Arc: hook → famine → the plan → a government that sends 1 engineer → he starts anyway → 4 sections → "how does a wall feed anyone?" → canals → rice bowl → milk bath loop.
- Format deviation: the "mocker" beat is the government's real reply (row 5), not an invented quote.
- The only name is Sir Arthur Cotton, held to the last line.
- **Gate 1: not passed yet.** Before showing the approval table:
  1. Open sources 2–10.
  2. Find a second site for every number on screen: 3 km, 6, 2,000, 1, 2, 4, 1852, 25 feet.
  3. Source the Godavari's seasonal flow (row 3) or soften L2–L3.
  4. Row 9 (25 feet) is weak: find it or cut it from L13.
- Hindi script waits for English approval (same line IDs).

## 2026-12-10: Hindi and Telugu scripts
- Wrote `script.hi.json` (218 words, hook 15) and `script.te.json` (159 words, hook 9). Same line IDs, beats, sources and anchor names as the English draft; `check_lang.py` prints 0 problems. They follow the unapproved English draft: if Gate 1 changes the English, both change with it.
- **Pace is unmeasured.** `estSeconds` is only words ÷ 3.2 (Hindi) and words ÷ 2.3 (Telugu), which gives about 68–69 s; measure on the first Hindi and Telugu voice takes before trusting it.
- Transcreated, not translated. What changed from the English (no fact, number or hedge changed):
  - Hook reordered so the surprise comes last: "…दूध से नहलाते हैं, एक अंग्रेज़ अफ़सर की मूर्ति को" / "…పాలాభిషేకం చేస్తారు, ఒక బ్రిటిష్ అధికారి విగ్రహానికి!". "పాలాభిషేకం" is the word Telugu reports use for pouring milk over a statue.
  - "ignoring them" → "मुँह फेर लेना" / "పట్టించుకోకపోవడం"; "He starts anyway" → "वो फिर भी जुट जाता है" / "అయినా ఆయన పని మొదలుపెట్టేశారు"; "ran off to the sea" → Telugu idiom "సముద్రం పాలయ్యే నీళ్లు"; "feed anyone" → "पेट कैसे भरेगी" / "ఆకలి ఎలా తీరుస్తుంది".
  - "rice bowl of Andhra" → "आंध्र का धान का कटोरा" / "ఆంధ్రా ధాన్యాగారం" (the literal rendering). Telugu media also call the delta "అన్నపూర్ణ", which is warmer, but that phrase isn't in `sources.md`, so it isn't used: the user's call.
  - The football-pitch comparison is kept (it is the computed row 11); it was not swapped for cricket.
  - Respect: Hindi uses the plain narrative "वो" until the name, then "इन्हें … सर आर्थर कॉटन"; Telugu uses respectful "ఆయన … -రు" forms throughout. The name stays held to L16 in both.
  - Telugu tells the dated history in the past tense (historical present sounds translated in Telugu); Hindi keeps the English present tense. The "Wait" turn is "रुको" / "ఆగండి".
  - The government's reply is exactly as sourced: 6 engineers and 2,000 masons asked, 1 engineer and 2 juniors sent.
- "ఫుట్‌బాల్" carries a zero-width non-joiner (U+200C); the aligner must normalise it the same way on both sides.
- Title options, Hindi:
  1. आंध्र के किसान एक अंग्रेज़ अफ़सर की मूर्ति को दूध से क्यों नहलाते हैं?
  2. गोदावरी की वो दीवार, जिसके लिए सरकार ने बस एक इंजीनियर भेजा
  3. अकाल वाला ज़िला 'धान का कटोरा' कैसे बना?
- Title options, Telugu:
  1. ఆంధ్రా రైతులు ఒక బ్రిటిష్ అధికారి విగ్రహానికి పాలాభిషేకం ఎందుకు చేస్తారు?
  2. గోదావరికి అడ్డంగా గోడ కట్టాలి, ప్రభుత్వం పంపింది ఒక్క ఇంజనీర్నే
  3. కరువు జిల్లా ఆంధ్రా ధాన్యాగారం ఎలా అయింది?
- Not done here: `scripts/reading_copy.py` was not re-run, so the reading copies in `docs/stories/` don't include these scripts yet.

## 2026-12-12: recheck before the Mac build
- Captions (`show`) rewritten to match the spoken words exactly, numbers as digits: en L4, L5, L6, L8, L9, L12, L13, L14, L16; hi L4, L5, L8, L9, L12, L13, L14; te L4, L5, L6, L8, L9, L12, L13, L14, L16. Any extra on-screen detail they carried (exact dates, precise figures, labels) moved to the line's `card` field.
- Anchors moved off the word for "one", which the aligner can't place reliably: hi L6, hi L9, te L9.
- `python scripts/check_scripts.py` reports 0 problems. Gate 1 is still open.
