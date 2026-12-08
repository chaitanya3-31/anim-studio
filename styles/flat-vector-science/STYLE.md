# Style: flat-vector-science

Status: draft. Palette and character design to be made ours with `new-style`.
Lanes: explainers.

## Look in one line
Bright flat-vector scenes with gradient backgrounds, friendly objects with faces, labelled parts, magnifier insets and bold tags.

## Rules
- Every frame is an SVG built from the frame number alone [Theo science-shorts `flat.js`].
- New place every 2–4 s, something new every 2 s, 19–30 picture changes a minute.
- Numbers land on screen ≤0.3 s after they are spoken and stay ≥1.2 s.
- Text rises through a clip on an ease-out, never fades in whole [Finn W02]; typed text 26–34 letters/s [W01].
- Camera: `doctrine/camera.md` → Explainers.
- Captions: pill, 2–3 words, or text on objects.

## Bans
Another channel's characters, mascots or exact palette; AI-generated characters (code-drawn or our own drawings only); static infographic strips.

## Build
- Route: Remotion React-SVG components in `engine/remotion/src/styles/flat-vector-science/`.
- Port from `vendor/theo/science-shorts-studio/`: `flat.js` primitives (to React SVG), the narrate → plan → check chain, the per-aspect native re-render (`FIT78` overrides → per-aspect layout), `import_voice.py`.
- Port from `vendor/theo/explainer-reel-studio/`: card types (chat, file tree, code, compare bars, checklist, split), stamps and wipes (GSAP timeline → Remotion `interpolate`), mouth track from phonemes for an optional presenter.
- Optional character rig from Finn X1 (`vendor/finn-prompts/workflows-full/X1-infographics-v2.md`): arm lengths as fractions of height, 13 poses by two-bone IK, breathing, seeded blinks.
- 16:9: re-lay out scenes; same components.
- Hindi: Mukta or Baloo 2 for UI text; pills sized ~1.55× taller.

## Measured from
Theo science-shorts style.md numbers. Re-measure before launch.
