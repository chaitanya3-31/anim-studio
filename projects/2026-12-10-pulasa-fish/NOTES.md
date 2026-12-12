# NOTES: pulasa-fish

## 2026-12-10
- Created from pitch #13 in `docs/pitches/andhra-pradesh.md`, as a story script for the Blender route. The pitch listed `short-explainer-60s`; this uses `short-story-60s` at the user's request.
- Channel `india-history-hi`, lead language Hindi. The English script comes first; Hindi waits for Gate 1 (same line IDs and anchor names).
- Style: draft `lacquer-toy-3d`. Its look frame isn't approved yet.
- Script draft `script.en.json`: 15 lines, 219 words (house tokenizer), about 58 s at the format's pace. Arc: fishermen wait like fans → one fish up to ₹20,000 → she's "Ilasa" in the sea → monsoon mud → crab says wrong way → she swims on → nets at the mouth, nets at Yanam, the barrage at Dowleswaram → "why swim into a muddy river?" → eggs and a freshwater nursery, salt-to-fresh change → she becomes Pulasa → the mangalsutra saying → the fans wait again (loop).
- "Wait…" lands at about 61% of the estimated runtime (L10).
- No personal names. The hero is one generic fish.
- Hedges:
  - ₹20,000 is a reported high from auction news, said as "up to about". Typical prices are a few thousand rupees a kilo (row 1).
  - Yanam is named as "a little piece of Puducherry inside Andhra" (row 7). The Hans India 2023 report labels Yanam as Andhra Pradesh; that is wrong and isn't followed.
  - The Ilasa → Pulasa name change is "locals say": TNM gives a different origin for the name (row 3).
  - Taste change is "people swear" (row 11).
- **Dramatised** (invented lines for generic characters, not real people): the crab's line "Wrong way, the sea is behind you!" (L5); "like she's late for her own wedding" (L6); "the nets get thicker" (L8); the fan crowd with garlands and a "WELCOME" banner (L1, L15) is a visual metaphor.
- Format deviation: the "mocker" is a toy crab, not a real person's quote.
- Tie-in: the Dowleswaram barrage is the Sir Arthur Cotton barrage (#7, `2026-12-10-cotton-milk-statue`). Not named in this script, so the 0-name rule holds; a possible end-card link.
- **Gate 1: not passed yet.** Before showing the approval table:
  1. Find a second distinct site for "about 12 hours" (row 8), or change L9's show text to "Hours later" and say it without the number.
  2. Find a second, independent site for the ₹20,000 high (madhyamamonline likely copies TNM; Deccan Chronicle's ₹15,000–22,000 range is the independent check). Consider an official fisheries or ICAR source for the season.
  3. Open the Hans India "industrial effluents" article (row 8 is only a search excerpt for it).
  4. Check the mangalsutra saying with a Telugu speaker for the exact wording and tone before the Hindi version.
- Hindi script waits for English approval.

## 2026-12-10: Hindi and Telugu scripts
- Wrote `script.hi.json` (219 words, hook 19) and `script.te.json` (156 words, hook 13). Same line IDs, beats, sources and anchor names as the English draft; `check_lang.py` prints 0 problems. They follow the unapproved English draft: if Gate 1 changes the English, both change with it.
- **Pace is unmeasured.** `estSeconds` is only words ÷ 3.2 (Hindi) and words ÷ 2.3 (Telugu), about 68 s; measure on the first Hindi and Telugu voice takes.
- Transcreated, not translated. What changed from the English (no fact, number or hedge changed):
  - The crab's "Wrong way" → "अरे, रॉन्ग साइड!" / "ఏయ్, రాంగ్ రూట్!", the traffic phrases people really shout. Still a dramatised line (L5).
  - "late for her own wedding" → "अपनी ही शादी का मुहूर्त निकल रहा हो" / "తన పెళ్లి ముహూర్తం మించిపోతున్నట్టు" (the muhurat is slipping away): the same joke, said the native way.
  - "nursery" → "पालना" / "ఉయ్యాల" (cradle); "hundreds of thousands" → "लाखों" / "లక్షల్లో"; "brown with mud" → "मटमैला" / "బురద రంగులోకి"; "the nets are already waiting" → "घात लगाए बैठे हैं" / "కాచుకుని ఉన్నాయి"; "people swear" → "लोग क़सम खाते हैं" / "జనం ఒట్టేసి చెబుతారు".
  - Hedges kept: "क़रीब … तक में बिक सकती है" / "దాదాపు … దాకా పలకొచ్చు" (a reported high, not a usual price); "यहाँ के लोग बताते हैं" / "ఇక్కడివాళ్లు చెబుతారు" for the Ilasa → Pulasa name; "क़रीब बारह घंटे" / "దాదాపు పన్నెండు గంటల".
  - Yanam stays "आंध्र के अंदर पुडुचेरी का छोटा-सा टुकड़ा" / "ఆంధ్రా మధ్యలో ఉన్న చిన్న పుదుచ్చేరి ముక్క".
  - The saying (L14): Telugu uses the wording in `sources.md` row 12, "పుస్తెలు తాకట్టు పెట్టైనా పులస తినాలి"; Hindi gives its meaning with "मंगलसूत्र गिरवी". Row 12's second source quotes a "selling" version, so open item 4 above (check the exact wording with a Telugu speaker) still stands.
  - The fish is "ये" in Hindi and "అది" in Telugu; "film star" and "fans" stay as "फ़िल्म स्टार / फ़ैन" and "సినిమా స్టార్ / అభిమానులు" so L15 loops to L1.
- Title options, Hindi:
  1. गोदावरी की वो मछली, जिसका मछुआरे फ़िल्म स्टार की तरह इंतज़ार करते हैं
  2. एक मछली, क़रीब ₹20,000 तक: गोदावरी की बाढ़ में ऐसा क्या है?
  3. समंदर की मछली बाढ़ वाली गोदावरी में उल्टा क्यों तैरती है?
- Title options, Telugu:
  1. గోదావరిలో ఒక్క చేప కోసం జాలర్లు ఎందుకంత ఎదురుచూస్తారు?
  2. ఒక్క చేప దాదాపు ₹20,000 దాకా: గోదావరి వరదలో ఏముంది?
  3. సముద్రపు చేప గోదావరి వరదకు ఎదురీదుతుంది, ఎందుకు?
- Not done here: `scripts/reading_copy.py` was not re-run, so the reading copies in `docs/stories/` don't include these scripts yet.

## 2026-12-12: recheck before the Mac build
- Captions (`show`) rewritten to match the spoken words exactly, numbers as digits: en L3, L4, L5, L6, L8, L9, L11, L12, L13, L14; hi L3, L4, L5, L6, L8, L9, L11, L13, L14, L15; te L3, L4, L5, L6, L8, L9, L11, L12, L13, L14. Any extra on-screen detail they carried (exact dates, precise figures, labels) moved to the line's `card` field.
- `python scripts/check_scripts.py` reports 0 problems. Gate 1 is still open.
