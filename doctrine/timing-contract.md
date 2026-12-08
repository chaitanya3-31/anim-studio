# Timing contract

One rule: **the voice is the clock.** Animation never decides timing; spoken words do.

## The chain
1. `script.<lang>.json` (schema `schemas/script.schema.json`): lines with `id`, `say` (what is spoken), `show` (what captions and on-screen text display), `beat`, and named `anchors`.
2. The voice is recorded or generated, then trimmed of real silence only (`doctrine/audio.md`).
3. `align` transcribes it with Whisper (no script prompt), matches the heard words back to the `say` words with difflib on normalised text, and writes `timeline.<lang>.json` (`schemas/timeline.schema.json`).
4. `storyboard` writes `shots.json`, where every event points at an anchor, never at seconds.
5. The renderer converts anchors to frames at render time: `frame = round(word.start * fps) + offset`.

## Anchors
- Written as `"<line-id>:<word>"` or `"<line-id>:<word>#<n>"` for the nth occurrence inside that line.
- An anchor that matches more than one word without `#n` is an **error**.
- An anchor whose word was not heard is an **error** (the `align` step fails; it does not fall back to the first word).
- Offsets are in frames: `"<line-id>:<word>+4"` lands 4 frames after the word starts.

## Defaults
- Each shot starts 0.08 s before its phrase [Finn X1]. Captions appear 0.1 s early [W05].
- Expression changes land 2 frames before the word [Caesar].
- The final hold is 1.2–1.5 s after the last word, or a cut 0.05–0.5 s after it for loop endings [Caesar].

## Outside timings
If word times come from elsewhere (an ElevenLabs timestamp file, a manual edit), import them through `align --import words.json`. They still go through the same matching and anchor checks.

## Re-voicing
A new language or a new take reuses `shots.json` unchanged: anchors resolve against the new `timeline.<lang>.json`. If a line's anchor word changes between languages, both scripts list it under the same anchor name.
