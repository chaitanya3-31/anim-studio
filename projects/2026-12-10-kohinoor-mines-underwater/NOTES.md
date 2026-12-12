# NOTES: kohinoor-mines-underwater

## 2026-12-10
- Created from pitch #4 in `docs/pitches/andhra-pradesh.md`, as a story script for the Blender route. One of three diamond-belt stories written together (#2, #3, #4); each stands alone and none shares a line or beat with the others. The Regent and the Kurnool hunt are not mentioned here.
- Format and channel change from the pitch: the pitch suggested `world-maps-en · short-map-40s`. As asked, this is `stories-shorts · short-story-60s` in `lacquer-toy-3d`, with no maps. Flag it to the user at Gate 1.
- Style: draft `lacquer-toy-3d`. Its look frame isn't approved yet.
- Script draft `script.en.json`: 16 lines, 222 words, about 60 s at the format's pace. Arc: a boat over the drowned fields → "most famous mud on Earth" → about 60,000 diggers in the 1600s (a sold-out stadium of shovels) → believed home of the Koh-i-Noor and the Hope → the world files them under "Golconda" (Telangana) → the riverbank lets the fort take the credit → groundwater stops the pits, the diggings are abandoned by the 1830s, a dam floods every field → "what are diamonds doing in river gravel?" → a 2024 study: volcanic rock near Wajrakarur and an ancient river → the Koh-i-Noor as a hitchhiker → it sits in a crown in London → dry summers bring the old village back → loop to the boat.
- Hero: the riverbank itself (a place), with a painted toy face. The mocker is the world's label, "Golconda", a deviation like the cotton script's: a real label, not an invented quote.
- "Wait…?" at L11, about 62% of runtime; the explanation is a physical tabletop demonstration (a volcanic pipe and a river ribbon carrying glints).
- 0 personal names (Tavernier is "a French gem dealer").
- Hedges: "likely" (L1), "believed" (L5), "suggests… may" (L12), "would" (L13). Golconda is placed in Telangana (L6); the diggings on the Krishna in Andhra (L3). The pitch's "Kollur–Paritala fields are flooded" is corrected: only Kollur's fields are reported flooded (sources row 1, Left out). The pitch's 2019 date for the Deccan Chronicle report is 2016.
- Distance: the study's press gives about 300 km; the computed great-circle distance from the mine to Vajrakarur village is about 341 km (row 11). The script says "hundreds of kilometres" to stay true to both.
- **Dramatised:** the riverbank's face and its "shrug" (L7) are personification; the stadium, "KRISHNA, PLEASE" and hitchhiker gags are jokes, not claims; the "GOLCONDA DIAMONDS" market sign and the dealer's "60,000" ledger are illustrative props. No dialogue is invented.
- **Gate 1: not passed yet.** Before showing the approval table:
  1. Open the 2024 paper (DOI 10.1007/s12040-024-02260-z). The abstract excerpt reads as mixed on Wajrakarur; if the paper doesn't point to it, rewrite L12 to "rocks hundreds of kilometres away" without the place name.
  2. Find a second site for "1830s" (row 7), or change L9's show to "by the 1800s" and the voice to match.
  3. Open Britannica's Koh-i-Noor page and the Smithsonian's Hope page (rows 2 and 4; both blocked to WebFetch, try a browser).
  4. Open The Hindu's 2017 article (row 13) and confirm the old village still resurfaces in dry summers; the 2016 report said the village sat above the water.
  5. Confirm Kolluru is in Bellamkonda mandal, Palnadu district on the district site (row 14), and open HRP or RCT for the crown (row 12).
  6. Find a second site for the 4 m pit depth (row 6); the number isn't on screen, but L8 depends on it.
- Hindi script waits for English approval (same line IDs).

## 2026-12-10: Hindi and Telugu scripts
- `script.hi.json`: 16 lines, 220 words, hook 14 words, est. 68.6 s at 3.2 words/s. `script.te.json`: 16 lines, 160 words, hook 9 words, est. 69.5 s at 2.3 words/s. `brief.json` languages are now en, hi, te.
- **Pace is unmeasured.** Both rates are planning guesses; the real length comes from the recording and the first Hindi and Telugu builds (`doctrine/hindi.md`, `doctrine/telugu.md`). At these estimates the Hindi runs past the brief's 65 s, so time a read-through first.
- Transcreated, not translated: same line IDs, beats, sources and anchor names as English, and no fact, number, date, place, name or hedge changed. Language check (`check_lang.py`): 0 problems.
- The writer for this batch stopped at a usage limit after saving both scripts, so this section was written by the lead session, which re-ran the checks. The Koh-i-Noor and Hope origin stays "believed" in both languages (checked).
- Working titles (from `docs/stories/index.json`): Hindi "पानी में डूबी हीरों की खदानें"; Telugu "నీటి కింద మునిగిన వజ్రాల గనులు". Add more options at Gate 1.
- Not approved: Gate 1 still needs the English script approved first, then a native speaker's read of each language.

## 2026-12-12: recheck before the Mac build
- Captions (`show`) rewritten to match the spoken words exactly, numbers as digits: en L3, L5, L12. Any extra on-screen detail they carried (exact dates, precise figures, labels) moved to the line's `card` field.
- `python scripts/check_scripts.py` reports 0 problems. Gate 1 is still open.
