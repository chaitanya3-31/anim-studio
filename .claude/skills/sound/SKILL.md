---
name: sound
description: Place sound effects and music on cue, duck under the voice, gate the mix and master to -14 LUFS. Use as step 7 of make-video.
---

# sound

Reads: `shots.json` (sound cues), `timeline.<lang>.json`, `audio/voice.<lang>.wav`, `doctrine/audio.md`.
Writes: `projects/<id>/audio/mix.<lang>.wav`, `credits.md`, and the muxed MP4 in `out/`.

## Steps
1. Build a cue list from `shots.json`: each effect at an anchor, whooshes 0.15 s before transitions, big hits in pauses.
2. Pick music and effects in licence order (`audio.md`); log each file and licence in `credits.md`. Code-generated effects and beds (ported from Theo's numpy generators) need no credit.
3. Mix: bed ~18 dB under the voice, ducking 30 ms / 0.3 s / 0.45 s.
4. Measure the gate: voice ≥15 dB over background; background louder than voice in under 1% of talking time.
5. Two-pass loudnorm to −14 LUFS, true peak −1.5 dB; mux with AAC per `audio.md`.

Tool: `engine/tools/mix.py` (to build on the Mac).
