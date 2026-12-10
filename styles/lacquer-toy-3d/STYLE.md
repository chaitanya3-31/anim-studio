# Style: lacquer-toy-3d

Status: draft (2026-12-10). Needs a look frame approved through `new-style` before the first build.
Lanes: stories (also explainers).

## Look in one line
Andhra stories played out by glossy, lathe-turned wooden toys on a tabletop diorama, filmed by a camera that never stops moving.

Inspired by Andhra's lathe-turned lacquer-toy craft (rounded turned shapes, natural-dye colours, glossy lac finish). Every character and prop is our own design. We never copy a named artisan's pieces or call our renders "Etikoppaka toys" (that name is a GI tag for real toys).

## Why this style fits Blender + Claude
- Every character is built from primitives in Python: a turned body (a lathe profile with a Screw modifier or a revolved curve), a sphere head and painted face decals. Claude can build and pose them through Blender MCP without rigging.
- Toys move the way toys are moved by a hand: hop, slide, tilt, spin, bob. That sidesteps the "stiff walk" problem in Finn's kit (G01, mistakes table) and the "never hand-model a realistic animal or person" rule, because nothing here pretends to be realistic.
- Animals (bullocks, cows, an elephant) are turned toys too, the same family as the craft's traditional bullock carts.

## Rules (numbers, not adjectives)
- **Palette:** natural-dye family. Lac red #B3261E, turmeric yellow #E8A317, indigo #2E3A87, leaf green #3F7D3A, ivory #F2E6CF, wood #C89B6D, ink #1B1B1F. At most 4 hues plus wood and ivory per frame.
- **Materials:** Principled BSDF, roughness 0.18–0.28, clearcoat 0.6–0.8 (the lacquer shine), soft bevels on every edge. Visible wood grain only on unpainted wood.
- **Faces:** painted decals: two dot eyes, a short brow line and a mouth line. Expressions swap the decal 2 frames before the word. Blinks are 4 frames every 0.5–2.3 s (`doctrine/camera.md`).
- **Sets:** tabletop dioramas on a wooden board, with painted card backdrops and turned trees, houses and boats. Water is glossy lacquered blue with turned ripple rings. No photo textures.
- **Light:** warm key (3200–3800 K) at 35–45°, cool rim, low fill. Soft haze for depth. Eevee with soft shadows and bloom kept small.
- **Lens:** a miniature feel: 35–50 mm, depth of field f/2.8–4 focused on the speaking toy, so the toy-table scale reads.
- **Camera:** the Stories block in `doctrine/camera.md`: moving ≥83% of frames, a new composition every ≤2.2 s, arrivals in 0.3–0.6 s, macro → wide → face.
- **Motion presets:** hop (12 frames, 8% squash on landing), slide (ease-in-out, 0.4–0.8 s), tilt-talk (±4° rock on stressed words), spin-in (180° over 10 frames on arrival).
- **Captions:** pop, 1–2 words (`doctrine/captions.md`). Ivory text with an ink outline, Baloo 2 for Hindi. Composited in Remotion, never rendered in Blender.
- **In-world text:** signs, letters and price boards are painted toy signs. An invented document carries a small "illustrative" tag (`doctrine/policy.md`).

## Bans
- Realistic humans or animals, game looks (Minecraft, Roblox), other channels' characters.
- Real people's likenesses: a real person is a generic toy with a name tag.
- Any map showing India other than with its official borders. Prefer routes on a plain ocean or globe without border lines.
- Fluid simulations and cloth simulations (too slow for a 16 GB Mac). Fake them with animated meshes and shaders.

## Build
- **Route:** Blender (via the Blender MCP add-on, used as a tool only, GPL-3.0) renders each shot as a PNG sequence, 1080×1920, 30 fps, Eevee, at the length the timeline gives. Remotion assembles the shots, captions, sound and mix.
- **Reuse:** a `toys.blend` library of turned characters and props, one per video series, appended into each shot file.
- **Vendor guidance:** Finn's playbook `vendor/finn-prompts/finn-x-blender-mcp.md` (§ G01 build manual, § G10 technique, § G11 triage, the house rules and mistakes table; override his 4K Cycles budget with `doctrine/render.md`). Theo's `vendor/theo/stickman-advanced/` for camera constants and grade.
- **Render budget:** one test still per shot first. A 60 s Short is about 1,800 frames: aim for under 3 s per frame (about 90 min in total) on the Mac. Quarter-resolution previews before the full render.
- **16:9:** re-block each shot for landscape; don't crop.
- **Hindi:** same renders, new captions and voice.

## Measured from
Not yet measured. Pick 2–3 reference films of lathe-turned or wooden toy animation and run `new-style`.
