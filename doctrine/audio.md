# Audio

## Voice
- **Default: your own voice.** Record one take per line or one continuous take in a quiet room, 48 kHz WAV.
- Free TTS: Kokoro (English; Apache-2.0, commercial use OK), Indic Parler-TTS (Hindi, local; its model card says Apache-2.0 but sources disagree, so confirm the licence before a Hindi video is monetized). Paid only with approval: Sarvam, ElevenLabs (state the credit cost first, one take; check the plan allows commercial use, as ElevenLabs' free plan doesn't).
- Never edge-tts (an unofficial use of Microsoft's online voices) in a published video.
- Trim **real silence only**: quieter than about −44 to −58 dB for at least 60–90 ms, keeping 35–90 ms either side [Finn W04, Caesar `tighten_voice.py`]. Never trim at Whisper word boundaries; it cuts syllables [Caesar].
- **Never time-stretch** (no `atempo`, no rate change). Even 1.1× smears the voice. Shorten the script instead [Caesar, W05, X1].
- Join sentences with commas in TTS scripts; TTS leaves 0.5–0.85 s gaps at full stops [W05]. Avoid long comma chains, which go monotone [Caesar].
- Level the voice to about −16 LUFS before mixing [W05].

### Voice-quality gate (English; recalibrate for Hindi) [Finn W05]
- 3.5–4.5 words/s while talking.
- Gaps between sentences: median 0.12–0.25 s, none over 0.35 s; pauses under 13% of runtime.
- Pitch range ≥12.5 semitones; pitch movement ≥11 semitones/s.
- 1–4 s of breaths per minute sounds natural; 9–13 s of dead air per minute sounds robotic.
- A word with pitch found in under 20% of its frames is whispered: redo that line.

## Music and sound effects
- Licence order: your own / code-generated (Theo's numpy generators) → CC0 → CC BY with a credit line → YouTube Audio Library. Log every file, its licence and the platforms that licence allows in `projects/<id>/credits.md`.
- **Cross-posting.** Most YouTube Audio Library tracks (standard licence) may only be used in videos on YouTube; its Creative Commons tracks may go elsewhere with credit. A video that will also go to Reels, Facebook or Snapchat uses only code-made, CC0 or CC BY music. Use standard-licence Audio Library tracks only in YouTube-only videos.
- **Shorts.** When a Short uses licensed music from YouTube's Shorts library, part of that Short's revenue goes to the music rights holders. Code-made beds avoid this.
- Mixkit files may be used in videos but never committed or redistributed. Never scrape Mixkit previews (Theo's story-video kit does).
- A new music bed for every video; change mood at the twist [Caesar].
- Sound effects: ~7–8 hits per 10 s in Stories, peaking around −12 dB; whooshes 0.15 s before transitions; big hits placed in pauses; one big hit every 7–10 s at most [Caesar, W04, W08].
- Drama: drop the music for 1–2 s on a key word [W08].

## Mix
- Music bed starts ~18 dB under the voice.
- Ducking: 30 ms attack, 0.3 s hold, 0.45 s release [Finn X1].
- **Gate: voice ≥15 dB over everything else, measured** (median gap), and background louder than voice in under 1% of talking time [X1, W05, W07].
- If the voice already hits the peak cap, pull everything else down instead.

## Master
- Two-pass loudnorm to −14 LUFS integrated, true peak −1.5 dB.
- AAC 256 kbps with `-aac_pns 0 -aac_is 0` to avoid artefacts [Theo explainer].
- Stereo 48 kHz.
