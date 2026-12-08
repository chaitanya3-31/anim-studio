# Style: <id>

Status: draft | approved (date)
Lanes: <maps | explainers | stories>

## Look in one line
<what a viewer would say it looks like>

## Rules (numbers, not adjectives)
- Palette: see `tokens.json`; rules for how many hues per frame, brightness, saturation.
- Shapes and line: <outline width as % of height, corner style, texture>
- Type: Latin + Devanagari faces (`tokens.json`), sizes per aspect.
- Camera: block from `doctrine/camera.md` + overrides.
- Motion: presets (pop, slap, boil, spring) + values.
- Captions: style from `doctrine/captions.md` + overrides.

## Bans
<looks this style never uses, including anything too close to an existing channel>

## Build
- Route: Remotion components in `engine/remotion/src/styles/<id>/`.
- Assets: <what Python tools pre-build: maps, cut-outs, textures, sfx>
- Vendor sources to port: <vendor paths>
- Aspect handling: <how 9:16 and 16:9 differ>
- Hindi: <anything specific>

## Measured from
<reference set and date, per `new-style`>
