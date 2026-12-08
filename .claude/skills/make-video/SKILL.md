---
name: make-video
description: Make one animated video end to end from a channel card, a format card, a style card and a topic. Use when the user asks to make, start or continue a video, or types /make-video.
---

# make-video

Usage: `/make-video <channel> <format> <style> "<topic>"`. The topic can be "pitch 3".

## 1. Set up
1. Read `CLAUDE.md`, the three cards (`channels/<channel>/CHANNEL.md`, `formats/<format>/FORMAT.md`, `styles/<style>/STYLE.md`) and `doctrine/defaults.md`.
2. If an argument is missing, list the available cards and ask.
3. Create `projects/<YYYY-MM-DD>-<slug>/` with `brief.json` (schema `schemas/brief.schema.json`) and `NOTES.md`.
4. Fill the brief from the cards:
```
<channel>     audience, languages, voice, tone, bans </channel>
<format>      length, pace, beat template, hook rule, captions, aspect(s) </format>
<style>       palette, fonts, camera block, motion preset, bans, build route </style>
<topic>       … or "pitch 3" </topic>
<gates>       1 script · 2 look stills · 3 final </gates>
<done>        MP4s render · every gate passes with numbers · package written · NOTES.md updated </done>
<permissions> free: drafts, QA, camera, timing · ask: story beats, length, paid APIs, downloads </permissions>
```

## 2. Run the steps in order
Each step is its own skill. Before each, re-read its SKILL.md and the doctrine files it names.

| # | Skill | Stops for the user? |
|---|---|---|
| 1 | `research` | Only for "pitch 3": user picks a pitch |
| 2 | `script` | **Gate 1** |
| 3 | `voice` | User records, or approves a TTS take |
| 4 | `align` | No (fails loudly on unheard anchors) |
| 5 | `storyboard` | **Gate 2** (look stills) |
| 6 | `build` | No |
| 7 | `sound` | No |
| 8 | `qa` | Human listen |
| 9 | `package` | **Gate 3** |

## 3. Rules while running
- Log each step's result and every gate decision in `NOTES.md` with the date.
- A failed check stops the run; fix it and re-run that step. Never waive a gate without the user's OK.
- For a second language, run `script` → `voice` → `align` again for that language; reuse `shots.json`.
- Resume an existing project by reading its `NOTES.md` first.
