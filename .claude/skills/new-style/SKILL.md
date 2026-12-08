---
name: new-style
description: Create a new style card (STYLE.md + tokens.json) from reference videos or images by measuring them, then one look frame for approval. Use when the user wants a new look or to re-tune an existing one.
---

# new-style

Writes: `styles/<name>/STYLE.md`, `styles/<name>/tokens.json` (copy from `styles/_template/`).

## Method: measure, compare, prompt [Finn F01, F08]
1. Get references from the user (videos or images they have the right to study). Never commit them.
2. Measure, don't describe: shot lengths, cuts per minute, share of frames with camera motion, push vs pull, picture changes per minute, caption size and position, palette (dominant colours, brightness, saturation), line weight, text sizes, mix levels. Use contact sheets every 0.5 s.
3. Write numbers into `STYLE.md` and `tokens.json`. Pick the nearest camera block in `doctrine/camera.md` and override values.
4. **Make it ours**: change palette, shapes, type and character design until it is clearly not a copy of any one channel (`doctrine/policy.md`).
5. Build one look frame and compare it side by side with a reference, using the same measurements. Prompt fixes with numbers ("shadow area is 8%, target 20%"), never "what's missing?".
6. User approves the look frame.

Fix order when a frame looks wrong: composition → light → materials → atmosphere → finish [Finn G11].
