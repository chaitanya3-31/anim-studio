# NOTES: kurnool-diamond-hunt

## 2026-12-10
- Created from pitch #3 in `docs/pitches/andhra-pradesh.md`, as a story script for the Blender route. One of three diamond-belt stories written together (#2, #3, #4); each stands alone and none shares a line or beat with the others. The deep geology stays in #4; this one is only about the surface and the rain.
- Channel: `stories-shorts`, lead language English. The pitch also lists `india-history-hi`; the Hindi re-voice could go there. Ask the user at Gate 1.
- Style: draft `lacquer-toy-3d`. Its look frame isn't approved yet.
- Script draft `script.en.json`: 17 lines, 216 words, about 59 s at the format's pace. Arc: thousands staring at the ground → "dropped its keys" → imagine you own a field in Tuggali (3 finds in 48 hours, 2021) → strangers before breakfast → the mocker ("we'll step between the rows… mostly") → you put up a sign and keep ploughing → rain one neighbours, rain two tents, rain three traders → most go home with sore backs → "does the rain bring the diamonds?" → it washes the soil off and the sun finds them → finds come from people working the land → a Tuggali farmer turns one up with her plough (2025, reported) → loop to the crowd staring at the ground.
- Hero: "you", an imagined field owner, introduced with "Imagine you…" (L3). The payoff farmer is a real reported person, unnamed. 0 personal names.
- "Wait…?" at L12, about 61% of runtime; the explanation is a physical cutaway of soil layers sliding off and a glint in the sun.
- Hedges: every find is "reportedly" (L3, L16). No prices anywhere, in voice, captions or props: the channel bans get-rich framing, and the prices are traders' claims. The story is about luck, work and the land.
- District names checked: Tuggali mandal is in Kurnool district after the 2022 split (row 11, search excerpt).
- **Dramatised:** the field owner ("you") is a composite; the order "first rain neighbours, second rain tents, third rain traders" is a story device built from the reported facts (rows 1, 5, 6), not one real season; the hunter's line in L6 is invented for a generic figure; the "PLEASE KEEP OFF THE CROP" sign wording, the railway-station and wedding gags and the farmer's toy are illustrative.
- **Gate 1: not passed yet.** Before showing the approval table:
  1. Find a second site for the 2025 ploughing find (row 10) and its on-screen "2025". If none turns up, swap L16 for an older, better-sourced report of a farm worker finding a stone while working the field (row 9), and change the year.
  2. Find a second site for "most return empty-handed" (row 7) and for farmers' signs and watchmen (row 4).
  3. Open the Deccan Herald 2025 article ("From debt to dreams…", 403 to WebFetch; try a browser) for the "thousands" in L1 and L17.
  4. Open the Sakshi 2021 report (row 2) and the Kurnool district site's mandal list (row 11).
  5. Re-check that "Kurnool's fields" covers every place named: Jonnagiri, Tuggali and Lower Chintalkonda are in Tuggali mandal, Kurnool district.
- Hindi script waits for English approval (same line IDs).

## 2026-12-10: Hindi and Telugu scripts
- `script.hi.json`: 17 lines, 220 words, hook 14 words, est. 68.7 s at 3.2 words/s. `script.te.json`: 17 lines, 160 words, hook 9 words, est. 69.2 s at 2.3 words/s. `brief.json` languages are now en, hi, te.
- **Pace is unmeasured.** Both rates are planning guesses; the real length comes from the recording and the first Hindi and Telugu builds (`doctrine/hindi.md`, `doctrine/telugu.md`). At these estimates the Hindi runs past the brief's 65 s, so time a read-through first.
- Transcreated, not translated: same line IDs, beats, sources and anchor names as English, and no fact, number, date, place, name or hedge changed. Language check (`check_lang.py`): 0 problems.
- The writer for this batch stopped at a usage limit after saving both scripts, so this section was written by the lead session, which re-ran the checks. No get-rich or gambling wording in either language (checked).
- Working titles (from `docs/stories/index.json`): Hindi "बारिश होते ही जहाँ लोग हीरे ढूँढ़ने आते हैं"; Telugu "వాన పడితే జనం వజ్రాలు వెతికే పొలం". Add more options at Gate 1.
- Not approved: Gate 1 still needs the English script approved first, then a native speaker's read of each language.

## 2026-12-12: recheck before the Mac build
- Captions (`show`) rewritten to match the spoken words exactly, numbers as digits: en L3, L11, L16. Any extra on-screen detail they carried (exact dates, precise figures, labels) moved to the line's `card` field.
- `python scripts/check_scripts.py` reports 0 problems. Gate 1 is still open.
