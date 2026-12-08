# Perfect Loop: a free Claude Code skill for 7-second looping Shorts

Say **"make me a perfect loop"** and Claude makes a 7-second vertical Short where the last frame flows straight into the first, so it replays forever and people watch it 3-4 times before they notice:
- **one cute character, one action that undoes itself:** a blob drinks a potion, turns green, gets bonked and pops back; a cactus blooms, sneezes its petals off and they float home. Give your own story in one line or let Claude pick;
- **chunky, toy-like shapes with soft shadows,** a big character in the middle of the frame, colour changes that stay clean;
- **sound included:** a tick, a pop on the big moment and a whoosh on the reset, all synthesized and silent at both ends so the sound loops too;
- **a seam check that proves it:** Claude renders the loop 3 times end to end, measures the pixel jump at every join and fixes the animation until the join is no bigger than an ordinary frame step.

No footage, no stock art, no AI images or video, no downloaded music. Every frame is drawn in code and every sound is synthesized.

You get a 1080x1920 master for Shorts, Reels and TikTok (exactly 7.00 s, the apps loop it for you), a 21-second 3x loop, a 1008x1152 cut for X under 10 MB, a cover and the seam report.

**Examples:** `examples/blob_cover_9x16.jpg` (the potion blob), `examples/cactus_cover_9x16.jpg` (the sneezing cactus) and `examples/snail_cover_9x16.jpg` (the snail that sneezes its shell off, the skill's test run from this README in an empty folder; its seam check passed first time). Their drawing code, beats, sound cues and seam reports are in `perfect-loop/examples/`.

## What you need

A Claude subscription (Claude Code comes with Pro and Max). Nothing else: no other accounts, no API keys, no paid tools and no graphics card.

The first time you use it, Claude Code installs these free tools:
- **a Python environment** in `~/.cache/perfect-loop` with numpy, Pillow, imageio-ffmpeg (ffmpeg) and Playwright;
- **a browser to draw the frames in:** Google Chrome or Microsoft Edge if you have one, or else Playwright's free Chromium.

That's about 100-150 MB (plus about 150 MB more if it has to download Chromium), and it needs the internet once. After setup everything runs offline on your computer. Python 3.10 or newer must be on the computer (python.org).

## Install

Copy the `perfect-loop` folder into `~/.claude/skills/` (on Windows: `C:\Users\<you>\.claude\skills\`). That's all.

## Make a loop

1. Make an empty folder and open Claude Code in it.
2. Say **"make me a perfect loop"**, with a story if you have one ("a toaster pops toast that flips and lands back in the slot"), or "you pick".
3. Claude runs the setup the first time, starts the loop from the tested template and writes the beats: what happens, the big moment around 3.5 s, and a reset that lands exactly at 7.0 s.
4. Claude draws it as one function of time, renders the 210 frames in headless Chrome (about 20-60 seconds), looks at the key frames like a viewer and fixes what doesn't read.
5. It runs the seam check and keeps fixing until it passes.
6. You get `out/loop.mp4`, `out/loop3.mp4`, `out/loop_x_7x8.mp4`, `out/cover.jpg` and `check/report.md`.

A new loop takes about 20-40 minutes end to end, almost all of it Claude's work.

**Posting:** upload `loop.mp4` to Shorts, Reels and TikTok (they replay it themselves). On X, post `loop_x_7x8.mp4`: it plays the loop 3 times and is cropped to fit X's picture-and-video tile.

## What's in it

- `perfect-loop/SKILL.md`: the steps and rules Claude follows.
- `perfect-loop/reference/rules.md`: the story shape, the look, the loop-safe animation tools, and what the two test runs taught.
- `perfect-loop/template/loop.html`: the starter, the tested blob loop, with its helpers (keyframe tracks, events that wrap across the seam, damped kicks, seeded randomness, HSL colour blending).
- `perfect-loop/scripts/`:
  - `setup.py`: the free tools, once;
  - `new_loop.py`: a new loop folder from the template;
  - `make.py`: renders the frames, synthesizes the sound and encodes every cut;
  - `seam_check.py`: the purity test, the seam test and the joins in the 3x loop.
- `perfect-loop/examples/`: the blob, the cactus and the snail, each with its `loop.html`, `loop.json` and seam report.

## License

MIT (see `LICENSE`). Playwright is Apache-2.0 and ffmpeg (via imageio-ffmpeg) is LGPL/GPL; both are downloaded by `setup.py`, not shipped here.
