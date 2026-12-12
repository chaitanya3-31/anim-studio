# NOTES: rrr-heroes-never-met

## 2026-12-10
- Created from pitch #6 in `docs/pitches/andhra-pradesh.md`, as a story script for the Blender route. The user asked for character-driven animated stories, not fact lists.
- Channel `india-history-hi` (Hindi lead). The English script comes first; Hindi follows after Gate 1 with the same line IDs.
- Style: draft `lacquer-toy-3d`; its look frame isn't approved yet. **Mismatch to flag:** the india-history-hi channel card lists `map-collage`, `flat-vector-science` and `stickman-story`, not `lacquer-toy-3d`. The brief uses lacquer-toy-3d as asked. Add it to the channel card, or change the style, at Gate 1.
- Script draft `script.en.json`: 15 lines, 224 words, about 60 s at the format's pace.
- **Arc:** film friends who never met → hero one in the Godavari hills, where an 1882 law bans podu farming and Adivasis build roads for almost no pay → a young healer-ascetic listens → three police stations in three days (Aug 1922) → he warns them by chilli arrow and signs for the guns → a British report blames "some Calcutta secret society" → special forces and nearly 2 years to catch him (name revealed) → killed May 1924 → "Wait, where's hero two?" → the camera pulls back along the table to a second diorama: a Gond leader fighting the Nizam's Hyderabad State, killed 1940 → their friendship is the film's invention, and the loop returns to the frame-1 film frame.
- **Wait turn:** L12, at about 76% of runtime. The physical explanation is one continuous camera pull-back along the board, from Set A to Set B. No map.
- **Names:** one spoken name, Alluri Sitarama Raju, held to L10 (about 63%). Komaram Bheem appears only on his toy's name tag (L13), so the spoken names stay at one. The user may prefer to say both (Gate 1 question).
- **Statements the brief requires, all said plainly:** the friendship is invented (L1, L15); Raju's fight was in the Godavari hills of today's Andhra Pradesh (L2); Bheem's was in the Nizam's Hyderabad State, today's Telangana (L13). The rebellion dates (Aug 1922, May 1924) are on screen in L5 and L11.
- **Hedges:** the chilli-arrow warning is "accounts say" (L7). Raju's age is "still in his twenties" because the birth year is 1897 or 1898. Bheem's death is given as the year only; the day conflicts between sources. "Hundreds of kilometres" is computed (about 375 km, sources row 13).
- **Violence:** off-screen. Both deaths are stated in one plain clause over a lamp going out. No firing, blood or bodies. The jokes (L4, L8, L9) are about a forest department, a diary and a report, never about the raids' violence, death or any community.
- **Film:** named in words only (L1, L15). The Blender plan bans its posters, costumes, poses and scenes. Raju is not shown with a bow or in saffron.
- **Dramatised:** no invented quotes. The "Calcutta secret society" words come from a real British report (sources row 9). These visuals are invented and carry "illustrative" tags where they are documents: the note on the arrow, the diary signature and due-date card, the "SECRET SOCIETY?" stamp, the "FOREST ACT 1882" sign. The guard dropping one coin, the guard with the plant ledger and the shrugging trees are visual gags, not claims.
- **Format deviation:** the "mocker" beat (L3) is the forced-labour system itself, not a quoted person, the same approach as the cotton-milk-statue example.
- **Gate 1: not passed yet.** Before showing the approval table:
  1. Open The Hindu's chilli-post article directly on thehindu.com (inkl returned 403). Sources row 7.
  2. Find a second site for the "some Calcutta secret society" quote (row 9), or swap L9 for the ₹10,000 reward line (see Left out).
  3. Add one scholarly or primary source for rows 4–8. Candidates: David Arnold on the Gudem-Rampa risings, or the 1922–24 Agency reports.
  4. Confirm the Chintapalli and Jodeghat coordinates from a non-Wikipedia source (row 13).
  5. Ask the user: speak Bheem's name, or keep it on the name tag only?
  6. Resolve the channel/style mismatch above.
  7. Before Gate 2, compare shots 1 and 15 with the film's posters so nothing echoes them.
- The Hindi script waits for English approval. Hindi runs longer, so expect to trim L4 or L9.

## 2026-12-10: Hindi and Telugu scripts
- `script.hi.json`: 15 lines, 220 words, hook 14 words, est. 68.8 s at 3.2 words/s. `script.te.json`: 15 lines, 162 words, hook 9 words, est. 70.6 s at 2.3 words/s. `brief.json` languages are now en, hi, te.
- **Pace is unmeasured.** Both rates are planning guesses; the real length comes from the recording and the first Hindi and Telugu builds (`doctrine/hindi.md`, `doctrine/telugu.md`). At these estimates the Hindi runs past the brief's 65 s, so time a read-through first.
- Transcreated, not translated: same line IDs, beats, sources and anchor names as English, and no fact, number, date, place, name or hedge changed. Language check (`check_lang.py`): 0 problems.
- The writer for this batch stopped at a usage limit after saving both scripts, so this section was written by the lead session, which re-ran the checks. Checked by the lead session: hedges kept ("बताया जाता है" / "చెబుతారు" in L7, "अंदाज़ा" / "ఊహ" for the British report in L9); the friendship is called the film's invention in L15; deaths are stated in one plain clause (L11, L14). Telugu is 162 words, two over the 160 target.
- Working titles (from `docs/stories/index.json`): Hindi "RRR के दोनों नायक असल में कभी मिले ही नहीं"; Telugu "RRR హీరోలు నిజ జీవితంలో ఎప్పుడూ కలవలేదు". Add more options at Gate 1.
- Not approved: Gate 1 still needs the English script approved first, then a native speaker's read of each language.

## 2026-12-12: recheck before the Mac build
- Captions (`show`) rewritten to match the spoken words exactly, numbers as digits: en L2, L7, L9, L11, L13, L14; hi L1, L2, L13; te L1, L2, L11, L13, L14. Any extra on-screen detail they carried (exact dates, precise figures, labels) moved to the line's `card` field.
- `python scripts/check_scripts.py` reports 0 problems. Gate 1 is still open.
