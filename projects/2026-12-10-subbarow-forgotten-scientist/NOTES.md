# NOTES: subbarow-forgotten-scientist

## 2026-12-10
- Created from pitch #8 in `docs/pitches/andhra-pradesh.md`, as a story script for the Blender route. The user asked for character-driven animated stories, not fact lists.
- Channel `stories-shorts`, English lead, Hindi re-voice after approval. Style: draft `lacquer-toy-3d`; its look frame isn't approved yet. (The stories-shorts channel card lists only `stickman-story`. The sibling projects use lacquer-toy-3d too, so update the card.)
- Script draft `script.en.json`: 16 lines, 215 words, about 58 s at the format's pace.
- **Arc:** a man who scrubs bedpans by night and studies at Harvard by day → a doctor from Bhimavaram starting over, with 2 brothers lost to tropical disease → he works out how muscles store quick energy and the part ATP plays → Harvard never gives him a permanent post → he quietly moves to a drug company → three escalations: folic acid from scratch, a golden mould that makes the first broad-spectrum antibiotic, folic acid's "evil twins" → "Wait, why want a fake vitamin?" → the lock-and-key explanation → methotrexate, still used today → his heart stops in 1948 → a 1950 magazine: "you've probably never heard of" him (the name reveal) → "Now you have", and the loop returns to the mop.
- **Wait turn:** L11, at about 67% of runtime. The physical explanation is the cell-and-lock prop (shot 12).
- **Names:** one name, held to L15, delivered inside a real 1950 quote (sources row 15). Fiske, Farber and Duggar are not named.
- **Hedges:**
  - L5 says he "works out how muscles store quick energy, and the part ATP plays". It never says he discovered ATP (row 5).
  - L6 says Harvard never gives him a permanent post, which is sourced. L7 doesn't say it is *why* he left, because Hektoen 2025 disputes that (row 6).
  - No birth year (1895 or 1896), Lederle year (1940 or 1942) or arrival year (1922 or 1923) is used, because the sources conflict. Age at death is "early fifties".
  - L9 says "his team" because Duggar, working under him, found the mould (row 10).
  - The Nobel claim is left out: I could not open a source for it (see Left out). The brief allowed it only as "some say".
- **Jokes:** the pillow (L4), the bus (L5), the relaxing spinach (L8), the evil twins (L10). None is about illness, death or a community.
- **Dramatised:** no invented quotes. Visual inventions: the clerk's stamp turning his degree into a student cap, the "PERMANENT POST" door, the "MISSING" pillow poster, and the villain moustache on the molecule twin. The lock-and-key is our metaphor for how an antifolate works, not a quote from a source.
- **Gate 1: not passed yet.** Before showing the approval table:
  1. Open the MDedge "ex-hospital porter" article in a browser (WebFetch got only the title) and confirm "night porter at Brigham" and the tenure line (rows 1, 6, 12).
  2. Find a second site for "his Indian degree wasn't recognised" (row 3), or keep the softer wording "starts over as a student" (current).
  3. Open the 1946 *Science* paper or a review for the folic-acid synthesis date (row 8).
  4. If the user wants the Nobel line, open the source behind "many think he would have won the Nobel Prize" first. Then add it as "some say".
  5. Try to find a scan or archive copy of the April 1950 *Argosy* article for the L15 quote (row 15).
  6. Update the stories-shorts channel card to allow `lacquer-toy-3d`.
- The Hindi script waits for English approval (same line IDs). Hindi runs longer: L5 is the longest line and the first to trim.

## 2026-12-10: Hindi and Telugu scripts
- `script.hi.json`: 16 lines, 220 words, hook 17 words, est. 68.7 s at 3.2 words/s. `script.te.json`: 16 lines, 160 words, hook 10 words, est. 69.5 s at 2.3 words/s. `brief.json` languages are now en, hi, te.
- **Pace is unmeasured.** Both rates are planning guesses; the real length comes from the recording and the first Hindi and Telugu builds (`doctrine/hindi.md`, `doctrine/telugu.md`). At these estimates the Hindi runs past the brief's 65 s, so time a read-through first.
- Transcreated, not translated: same line IDs, beats, sources and anchor names as English, and no fact, number, date, place, name or hedge changed. Language check (`check_lang.py`): 0 problems.
- The writer for this batch stopped at a usage limit after saving both scripts, so this section was written by the lead session, which re-ran the checks. Checked by the lead session: L5 keeps the muscle-energy and ATP wording (never "discovered ATP"); L15 translates the 1950 magazine line faithfully. Decide at Gate 1 whether its caption shows the translation or the English original.
- Working titles (from `docs/stories/index.json`): Hindi "रात को अस्पताल में काम, दिन में हार्वर्ड"; Telugu "రాత్రి ఆసుపత్రిలో పని, పగలు హార్వర్డ్‌లో చదువు". Add more options at Gate 1.
- Not approved: Gate 1 still needs the English script approved first, then a native speaker's read of each language.

## 2026-12-12: recheck before the Mac build
- Captions (`show`) rewritten to match the spoken words exactly, numbers as digits: en L5, L8, L9, L14, L15; hi L3, L5, L9, L15; te L3, L5, L9, L15. Any extra on-screen detail they carried (exact dates, precise figures, labels) moved to the line's `card` field.
- `python scripts/check_scripts.py` reports 0 problems. Gate 1 is still open.
