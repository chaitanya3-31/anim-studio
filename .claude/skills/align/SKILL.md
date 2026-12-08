---
name: align
description: Turn the voice track into timeline.json with a time for every script word, matched back to the script and checked against every anchor. Use as step 4 of make-video, or after any re-record.
---

# align

Reads: `script.<lang>.json`, `audio/voice.<lang>.wav`, `doctrine/timing-contract.md`, `doctrine/hindi.md`.
Writes: `projects/<id>/timeline.<lang>.json` (schema `schemas/timeline.schema.json`).

## Steps
1. Transcribe with Whisper word timestamps: mlx-whisper on the Mac (large-v3-turbo; `language` from the script). **No script prompt** [W05].
2. Normalise heard and script words the same way: Unicode NFC, keep combining marks, drop punctuation and the danda. Never filter to `[a-z0-9]`.
3. Match heard words to `say` words with difflib. Words Whisper missed get times interpolated between their neighbours, and are flagged.
4. Whisper swallows pauses into the next word: find silences in the audio itself and move word starts to the end of the nearest silence [Finn W04].
5. Resolve every anchor. Unheard or ambiguous anchors **fail** the step.
6. Report: match rate, flagged words, total duration.

## Outside timings
`--import words.json` accepts `[{"w","s","e"}]` from another tool and runs steps 2–6 on it.

Tool: `engine/tools/align.py` (to build on the Mac; see `engine/tools/README.md`).
