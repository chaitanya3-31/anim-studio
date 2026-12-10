# Kit review: combined findings

> Copied from `SM/inbox/REVIEW.md`. Paths like `kits/...` refer to the downloads in `SM/inbox/`; the code we reuse now lives in `vendor/` (see `vendor/SOURCES.md`).

Written 2026-12-08 from read-only reviews of everything in `inbox/` (nothing was installed or run).
Covers Finn (skill file, 13 full prompts, Remotion code), Trey and Bruce (map kits), Theo (12 kits) and Caesar (Ricks Clips style kit).
Not yet reviewed: Theo's 5 prompt-only skills saved on 2026-12-08 (`kits/theo/*.md`).

## 1. The verdict in five lines
1. Every serious kit uses the same backbone as our plan: approved script → voice → Whisper word times matched back to the script → every visual keyed to a spoken word → frames computed from time alone → contact sheets and checks → −14 LUFS. The plan stands.
2. Only Finn's engine is Remotion. Theo and Caesar drive headless Chrome (canvas, SVG, three.js) or Blender. Remotion is the same idea (Chrome screenshots a time-pure page), so their pages port well.
3. **No kit handles Hindi.** Every word matcher strips everything except a–z and 0–9, every Whisper model is English-only, and no shipped font has Devanagari. This is ours to build.
4. **Almost nothing does 16:9.** All Theo kits and Caesar's renderer are hard-coded to 1080×1920. Only Bruce's map kit (landscape only) and Caesar's Blender path do 16:9. Science Shorts Studio's "re-render natively per aspect" method is the pattern to copy.
5. The biggest wins are not looks but **checks**: Finn's scene gates, Caesar's optical-flow motion gate, Theo's number-sync, caption and fact gates, and Theo's blind rater.

## 2. What to take from each kit

### Finn
- **Prompts (`workflows-full/`)**: the per-lane numbers in section 4 come mostly from these. X1 is the long-form version of W01 (10-min chapters, full character rig, measured mix gate). W03 is the Maps reference. W05 has the voice-quality gate. W09 has the series format.
- **Studio method (F01–F08)**: measure references, gates must be zero before render, measured camera grammar.
- **Code (K01–K58)**: base engine for the Stories lane (Remotion + react-three-fiber, story/engine split, camera solver, gates). Needs: filename tokens fixed, aspect made a parameter, real voice and Whisper wired in.
- **Skip**: W04/W06/W07/W08 as styles (copy Minecraft/Roblox), the 4K Cycles budget, the character library.

### Trey and Bruce (map collage)
- **Bruce's kit is the Maps starter**: makes 16:9 English map stories now. Fix first: video length from the audio, Whisper word times, `PYTHONHASHSEED`, halftone after resize.
- Later: Python bakes map tiles and cut-outs; Remotion does camera, borders, labels (per language) and ink.
- India: use India point-of-view border data.

