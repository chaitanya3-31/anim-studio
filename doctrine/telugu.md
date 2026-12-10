# Telugu (తెలుగు) rules

Added 2026-12-10, when Telugu became the third language for Andhra-set stories. No reviewed kit handles Telugu. These rules mirror `hindi.md`; where they don't say otherwise, `hindi.md` applies. Nothing here has been measured yet: re-check on the first Telugu build.

## Script
- Write `script.te.json` with the same line IDs and anchor names as the other languages. Never translate after timing.
- **Write the way people speak** (వ్యావహారిక తెలుగు), never bookish (గ్రాంథిక) forms: "వెళ్తాడు", not "వెళ్ళును". Keep it neutral enough to work across coastal Andhra, Rayalaseema and Telangana.
- Keep English words people really say (పోలీస్ స్టేషన్, రాకెట్, మ్యూజియం). Don't coin Sanskrit-heavy replacements.
- Telugu joins case markers and postpositions onto the word (ఇంట్లో, నదికి, సముద్రంలోకి), so the same story needs far fewer words than English or Hindi. Budget by syllables or seconds, not words: a 60 s story is roughly 115–160 Telugu words.
- Write joined (sandhi) forms the way they will be spoken ("వచ్చాడని", not "వచ్చాడు అని"), so the aligner hears the same words it reads.
- Write every number twice: `say` in Telugu words ("పద్దెనిమిది వందల యాభై రెండు", "రెండు వేల మంది"), `show` in digits with Indian grouping ("1852", "2,000", "₹20,000"). Use Western digits on screen, not Telugu numerals.
- Hedges carry over exactly: legend says → "అంటారు" / "కథనం ప్రకారం"; accounts say → "చెబుతారు"; reportedly → "వార్తల ప్రకారం". A hedge never becomes a fact in translation.

## Alignment
- Whisper: a multilingual model with `language="te"`. Expect weaker word times than Hindi, digits for spoken numbers and some romanised output.
- Normalise both sides: Unicode NFC, keep every combining mark (vowel signs, virama, anusvara "ం", visarga), drop punctuation. Never an `[a-z0-9]` filter.
- Loanwords are often written with a zero-width non-joiner (U+200C) before a suffix ("సబ్‌మెరైన్", "ఫుట్‌బాల్"). Whisper may drop it, so strip U+200C and U+200D from both sides before matching, the same way for the script and the transcript.
- An anchor is the whole inflected word as written in `say` ("సముద్రంలోకి", not "సముద్రం"). Anchor on content words that occur once in the line.

## Captions
- Pop captions carry **one** word, or two short ones. Telugu words are long; measure width in pixels and step the size down for a long word. Never split a word.
- Break, type and animate by **grapheme cluster** (`Intl.Segmenter`). A consonant with its ottu (subscript consonant) and vowel sign is one unit: "స్త్రీ" is a single cluster.
- Never letter-space Telugu.
- Telugu stacks marks above and below the line: line height 1.5–1.6×, and check that below-base ottulu are not clipped by the caption pill or the safe zone.
- No full stops on captions. No capitals exist, so emphasis comes from colour, size or weight.

## Fonts (Google Fonts; confirm each licence is OFL at download)
| Role | Telugu face |
|---|---|
| Body, captions | Noto Sans Telugu, Anek Telugu, Hind Guntur |
| Rounded friendly | Baloo Tammudu 2 |
| Display, titles | Ramabhadra, NTR |
| Serif | Noto Serif Telugu, Gurajada |
| Handwriting feel | Mandali, Mallanna |

Headless Chromium needs these installed or loaded with `@font-face`; it has no Telugu fallback.

## Pace and voice
- English and Hindi pace gates don't transfer. Measure Telugu reference videos and gate on syllables (aksharas) per second or seconds per line.
- Voice: your own voice (default). Indic Parler-TTS and Sarvam both list Telugu; audition before use, and Sarvam only with approval. Kokoro has no Telugu voice.

## Titles
Plain spoken Telugu, one place or person plus the surprise, the ending hidden. Avoid English-only titles; one English word people use is fine.
