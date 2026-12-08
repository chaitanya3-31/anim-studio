---
name: storyboard
description: Plan every shot against the timeline (shots.json) and render look stills for the user's Gate 2 approval. Use as step 5 of make-video.
---

# storyboard

Reads: `timeline.<lang>.json`, `script.<lang>.json`, the style card, `doctrine/camera.md`, `doctrine/captions.md`, `doctrine/defaults.md`.
Writes: `projects/<id>/shots.json` (schema `schemas/shots.schema.json`), `stills/`, `qa/sheets/storyboard.png`.

## Plan
1. One shot per visual idea; every shot and event starts at an anchor (`"L3:elephants+2"`), never at seconds.
2. Camera: the style card's block in `camera.md`. Meet the format's picture-change density (`defaults.md`).
3. For still-image styles, let one image become 2–4 framings (wide, mid, close), cut where captions change, with automatic focus points [Theo dark-story-reels `cmd_plan`, `saliency`].
4. List every asset each shot needs (maps, cut-outs, props, characters, labels per language).
5. Check density: count picture changes per minute and the longest stretch with nothing new; fix before rendering.

## Gate 2
Render a still from the middle of every shot (and frame 0) at full size, plus a contact sheet. Run the framing and safe-zone checks from `gates.md` on the stills. Show the sheet to the user. **Wait for approval.** Log it in `NOTES.md`.
