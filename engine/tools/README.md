# engine/tools

Python helpers run from the repo's `.venv` (created by `scripts/setup-mac.sh`). Each tool reads and writes files inside `projects/<id>/`. To be built on the Mac; the sources to port are listed per tool.

| Tool | Does | Input → output | Port from |
|---|---|---|---|
| `tighten_voice.py` | Trim real silence only | `voice.wav` → `voice.wav` | `vendor/caesar/tools/tighten_voice.py` (as-is) |
| `voice_gate.py` | Pace, gaps, pitch range, breaths, whisper detection | `voice.wav` + timeline → `voice.json` | Finn W05 gate (`doctrine/audio.md`) |
| `align.py` | Whisper (mlx-whisper) → match to script → anchors | script + voice → `timeline.<lang>.json` | Theo `import_voice.py` + `voice.py`, Caesar `timing.py` fallback, Finn `tools/timeline.py`; Unicode-aware normaliser (`doctrine/hindi.md`) |
| `captions.py` | Chunk `show` text by meaning (it matches `say` word for word, numbers aside: `scripts/check_scripts.py`); SRT export. `card` text is not a caption | script + timeline → `captions.json`, `.srt` | Theo story-video `chunkCaptions`, dark-story `chunks_of`; Hindi postposition rule |
| `plan_check.py` | Fact gate and density checks on the plan | script + `sources.md` + `shots.json` → report | Theo popup-book `plan_check.py`, science `plan.py` |
| `stills.py` | Pick and render look stills; contact sheets | `shots.json` → `stills/`, `qa/sheets/` | Theo `rate_prep.py`, Finn `sheet.py`, Bruce `sheet.py` |
| `mix.py` | Cue sound effects, music bed, ducking, gate, loudnorm | cues + voice → `mix.wav` | Bruce `render.py` audio, Theo `sound.py` generators, Finn X1 mix gate |
| `check.py` | Render checks on the decoded MP4 | `out/*.mp4` → `qa/report.md` | Theo `check.py` (science, explainer, stickman), Caesar `finish.sh` |
| `qa_motion.py` | Optical-flow motion gate | `out/*.mp4` → metrics | `vendor/caesar/tools/study/qa_motion.py` + `motion.py` (parameterise fps, aspect, caption band) |
| `safe_zones.py` | Platform UI overlap check | frames → report | Theo history-i-guess `render.py zones` |
| `map_bake.py` | Engraved map tiles, `map.json`, India-POV borders | Natural Earth → `assets/` | `vendor/map-collage/scripts/atlas.py` |
| `cutouts.py` | Halftone paper cut-outs at final size | images → PNGs | `vendor/map-collage/scripts/lib.py` (`cutout`, `halftone`) |
| `sfx_gen.py` | Licence-free effects and music beds in numpy | params → WAVs | Theo history/science `sound.py`, Bruce `render.py` |

Dependencies: `engine/tools/requirements.txt`.
