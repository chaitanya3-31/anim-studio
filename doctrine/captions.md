# Captions and on-screen text

## Which caption style
The format card picks one:
- **none**: Maps (labels live on the map) [Finn W03].
- **pill**: 2–3-word chunks in a rounded box, Explainer Shorts [Finn X2].
- **pop**: 1–2 words, Stories [Finn W05, Caesar].
- **long-form**: burned-in captions off; ship an SRT per language instead.

## Rules for every style
- Caption text comes from `show`, never from the Whisper transcript.
- `show` is the spoken words of `say` and nothing else, except that a spoken number may be written in digits (with its unit or currency sign). Captions are timed word by word against the voice, so a word on screen that isn't spoken has no time to land on. Extra on-screen information (an exact date, a precise figure, a label, a quote's attribution) goes in the line's optional `card` field and is shown as a card or label, not as a caption. `python scripts/check_scripts.py` enforces this.
- Chunk by meaning: a chunk never ends on a function word (EN: the, a, of, to, and, in…) [Theo story-video]. Hindi: a chunk never starts with a postposition (`hindi.md`).
- Every chunk has voice under it within 120 ms of appearing [Theo story-video, W09].
- Appear 0.1 s before the first word; leave at the next chunk or 0.6 s after the last word.
- Pop-in: scale 108% → 100% over ~0.09 s [W05].
- Bridge gaps under 0.4 s so captions don't flicker off and on [Caesar].
- No full stops on captions.
- Width measured in pixels; never wider than the safe area.

## Position
- 9:16: centre at ~70% of frame height [Finn F02], inside the safe zone (`gates.md`).
- On close-ups, eyes and mouth must not sit in the caption band [Finn gates: CAPT].

## Numbers on screen
- Appear ≤0.3 s after spoken (up to 0.8 s early is fine), stay ≥1.2 s [Theo explainer].
- Indian digit grouping for Indian audiences (`hindi.md`).

## Fonts
Per style card. Both a Latin and a Devanagari face are always named (`hindi.md`).
