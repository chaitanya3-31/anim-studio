# NOTES: regent-diamond

## 2026-12-10
- Created from pitch #2 in `docs/pitches/andhra-pradesh.md`, as a story script for the Blender route. One of three diamond-belt stories written together (#2, #3, #4); each stands alone and none shares a line or beat with the others.
- Style: draft `lacquer-toy-3d`. Its look frame isn't approved yet.
- Script draft `script.en.json`: 16 lines, 225 words, about 61 s at the format's pace. Arc: a stone hidden in a leg (legend) → 410 carats out of the Krishna valley → smuggler vanishes → a shoe heel to London → "far too expensive" for years → it waits → Regent 1717, thieves 1792, a future emperor's sword → "why is it only a third?" → flashback to two years of grinding, the dust pays → Louvre, Napoleon named → 2025 thieves leave it in its case → loop to the leg.
- Hero: the stone itself (a toy gem with eye decals). The mocker is the real setback, buyers who couldn't pay (row 5), paraphrased, not a quote.
- "Wait…?" at L12, about 63% of runtime; the explanation is a physical flashback to the cutter's wheel and the dust pile.
- One personal name, Napoleon, held to L14. "Regent of France" is a title. Thomas Pitt is a toy tagged "Governor of Madras".
- Hedges: the leg-wound story is "legend says" (L1, L16) and "the story goes" (L4); the shoe heel is "reportedly" (L5); the 1792 attic is "accounts say" (L10, sources conflict); "around 1698" (L2). Andhra and the Krishna valley are named, never Golconda (Telangana) as the find place.
- **Dramatised:** L7 "far too expensive" stands in for "few could pay" and Pitt's years of failed sales; no buyer is quoted. The three crowned buyers are generic toys. The worker and the captain are generic toys inside a scene marked "the story goes"; nothing violent is shown. The "TOO EXPENSIVE" signs and the "SECURITY FOR LOANS" ticket are invented props, tagged "illustrative".
- **Gate 1: not passed yet.** Before showing the approval table:
  1. Open the Louvre's own page for the Regent (find date 1698, 140.64 ct, on display since 1887) and add it to rows 2 and 11.
  2. Open the Louvre podcast transcript (api-www.louvre.fr, "Les enquêtes du Louvre: le Régent") to settle where the stone turned up after 1792 (row 7). If it doesn't say "attic", change L10 to "it turns up again a year later" or similar.
  3. Open an AP or Reuters report on the 19 Oct 2025 heist for a second site on "8" stolen objects and the Regent being left in place (row 12).
  4. Open Britannica's Regent page (blocked to WebFetch; try a browser) for 410 ct and the 1717 sale.
  5. Confirm the loan dates 1797–1801 and the 1801 sword setting from a non-Wikipedia source (row 8).
- Hindi script waits for English approval (same line IDs).

## 2026-12-10: Hindi and Telugu scripts
- `script.hi.json`: 16 lines, 220 words, hook 15 words, est. 68.7 s at 3.2 words/s. `script.te.json`: 16 lines, 160 words, hook 9 words, est. 69.5 s at 2.3 words/s. `brief.json` languages are now en, hi, te.
- **Pace is unmeasured.** Both rates are planning guesses; both estimates run past the 65 s target, so check the real length on the recording before cutting anything.
- Transcreated, not translated: same line IDs, beats, sources and anchor names as English, and no fact, number, date, place, name or hedge changed. Language check (`check_lang.py`): 0 problems. Not approved; Gate 1 still waits on the English.
- Changed from the English:
  - Tense: simple past instead of the English present, and years stated bare ("सत्रह सौ सत्रह, …"), to fit eight dates and weights into the word budget.
  - L3 passport joke kept: "इतना बड़ा कंकड़, कि पासपोर्ट बनवाना पड़े" / "ఇంత పెద్ద గులకరాయికి పాస్‌పోర్టు తీయాల్సిందే".
  - L6 "one very careful walk" uses each language's own idiom for treading carefully: "एक-एक क़दम फूँक-फूँककर" / "ప్రతి అడుగూ ఆచితూచి".
  - L4 Hindi ends on a clipped "और ग़ायब"; Telugu "నమ్మాడు, మాయమయ్యాడు". Nothing violent is said, as in English.
  - L7 "royal buyer" → "शाही ख़रीदार" / "రాజకుటుంబాల్లో ఎవరిని అడిగినా" (royal families, since not every buyer was a king). Still a paraphrase, not a quote.
  - L8 "sparkling at nobody" → "अकेले-अकेले चमकता हुआ" / "ఎవరూ చూడకున్నా మెరుస్తూ".
  - L9 "takes his title" → "उसका ओहदा इसका नाम बन गया" / "ఆయన హోదానే దీని పేరైంది".
  - L11 "security for war loans" → "जंग के क़र्ज़ों के बदले गिरवी" / "యుద్ధ అప్పులకు తాకట్టుగా".
  - L13 keeps "फ़्लैशबैक" / "ఫ్లాష్‌బ్యాక్", a film word both audiences use.
  - L14 Telugu says "లూవ్రే మ్యూజియం" (a gloss of the name, not a new fact); Hindi says "लूव्र" alone to stay inside the word budget. On screen 140.64 कैरेट / క్యారెట్లు, as the English `show`.
  - Hedges: "legend says" → "कहते हैं" / "అంటారు" (L1, L16); "the story goes" → "क़िस्सा है कि" / "కథనం ప్రకారం" (L4); "reportedly" → "ख़बरों के मुताबिक़" / "వార్తల ప్రకారం" (L5); "accounts say" → "बताया जाता है" / "చెబుతారు" (L10); "around 1698" → "क़रीब" / "దాదాపు" (L2). Andhra and the Krishna valley are named; Golconda is not.
- Hindi title options: 1. "टाँग के ज़ख़्म में छिपा हीरा" 2. "नेपोलियन की तलवार का हीरा आंध्र से कैसे पहुँचा?" 3. "आंध्र का 410 कैरेट का हीरा, जो जूते की एड़ी में लंदन गया"
- Telugu title options: 1. "కాలి గాయంలో దాక్కున్న వజ్రం" 2. "నెపోలియన్ కత్తిలో మెరిసిన ఆంధ్ర వజ్రం" 3. "బూటు మడమలో లండన్ చేరిన కృష్ణా లోయ వజ్రం"
- To hear aloud before recording: L5 in both languages, where "ख़बरों के मुताबिक़" / "వార్తల ప్రకారం" (the house wording for "reportedly") sounds like today's news for a 1702 event; "बताते हैं कि" / "అని చెబుతారు" would sit better if the hedge list allows it. Also Hindi L4's clipped "और ग़ायब".

## 2026-12-12: recheck before the Mac build
- Captions (`show`) rewritten to match the spoken words exactly, numbers as digits: en L2, L3, L4, L9, L10, L13, L14, L15, L16; hi L14; te L14. Any extra on-screen detail they carried (exact dates, precise figures, labels) moved to the line's `card` field.
- `python scripts/check_scripts.py` reports 0 problems. Gate 1 is still open.
