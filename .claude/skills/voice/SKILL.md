---
name: voice
description: Produce the clean narration track for an approved script, from the user's recording or a free TTS, and run the voice-quality gate. Use as step 3 of make-video.
---

# voice

Reads: the approved `script.<lang>.json`, the channel card's voice section, `doctrine/audio.md`, `doctrine/hindi.md`.
Writes: `projects/<id>/audio/voice.<lang>.wav` (48 kHz mono) and `audio/voice.<lang>.json` (source, settings, measurements).

## Sources, in order
1. **The user's own recording** (default). Give them a line-by-line reading sheet from `say`. Accept one file per line or one continuous take.
2. **Free local TTS**: Kokoro for English; Indic Parler-TTS for Hindi, and for Telugu only if an audition sounds natural (otherwise the user records Telugu). Audition voices; never guess voice IDs.
3. **Paid TTS** (Sarvam, ElevenLabs): only after the user approves the stated cost. One take.

## Clean-up
- Trim real silence only (`engine/tools/tighten_voice.py`, from Caesar's kit). Never cut at Whisper word times.
- No time-stretching. If it runs long, go back to `script` and shorten.
- Level to about −16 LUFS.

## Voice gate
Run the gate in `doctrine/audio.md` and write the numbers to `voice.<lang>.json`. A failed line is re-recorded or re-generated, not stretched. Hindi thresholds are provisional until calibrated.

Done when the track passes and the user has heard it (or recorded it).
