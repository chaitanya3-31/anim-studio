# NOTES: ongole-to-brazil

## 2026-12-10
- Created from pitch #1 in `docs/pitches/andhra-pradesh.md`, as a story script for the Blender route.
- Style: draft `lacquer-toy-3d`.
- Script draft `script.en.json`: 16 lines, 200 words, 52–57 s depending on pace (format floor is 55 s; real length comes from the recording). Arc: $4M cow → roots in Nellore → the 1868 ship → sold in Brazil → heat and ticks → more imports → the breed is named Nelore → why it won → 80% of the herd → a third of a cow for $1.44M → loop to the ship.
- Hedges: the 1868 pair is "the story goes", because ABCZ says it was a Sindhi bull. Viatina-19 was "valued at", not sold whole.
- **Gate 1: not passed yet.** Before showing the approval table:
  1. Find sources for heat and tick tolerance (row 4).
  2. Find a second site for $4M/$1.44M, 1868, 318, 1962, 80% and 200 million.
  3. Open rows 2, 3 and 5.
- Hindi script waits for English approval.

## 2026-12-10: Hindi and Telugu scripts
- `script.hi.json`: 16 lines, 220 words, hook 13 words, est. 68.8 s at 3.2 words/s. `script.te.json`: 16 lines, 149 words, hook 10 words, est. 64.6 s at 2.3 words/s. `brief.json` languages are now en, hi, te.
- **Pace is unmeasured.** Both rates are planning guesses; the real length comes from the recording and the first Hindi and Telugu builds (`doctrine/hindi.md`, `doctrine/telugu.md`).
- Transcreated, not translated: same line IDs, beats, sources and anchor names as English, and no fact, number, date, place, name or hedge changed. Language check (`check_lang.py`): 0 problems. Not approved; Gate 1 still waits on the English.
- Changed from the English:
  - Tense: the 1868–1962 lines are told in simple past instead of the English present, which is shorter and how the story is told aloud in both languages.
  - L2 joke kept, reworded: Hindi "इतना दाम तो पेंटिंग का लगता है, और ये मैडम घास खाती हैं"; Telugu "అది పెయింటింగ్ రేటు, తినేది మాత్రం గడ్డి". If "मैडम" feels too cheeky for a cow, the plain fallback is "और ये घास खाती है".
  - L3 "other side of the planet" → "दुनिया के उस पार" / "భూమికి అవతలి వైపు".
  - L7 "barely notice" → "ख़ास फ़र्क़ नहीं पड़ा" / "పెద్దగా పట్టించుకోలేదు". L12 "shrugs off" → "झटक देती है" / "లెక్కే చేయదు".
  - L8: the `more` anchor sits on the verb "मँगवाए" in Hindi, because "और" is a word the aligner can't anchor on (`doctrine/hindi.md`); Telugu uses "ఇంకొన్ని".
  - L16 Hindi is reordered to end on "जिसे जाना था इंग्लैंड".
  - Words chosen: cattle "मवेशी" / "పశువులు" (the sex of the 1868 pair isn't in the sources, so not "గిత్తలు"); ticks "किलनियाँ" / "పిడుదులు"; parasites "परजीवी" / "పరాన్నజీవులు"; crosses "मिली-जुली नस्लें" / "సంకర జాతులు". Breed "नेलोर" / "నెలోర్", town "नेल्लोर" / "నెల్లూరు".
  - Money stays in dollars: spoken "चालीस लाख डॉलर" / "నలభై లక్షల డాలర్లు" (L1, L15) and "चौदह लाख डॉलर" / "పద్నాలుగు లక్షల డాలర్లు" (L14); on screen 40 लाख, 14.4 लाख and 44 लाख, as the English `show` does. No rupee figure.
  - Hedges: "the story goes" → "क़िस्सा है कि" / "కథనం ప్రకారం" (L4, L16); "valued at" → "क़ीमत आँकी गई" / "కట్టిన విలువ" (L1); L14 says only a one-third share sold. "क़िस्सा" is written with the nukta, like every other क़ word in the script.
- Hindi title options: 1. "नेल्लोर का नाम ब्राज़ील की गायों तक कैसे पहुँचा?" 2. "ब्राज़ील की 40 लाख डॉलर की गाय, और आंध्र का एक शहर" 3. "इंग्लैंड जा रहा जहाज़, और दो मवेशी जो रास्ते में उतर गए"
- Telugu title options: 1. "నెల్లూరు పేరు బ్రెజిల్ ఆవులకు ఎలా వచ్చింది?" 2. "బ్రెజిల్‌లో 40 లక్షల డాలర్ల ఆవు, దానికి ఒంగోలుతో బంధం" 3. "ఇంగ్లాండు ఓడ దిగిన రెండు ఒంగోలు పశువులు"
- To hear aloud before recording: Hindi L6 ("किलनियाँ" may be unfamiliar to city viewers) and L12 ("परजीवी" is a schoolbook word, kept for accuracy).

## 2026-12-12: recheck before the Mac build
- Captions (`show`) rewritten to match the spoken words exactly, numbers as digits: en L3, L4, L5, L7, L8, L9, L10, L13, L14, L15, L16; hi L14, L15; te L14, L15. Any extra on-screen detail they carried (exact dates, precise figures, labels) moved to the line's `card` field.
- `python scripts/check_scripts.py` reports 0 problems. Gate 1 is still open.
