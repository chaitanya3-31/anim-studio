# NOTES: lightning-count

## 2026-12-10
- Created on the user's request for stories "on your own" in Hindi and Telugu, next to the 20 true Andhra Pradesh stories. **This one is original fiction**: a fable set in Andhra Pradesh whose explanation beat is real science.
- **Label it as a story.** A small "కథ / कहानी / a story" tag sits on screen for the first 3 s and the description says it is fiction. Never title or describe it as a true event.
- Channel fit: `stories-shorts` promises true stories. This fable needs either a named lane on that card ("science fables") or its own channel. **Decide at Gate 1**; no card was changed.
- Scripts: `script.te.json` (lead) 17 lines, 148 words, about 64 s; `script.hi.json` 224 words, about 70 s; `script.en.json` 217 words, about 57 s. Telugu and Hindi pace is **unmeasured** (estimates use 2.3 and 3.2 words/s); time a read-through before Gate 1 and trim if it runs past 70 s.
- Arc: hook (a girl stops a harvest by counting) → last field of the harvest → thunder on 15 → the uncle mocks → 9, then 6 → "we'll stand under the palm" → she shouts run → "how do fingers measure a storm?" → sound takes 3 seconds a kilometre → the bolt hits the palm → 12 adults count with her.
- Style: draft `lacquer-toy-3d` (Blender route). Its look frame isn't approved yet.
- **Dramatised (all of it):** every character, every line of dialogue and every number that belongs to the story is invented. No real person or village is shown.
- Safety guard: the crew should have left at the first count (15 s is inside the 30-second rule). The script says so in L14 ("already too close") and the plan puts the 30-second rule on screen, so nobody learns that 2 km is the moment to run.
- The shelter is a proper building, entered fully. Don't redraw it as a shed, a veranda or a tractor.
- Title options (the ending stays hidden):
  - తెలుగు: వేళ్ళతో పిడుగును కొలిచిన పిల్ల
  - తెలుగు: ఒకటి, రెండు, మూడు… పరిగెత్తండి!
  - हिंदी: उँगलियों से बिजली नापने वाली बच्ची
  - हिंदी: एक, दो, तीन… भागो!
  - English: The Girl Who Measured a Storm on Her Fingers
- **Gate 1: not passed yet.** Before showing the approval table:
  1. Open sources 1–3 and 5 and replace `(search excerpt)` with `(read)`; confirm the exact NOAA wording on safe shelter.
  2. Find row 4 (lightning and the tallest object) on a weather-service page.
  3. Check India's own guidance (NDMA lightning do's and don'ts) and use its wording for the on-screen card.
  4. Read all three scripts aloud with a timer; trim Hindi first if it passes 70 s.
  5. Have a native Telugu speaker and a native Hindi speaker read the lines once for natural wording.
  6. Decide the channel or lane for fiction (see above).

## 2026-12-12: recheck before the Mac build
- Captions (`show`) rewritten to match the spoken words exactly, numbers as digits: en L13; hi L13; te L11, L14. Any extra on-screen detail they carried (exact dates, precise figures, labels) moved to the line's `card` field.
- `python scripts/check_scripts.py` reports 0 problems. Gate 1 is still open.
