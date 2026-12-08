# engine/remotion

The single renderer. Created on the Mac in the first build session (nothing is installed on Windows).

## Planned layout
Borrowed from Finn's story/engine split (`vendor/finn-studio/`):

```
engine/remotion/
├─ package.json            remotion, @remotion/cli, @remotion/three, @remotion/google-fonts,
│                          three, @react-three/fiber, react, react-dom (versions pinned on first install)
├─ remotion.config.ts      webpack alias @video -> src/videos/$VIDEO ; style switch at build time
├─ src/
│  ├─ index.ts / Root.tsx  one composition per aspect: Short (1080×1920), Long (1920×1080), Preview (50%)
│  ├─ core/                timeline loader, anchor → frame, seeded random, easing, springs, log-zoom
│  ├─ captions/            Caption components (none | pill | pop), grapheme-aware, per-aspect layout
│  ├─ styles/
│  │  ├─ map-collage/      map tiles, SVG borders/labels, ink strokes, tags, stamps, globe
│  │  ├─ flat-vector-science/  SVG primitives, cards, counters, presenter
│  │  └─ stickman-story/   r3f scene, cards, camera solver, ink/lens/grade passes
│  ├─ checks/              scene-based gates (framing, caption band) run before render
│  └─ videos/<id>/         per-video composition: reads projects/<id>/shots.json + timeline.<lang>.json
└─ public/                 symlink or copy of the project's audio and baked assets (git-ignored media)
```

## Rules
- Every frame is a pure function of `useCurrentFrame()`. Seeded randomness only (`random(seed)` from Remotion).
- Anchors resolve to frames at render time from `timeline.<lang>.json`; no hand-typed seconds.
- Aspect comes from the composition's width and height, never a constant.
- Fonts: Latin + Devanagari loaded through `@remotion/google-fonts` or local `@font-face` from `assets/fonts/`.

## First Mac session checklist
1. `npx create-video@latest` (blank template) inside `engine/remotion`, then pin versions.
2. Port `core/` first (timeline, anchors, seeded random) and a 5 s smoke test in both aspects with Hindi and English captions.
3. Then one style at a time, starting with the lane of the first video.
