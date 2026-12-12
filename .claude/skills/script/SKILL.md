---
name: script
description: Write the narration script as say/show lines on the format's beat template and get the user's Gate 1 approval. Use as step 2 of make-video or when asked to write or revise a script.
---

# script

Reads: the brief, `sources.md`, the format card's beat template, `doctrine/defaults.md`, `doctrine/captions.md`, `doctrine/hindi.md` for Hindi.
Writes: `projects/<id>/script.<lang>.json` (schema `schemas/script.schema.json`).

## Writing rules
- Follow the format card's beat template and length. Estimate seconds per line from the format's pace.
- One line = one visual idea. Every clause must be something that can be acted or shown [Caesar].
- Hook rule from the format card. Specific numbers, present tense, "you" address where the format allows [Caesar].
- TTS scripts: join sentences with commas rather than full stops, but avoid long comma chains [W05, Caesar].
- No "not X but Y" constructions, forced lists of three or one-line morals [Bruce kit].
- `say` is what is spoken (numbers in words); `show` is the caption: the same words, with spoken numbers as digits (Indian grouping for Indian audiences) and nothing added or dropped. Put an exact date, precise figure or label in the optional `card` field instead (`doctrine/captions.md`).
- Mark `anchors` for every word an event will land on (`doctrine/timing-contract.md`).
- Every claim points at a `sources.md` row.

## Gate 1
Run `python scripts/check_scripts.py projects/<id>` (structure, anchors, sources, captions match the voice, second languages match English) and the machine checks in `doctrine/gates.md` (length, sources, fact gate, hook). Then show the user one table:

| Line | Beat | Say | Show | Est. s | Sources |
|---|---|---|---|---|---|

with the total word count and estimated length. **Wait for approval.** Record it in `NOTES.md`.

## Second language
Write `script.<lang>.json` with the same line IDs and anchor names. Re-check length: Hindi usually runs longer in words, Telugu much shorter (it joins postpositions onto the word).
- Transcreate, don't translate: write each line the way a storyteller would say it in that language, but never add, drop or change a fact, a number or a hedge.
- Hindi follows `doctrine/hindi.md`; Telugu follows `doctrine/telugu.md`.
- After any script edit, re-run `python scripts/reading_copy.py` so the reading copies in `docs/stories/` match.