### Theo (12 kits, all MIT)
| Kit | Lane | Take | Skip |
|---|---|---|---|
| science-shorts-studio | Explainers | The whole narrate → plan → check chain; `import_voice.py` (accepts outside word times); `flat.js` SVG primitives; per-aspect native re-render; style numbers | Pillow caption burn-in |
| explainer-reel-studio | Explainers | Easiest Remotion port (DOM/SVG + GSAP); number-lands-when-spoken gate; mouth track from phonemes; blind 8-row rater; AAC fix | Mixkit downloads; Kokoro-only check |
| history-i-guess | Maps | `globe.js` (three.js globe, lat/lon fly-to, arcs, labels); `textures.py` (NASA maps, regional patches, no political borders); safe-zone checker; numpy sound library | The "i guess" format identity |
| moment-reel | Explainers, Stories | The renderer contract (plan.json in, frames out); `import_voice.py`; `say`/`show` lines; tile-level QA sheets | −11 LUFS master; no cricket yet |
| dark-story-reels | All lanes | Still-image cut planner (one image → 2–4 framings), saliency focus points, face-keeping crops, DP caption chunker, code-made music | Horror format |
| story-video-studio | Stories | Caption chunker with a render gate on function words; `text`/`say` split; caption-within-120 ms-of-voice check; physics recorded once then replayed; 120-point rater | Mixkit scraping with a fake user agent; engagement-bait end card; Windows-only GPU flag |
| stickman-advanced | Stories | Measured camera constants in `kit/studio.py`; colour grade in `finish.py`; `check.py`; rater | Blender sets (1–3 h per Short on the Mac); Europe-only art pack |
| whatif-3d-studio | Explainers | Problem→fix script pattern; calibrated rater method; code-made SFX and music | Blender; its unpack snippet is a SyntaxError as shipped |
| riddle-studio | Stories | Proof-first riddles (a model must prove exactly one answer); Vikram–Betaal would suit it | Duplicate pipeline code |
| popup-book-studio | — | `plan_check.py` fact gate (every on-screen number must be in that section's sources, from 2+ sites) | Engine (no voice; 25–60 min renders) |
| perfect-loop | — | Purity test (same frame twice must be pixel-identical) as a determinism gate; loop-safe helpers | Format |
| stickman-whatif-studio | — | — | Superseded by stickman-advanced |
| ai-history-shorts (added 2026-12-10) | Stories (history) | The 3 story checks (true, little-known, one impossible-sounding moment); 9 format rules (second-0 drop-in, curiosity beat at 15–18 s, name held to about a third, hard stop within 1 s, 220–250 words for 75–105 s); script prompt; `# \| line \| frame \| motion` shot table at one row per 2–3 s; 2 character sheets before any frame for consistency; "They say" on debated lines | ChatCut Desktop and its auto-install (paid, about $13 per Short); narrator at 1.08× (we never time-stretch); British narrator default; its yellow caption look |

### Caesar (Ricks Clips style kit, MIT)
- **Take**:
  - `tools/tighten_voice.py` as-is (trims silence only).
  - `tools/study/motion.py` + `qa_motion.py`: optical-flow gate on the rendered video (dead frames, moving area, composition changes, cuts). Make fps, aspect and caption band parameters; recalibrate thresholds.
  - `timing.py` fallback aligner; `captions.py` structure (pop-in, gap bridging).
  - `motion.js` easings, spline, push-in, kicks, blinks → TypeScript.
  - kit-reports for a Remotion stack: `ink.ts` outline pass, single-pass lens blur, grade presets, motion numbers.
  - Method docs: hook formulas, triple hook, story skeleton, "every clause actable", title test, 7 motion layers, audio targets.
- **Skip**: `rick.js` characters and sheets, white-face/Lilita One look, `tts.py` (ElevenLabs), money/gambling topics.
- **Never commit**: the 55 reference JPGs, `scripts.txt` and other third-party transcripts.
- **Fix before use**: its render servers listen on all network interfaces and don't check paths (bind to 127.0.0.1).

## 3. Which base for which lane
| Lane | Start from | Add |
|---|---|---|
| Maps | Bruce's collage kit (16:9 English now) | Theo's globe for establishing dives; Finn W03 map grammar; India-POV borders; later port to Remotion for 9:16 and Hindi |
| Explainers | Port Theo's science-shorts + explainer-reel pages into Remotion | Finn W01 (Shorts) and X1 (long-form) beat maps; Theo number-sync and fact gates |
| Stories | Finn's Remotion engine | Caesar's method, motion gate and ink/lens-blur recipes; Theo story-video caption gate; dark-story cut planner; Finn W05 voice gate, W09 series format |

## 4. Starting defaults (from the prompts and kits; re-measure on your own references)
| | Maps | Explainers | Stories |
|---|---|---|---|
| Length | 30–45 s Short (W03) | 55–65 s Short (W01); ~10 min long-form (X1) | 55–75 s Short (W05); 60–90 s series (W09) |
| English pace | ~175 wpm (W03) | ~190 wpm Shorts (W01); 165–180 long-form (W02, X1) | 3.5–4.5 words/s while talking (W05) |
| Picture change | One continuous camera, something new each sentence (W03) | New place every 2–4 s, something new every 2 s, no still over 1 s (W01, X1); 19–30 picture changes/min (Theo science) | New composition every ≤2.2 s, camera moving ≥83% of frames, ≤2 hard cuts (Caesar); ≤6 cuts (W05) |
| Text | Labels on the map, no word captions (W03) | Text on objects, typed ~28 letters/s (X1) | 1–2 words, 0.1 s early, quick pop (W05, Caesar) |
| Camera | Log-space zoom, quartic ease, ~1.3 s pull-outs, ±2 px drift (W03) | 2–4% push every shot (X1) | Hold + slow push, smootherstep travels (W05, Caesar) |

**All lanes**
- Voice at least 15 dB over everything else, measured (X1, W05, W07, Caesar ~18–20 dB bed). Ducking 30 ms attack, 0.3 s hold, 0.45 s release (X1).
- Two-pass loudnorm to −14 LUFS, true peak −1 to −1.5 dB. (Kits vary from −11 to −16; pick −14.)
- Never time-stretch the voice; shorten the script instead (W05, X1, Caesar). Trim real silence only.
- Whisper without the script as a prompt, then match words back with difflib (W05).
- 30 fps; motion blur only on fast moves.
- Every on-screen number appears within 0.3 s after it's spoken and stays ≥1.2 s (Theo explainer).
- Caption chunks never end on a function word; every caption has voice under it within 120 ms (Theo story-video, W09).

**Kit disagreements and the pick**
- Music under voice: 7 dB (W02), 10–15 (F02), 12–14 (W09), 18–20 (Caesar, W05). Pick: start ~18 dB under and gate on voice ≥15 dB over background.
- Loudness: −11 (moment-reel), −12 (science), −14 (most), −16 (Caesar doc 04). Pick −14.
- Speeding up the voice: X2/X4 use atempo 1.14–1.15; W05, X1 and Caesar ban it. Pick: ban it.

## 5. Hindi: what breaks everywhere, and the fix
- **Word matching**: replace every `[^a-z0-9]` normaliser with Unicode-aware matching (NFC, keep combining marks; Python `regex` `\p{M}`, or `Intl.Segmenter` in JS).
- **Whisper**: multilingual model with `language="hi"`; expect looser timing, digits for spoken numbers, occasional Urdu-script output. Normalise both sides before aligning.
- **Cues**: "nth occurrence" fails on है, के, में, और. Anchor on content words or line + word index. Hindi puts the verb last, so keep one cue file per language sharing line IDs.
- **Captions**: postpositions (का, की, के, में, से, को, ने, है) attach to the *previous* word; never start a chunk with one. Measure width in pixels. No letter-spacing. Type and animate by grapheme cluster, never by code point. Strip the danda (।) from captions.
- **Fonts**: none shipped has Devanagari. Candidates (OFL): Noto Sans/Serif Devanagari, Mukta, Hind, Baloo 2, Tiro Devanagari Hindi, Kalam (handwriting), Teko/Khand (display), Rozha One/Yatra One.
- **Numbers**: write every number twice (spoken form, caption form); Indian digit grouping (lakh, crore).
- **Pace gates**: English wpm and pitch gates don't transfer. Re-measure on Hindi references; gate on seconds per line or syllables per second.
- **TTS**: ElevenLabs tags and Kokoro English voices don't carry over. Test Indic Parler-TTS, Sarvam and your own voice; test how each pauses at the danda.

## 6. Watch-outs
- **Licences**: Theo and Caesar kits are MIT. Finn, Trey and Bruce ship no licence (user decision: use with source notes, repo private). mcp-for-blender is GPL-3.0. Caesar's reference frames and transcripts are third-party copyright. Mixkit's licence forbids redistributing its files.
- **Paid**: ElevenLabs (Caesar `tts.py`, W08 required, others optional). Image-model prompts (W01, X1, X2, X4) — ChatGPT Plus can make these images at no extra cost, by hand.
- **Unofficial services**: edge-tts (Microsoft's online voice) in whatif-3d; Mixkit "preview" scraping with a fake user agent in story-video.
- **Format identity**: take method, not look or series identity (Ricks Clips, Kurzgesagt, "history, i guess", Minecraft/Roblox). This also matters for YouTube's inauthentic-content policy.
- **Speed**: Theo's Blender kits are 1–3 h per Short on a 16 GB Mac; canvas/SVG kits take minutes; Caesar's three.js ~1 s/frame on a GPU.

## 7. Changes to the anim-studio plan
1. `vendor/` holds each kit's code in its own folder with a SOURCES note: finn-studio, map-collage (Bruce), theo/*, caesar (minus third-party references).
2. One contract file per video: lines with `say` and `show`, cues as word anchors, line IDs shared across languages.
3. Alignment tool: Unicode-aware, multilingual Whisper (mlx-whisper on the Mac), no script prompt, difflib match, plus an import path for outside word times.
4. Voice prep: silence-only trimming, no time-stretch, a voice-quality gate recalibrated for Hindi.
5. Gates before render: Finn's scene gates, Caesar's motion gate, Theo's `check.py` metrics, safe zones, number sync, caption chunk rules, fact gate, purity test. Then a blind rater and a human listen.
6. Sound: Theo's numpy SFX and music generators plus a local CC0 library; measured mix gate.
7. `doctrine/defaults.md` holds section 4's table; `doctrine/hindi.md` holds section 5.
8. `.gitignore`: reference frames, transcripts, Mixkit files, all media.
