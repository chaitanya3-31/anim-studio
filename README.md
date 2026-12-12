# anim-studio

A private studio repo: everything Claude Code needs to make animated videos end to end, YouTube Shorts and Reels (9:16) and long-form (16:9), for India and global audiences, in Hindi and English.

It holds the recipe, not the videos. Media files never go into git.

## How a video gets made

```
/make-video <channel> <format> <style> "<topic or 'pitch 3'>"
```

```
CHANNEL.md ─┐
FORMAT.md  ─┼─► brief ─► research ─► script ─[GATE 1]─► voice ─► align ─► timeline.json
STYLE.md   ─┤                                                                  │
TOPIC      ─┘                                                                  ▼
  package ◄─[GATE 3]─ QA ◄─ render ◄─ sound ◄─ BUILD ◄─[GATE 2]─ storyboard + look stills
```

| Step | Skill | Output (in `projects/<id>/`) | You |
|---|---|---|---|
| Brief | `make-video` | `brief.json` | — |
| Research | `research` | `sources.md` | — |
| Script | `script` | `script.json` (+ one per language) | **Gate 1: approve the script** |
| Voice | `voice` | `audio/voice.wav` | Record it, or approve a TTS take |
| Align | `align` | `timeline.json` | — |
| Storyboard | `storyboard` | `shots.json`, look stills | **Gate 2: approve the look** |
| Build + render | `build` | `out/*.mp4` | — |
| Sound | `sound` | `audio/mix.wav` | — |
| QA | `qa` | `qa/report.md` | Listen once |
| Package | `package` | `package.json`, captions | **Gate 3: approve the final cut** |

Only the Build step depends on the style. Everything else is shared.

## Layout

```
anim-studio/
├─ CLAUDE.md            house rules Claude follows in every session
├─ .claude/skills/      one skill per pipeline step, plus make-video and new-style
├─ .claude/agents/      critic (blind rater) and fact-checker
├─ doctrine/            the rules: defaults, timing, captions, camera, audio, gates, Hindi, policy, render
├─ channels/            one card per channel: audience, language, voice, tone
├─ formats/             one card per format: length, pace, beat template
├─ styles/              one card per look: palette, fonts, motion, how to build it
├─ schemas/             JSON hand-off files between steps
├─ engine/              remotion/ (created on the Mac) and tools/ (Python helpers)
├─ vendor/              code reused from creator kits, read-only, with SOURCES.md
├─ scripts/             setup-mac.sh, doctor.sh, Brewfile
├─ projects/            one folder per video (text committed, media ignored)
└─ docs/                kit review, decisions log, niche notes
```

## Pilot lanes

| Lane | Style | Starting base (see `docs/kit-review.md`) |
|---|---|---|
| Maps | `map-collage` | Bruce's map-collage kit, Theo's globe, Finn's W03 map grammar |
| Explainers | `flat-vector-science` | Theo's science-shorts and explainer-reel kits, ported to Remotion |
| Stories | `stickman-story` | Finn's Remotion engine, Caesar's method and motion gate, Theo's story-video caption rules |

Phase 2 ideas: case-file noir, kinetic data (business stories), wordless parables, folk-art tales, Blender 3D cutaways.

## Status

- **Windows (now):** planning and text only. Nothing is installed or rendered here.
- **Mac (later):** clone, run `scripts/setup-mac.sh`, then `scripts/doctor.sh`. The Remotion project in `engine/remotion/` is created in the first build session on the Mac. To make the Andhra stories, follow `docs/mac-start.md`.

## Licences

Kit code in `vendor/` keeps its own licence; see `vendor/SOURCES.md`. Keep this repo private.
