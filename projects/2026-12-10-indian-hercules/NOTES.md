# NOTES: indian-hercules

## 2026-12-10
- Created from pitch #9 in `docs/pitches/andhra-pradesh.md`, as a story script for the Blender route.
- Style: draft `lacquer-toy-3d`.
- Script draft `script.en.json`: 17 lines, about 205 words, about 55 s. Arc: elephant on his chest → village boy who won't study → sent away → gym and kusti → chains, cars, elephant (1911) → circus → Buckingham Palace → "Indian Hercules" → Kaliyuga Bheema → trains others → stadium with his name, held to the end → loop.
- Hedges: every feat is "accounts say" or "people say". The king is generic, with no name and no likeness.
- **Gate 1: not passed yet.** Before showing the approval table:
  1. Open rows 1–7.
  2. Find a second site for 1882 and 1911, and for the stadium (row 7).
- Hindi script waits for English approval.

## 2026-12-10: Hindi and Telugu scripts
- `script.hi.json`: 17 lines, 211 words, hook 14 words, est. 66.0 s at 3.2 words/s. `script.te.json`: 17 lines, 142 words, hook 9 words, est. 61.7 s at 2.3 words/s. `brief.json` languages are now en, hi, te.
- **Pace is unmeasured.** Both rates are planning guesses; the real length comes from the recording and the first Hindi and Telugu builds (`doctrine/hindi.md`, `doctrine/telugu.md`). At these estimates the Hindi runs past the brief's 65 s, so time a read-through first.
- Transcreated, not translated: same line IDs, beats, sources and anchor names as English, and no fact, number, date, place, name or hedge changed. Language check (`check_lang.py`): 0 problems.
- The writer for this batch stopped at a usage limit after saving both scripts, so this section was written by the lead session, which re-ran the checks. Every feat keeps its "accounts say" hedge in both languages (checked).
- Working titles (from `docs/stories/index.json`): Hindi "कहते हैं उसने सीने पर हाथी चलवाया"; Telugu "ఛాతీ మీద ఏనుగును నడిపించుకున్నాడట". Add more options at Gate 1.
- Not approved: Gate 1 still needs the English script approved first, then a native speaker's read of each language.

## 2026-12-12: recheck before the Mac build
- Captions (`show`) rewritten to match the spoken words exactly, numbers as digits: en L3, L4, L6, L7, L9, L12, L14; te L9. Any extra on-screen detail they carried (exact dates, precise figures, labels) moved to the line's `card` field.
- `python scripts/check_scripts.py` reports 0 problems. Gate 1 is still open.
