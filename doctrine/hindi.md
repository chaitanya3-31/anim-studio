# Hindi (Devanagari) rules

No reviewed kit handles Hindi: every one strips non a–z text when matching words, uses English-only Whisper, and ships Latin-only fonts. These rules are ours.

## Script
- Write Hindi and English versions as separate `script.<lang>.json` files that share line IDs. Never translate after timing.
- Write every number twice: `say` (spoken: "डेढ़ लाख") and `show` (on screen: "1.5 लाख" or "1,50,000").
- Mark the anchor word for each cue in both languages. Hindi puts the verb last, so a cue that lands "on the verb" moves to the end of the line.

## Alignment
- Whisper: a multilingual model with `language="hi"` (mlx-whisper large-v3-turbo on the Mac). Expect looser word times, digits for spoken numbers, and occasional Urdu-script or romanised output.
- Normalise both sides before matching: Unicode NFC, keep combining marks (matras, virama, nukta, anusvara, chandrabindu), drop punctuation including the danda (।). Never use an `[a-z0-9]` filter; in Python use the `regex` module (`\p{L}\p{M}`), in JS `Intl.Segmenter`.
- "nth occurrence of a word" fails on है, के, में, और. Anchor cues on content words, or on line ID + word index.

## Captions
- Postpositions and auxiliaries (का, की, के, में, से, को, ने, पर, है, हैं, था, थी) attach to the **previous** word. A chunk never starts with one.
- Measure chunk width in pixels, not characters.
- Never letter-space Devanagari; it breaks the headline bar (shirorekha).
- Type, reveal or "ransom-note" text by **grapheme cluster** (`Intl.Segmenter`), never by code point, or vowel signs and conjuncts break apart.
- Devanagari sits taller: line height 1.3–1.4×, pill height ~1.55× the English value, thinner outlines on small sizes.
- No capitals exist, so emphasis comes from colour, size or weight.
- Strip the danda (।) from captions.

## Fonts (OFL, from Google Fonts)
| Role | Latin | Devanagari |
|---|---|---|
| Body, captions | Inter / Nunito | Noto Sans Devanagari, Mukta, Hind |
| Display | Anton | Teko, Khand |
| Serif (maps, titles) | Libre Caslon | Tiro Devanagari Hindi, Noto Serif Devanagari |
| Handwriting, marker | Permanent Marker | Kalam |
| Ransom / poster | — | Rozha One, Yatra One |
| Rounded friendly | Fredoka | Baloo 2 |

Headless Chromium needs these fonts installed or loaded with `@font-face`; it has no Devanagari fallback.

## Numbers
- Indian grouping (`Intl.NumberFormat('en-IN')` or `'hi-IN'`): 1,50,000 not 150,000.
- Lakh and crore in both scripts; times of day and dates spelled for speech in `say`.

## Pace and voice gates
- English wpm targets and pitch gates don't transfer. Re-measure on Hindi reference videos; gate on seconds per line or syllables (aksharas) per second.
- Test how each TTS pauses at the danda and at commas.

## TTS options
- Your own voice (default).
- Indic Parler-TTS (AI4Bharat, local, free) and Sarvam (API; ask before spending).
- Kokoro has few Hindi voices; audition before use.
- ElevenLabs tags and CAPS emphasis do not carry over.

## Maps
- Hindi labels need a Hindi name source (world-atlas and Natural Earth are English). Keep labels out of baked map images so they can be swapped per language.
- Borders follow India's official depiction (`policy.md`).
