# NOTES: prakasam-bares-chest

## 2026-12-10
- Created from pitch #10 in `docs/pitches/andhra-pradesh.md`, as a story script for the Blender route. The user asked for character-driven animated stories, not fact lists.
- Channel `india-history-hi` (Hindi lead). The English script comes first; Hindi follows after Gate 1 with the same line IDs.
- Style: draft `lacquer-toy-3d`; its look frame isn't approved yet. **Mismatch to flag:** the india-history-hi channel card doesn't list `lacquer-toy-3d`. Add it, or change the style, at Gate 1.
- Script draft `script.en.json`: 18 lines, 221 words, about 61 s at the format's pace.
- **Arc:** he opens his shirt in front of armed police (the hook is the climax) → rewind: a poor boy whose father dies when he is 11, a mother running an eating house → weak at school, a star on stage as the heroine → a second-grade pleader barred from the higher courts (mocker) → he sails to England and returns a barrister (calm) → three escalations: one of India's top lawyers (1921 he walks out of court), a 3-language newspaper that eats his savings, 1928 black flags → "Wait, what are they protesting?" → seven members, no Indians → protests banned, police fire, the warning about the body → he opens his shirt and walks → nobody fires → Andhra Kesari → a Chennai road named for Andhra State's first Chief Minister, the name reveal and the loop back to the frame-1 street.
- **Wait turn:** L11, at about 62% of runtime. The physical explanation is the commission table with its "Members 7 · Indians 0" scoreboard. This is near the low edge of the 60–85% window. If `align` puts it under 60%, trim L13 or L18 rather than padding the setup.
- **Names:** one name, Tanguturi Prakasam, held to the last line. The protester isn't named.
- **Hedges:**
  - The firing and the death: "reports say" (L13). The accounts differ on place, date and his words (sources row 1).
  - None of his words is quoted. L1 and L15 describe the act only.
  - The road is "a Chennai road" that carries his name. The script doesn't claim it is the street of the incident, because only DT Next says so (row 18).
  - England's year (1903 or 1904) and the incident's date (3 Feb or 2 Mar 1928) are not given.
- **Tone:** neutral, with no anti-British rant. L12 states the commission's make-up as a fact, with no joke attached. Police and officials are calm toys, not villains (Blender plan rules). The jokes are about the stage heroine, the courtroom as a stage and a hungry newspaper, so none is near the firing.
- **Violence:** nothing fired or bleeding on screen. The protester is represented by a dropped flag; the firing happens off-screen over a cutaway to birds and sky.
- **Dramatised:** L14's police warning is a paraphrase of the reported warning (row 13), not a quote. Invented visuals with "illustrative" tags: the pleader sign, the "PROTESTS BANNED" board and the scoreboard. The money-eating press and the lion toy are visual metaphors.
- **Gate 1: not passed yet.** Before showing the approval table:
  1. Find a stronger, ideally contemporary or scholarly, source for the 1928 incident: Madras newspaper archives (*The Hindu*, Feb–Mar 1928), a biography, or the Andhra Pradesh government's own profile. Rows 1, 12, 13 and 15 rest on features and a historian's column.
  2. Open the 1928 press wire (Papers Past) in a browser; the page text didn't load for the agent. Find a Madras-specific second site for the black flags and hartal (row 10).
  3. Find a stronger second source for the mother's eating house (row 3). The current two are an opinion column and an uncited Substack.
  4. Pin the incident's date (3 Feb vs 2 Mar 1928). This doesn't change the script, but it belongs in the description.
  5. Resolve the channel/style mismatch above.
  6. Optional: a second site for the ₹2 saree story (Left out), which would make a stronger setup number than "eleven".
- The Hindi script waits for English approval. Hindi runs longer: trim L7 or L9 first, and recheck that the Wait still lands after 60%.

## 2026-12-10: Hindi and Telugu scripts
- `script.hi.json`: 18 lines, 220 words, hook 15 words, est. 68.8 s at 3.2 words/s. `script.te.json`: 18 lines, 162 words, hook 11 words, est. 70.2 s at 2.3 words/s. `brief.json` languages are now en, hi, te.
- **Pace is unmeasured.** Both rates are planning guesses; the real length comes from the recording and the first Hindi and Telugu builds (`doctrine/hindi.md`, `doctrine/telugu.md`). At these estimates the Hindi runs past the brief's 65 s, so time a read-through first.
- Transcreated, not translated: same line IDs, beats, sources and anchor names as English, and no fact, number, date, place, name or hedge changed. Language check (`check_lang.py`): 0 problems.
- The writer for this batch stopped at a usage limit after saving both scripts, so this section was written by the lead session, which re-ran the checks. Checked by the lead session: the firing stays "ख़बरों के मुताबिक़" / "వార్తల ప్రకారం" (L13); the young man is not named; no partisan wording. Telugu is 162 words, two over the 160 target.
- Working titles (from `docs/stories/index.json`): Hindi "बंदूक़ों के सामने सीना खोल देने वाला आदमी"; Telugu "తుపాకుల ముందు ఛాతీ చూపిన మనిషి". Add more options at Gate 1.
- Not approved: Gate 1 still needs the English script approved first, then a native speaker's read of each language.

## 2026-12-12: recheck before the Mac build
- Captions (`show`) rewritten to match the spoken words exactly, numbers as digits: en L2, L5, L8, L9, L10, L12, L18; hi L5, L10, L12, L18; te L3, L10, L12, L18. Any extra on-screen detail they carried (exact dates, precise figures, labels) moved to the line's `card` field.
- `python scripts/check_scripts.py` reports 0 problems. Gate 1 is still open.
