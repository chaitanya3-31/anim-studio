# Pop-up Book Studio: a free Claude Code skill for paper pop-up book Shorts

Say **"make a pop-up book about the solar system"** (or any subject) and Claude makes one finished Short: a paper book lies on a wooden table, the cover opens, and 5 to 8 places fan open out of the spine as cut-paper layers, one with every page turn, the way a real pop-up book does.
- **Every spread is one place in 8 to 14 paper layers:** a sky card at the back, far hills, the landmark in 3 to 5 layers so it has real depth, then trees, animals and tiny people nearest the lens. Clouds sway on wires, a sun turns, water slides, flags flutter.
- **One checked fact per spread** on a hand-lettered paper tag ("all its walls: 21,196 km, more than halfway around the Earth"). Claude opens at least two sources for every fact and writes them into `sources.md`. What it can't verify stays out.
- **A paper plane** takes off from the cover, flies through every spread and lands on the back cover.
- **It opens like a real pop-up book:** every layer is a folded card glued across the spine. As a page comes over, the old scene folds into the spine and the new one opens sideways with the page, standing the moment the page lands.
- **Sound included:** a music-box tune, a paper swish on every page turn, a soft pop as each scene locks open. All of it is computed.
- **Checks before it's called done:** every frame is tested for black frames, frozen frames and one-frame flicker, both files are read back against the rendered frames, and the loudness is measured.

No photos, no stock art, no AI images or video, no downloaded music. Every frame is drawn in code and every sound is synthesized.

You get a 1080x1920 master for Shorts, Reels and TikTok (26 to 41 seconds), a 1008x1152 cut for X under 10 MB (rendered on its own, not cropped), a cover picture, a contact sheet of every spread and the list of sources.

**Examples:** `examples/` has the cover picture and the contact sheet of two books made with it: the 7 Wonders book that ships as the tested starter, and the skill's own test run from this README in an empty folder. Their `book.json`, art and sources are in `popup-book-studio/starter/` and `popup-book-studio/examples/`.

## What you need

A Claude subscription (Claude Code comes with Pro and Max). Nothing else: no other accounts, no API keys, no paid tools and no graphics card. Python 3.10 or newer must be on the computer (python.org).

The first time you use it, Claude Code installs these free tools into `~/.cache/popup-book-studio` (it needs the internet once):
- **a Python environment** with numpy, Pillow, imageio-ffmpeg (it brings its own ffmpeg) and Playwright: about 300 MB;
- **a browser to draw the frames in:** Google Chrome or Microsoft Edge if you have one (nothing more to download), or else Playwright's free Chromium, about 290 MB more.

three.js (the 3D library) ships inside the skill, about 2 MB, so there is no Node or npm to install. After setup everything runs offline on your computer.

While a film renders, its folder holds every frame as a picture: about 5 to 7 GB. Claude offers to delete them when you're happy with the film.

## Install

Copy the `popup-book-studio` folder into `~/.claude/skills/` (on Windows: `C:\Users\<you>\.claude\skills\`). That's all.

## Make a book

1. Make an empty folder and open Claude Code in it.
2. Say **"make a pop-up book about ..."**: a theme and its 5 to 8 places or things, or "you pick".
3. Claude asks at most two things (the spreads and a short cover title), runs the setup the first time, checks the facts and draws the book, one spread at a time.
4. It shows you a contact sheet (the cover and every spread) and the facts with their sources, and waits. Say go, or give notes.
5. It renders both cuts on your CPU (about 25 to 35 minutes on a 12-core desktop computer, an hour or more on a laptop; the rest of the computer stays usable but slow), makes the sound, encodes and runs the checks.
6. You get `out/<name>_9x16.mp4`, `out/<name>_x_7x8.mp4`, the cover pictures, `stills/contact_sheet_9x16.png`, `sources.md` and `check/report.md`.

A new book takes about 1.5 to 2.5 hours end to end, almost all of it Claude's work and the render. The test run (6 places) took 46 minutes from the first answer to the contact sheet and 31 minutes from the go to the finished checks.

**Posting:** upload the 9:16 file to Shorts, Reels and TikTok. On X, post the 7:8 file: it fills the picture-and-video tile and stays under X's size where videos still play sharp.

**Page direction:** pages turn from right to left, like a book in English. One setting (`"turn"` in `book.json`) mirrors the whole book; tell Claude "turn the pages the other way" if you want that.

**How the scenes open:** one more setting, `"wing"`, next to it. 38 (the default) opens each scene along the whole page turn. 64 makes it arrive folded almost shut and open late, like double doors. Tell Claude "make the scenes open like double doors" to try it.

## What's in it

- `popup-book-studio/SKILL.md`: the steps and rules Claude follows.
- `popup-book-studio/reference/look.md` and `reference/look/`: the look in words, with stills from the skill's own render.
- `popup-book-studio/reference/art_guide.md`: `book.json` and the paper drawing toolkit.
- `popup-book-studio/reference/gotchas.md`: what the test runs got wrong first (the page turn, the tag, show-through under a turning page) and how each is fixed.
- `popup-book-studio/scripts/`: `setup.py` (the free tools, once) and `new_book.py` (a new book folder).
- `popup-book-studio/engine/`: the table, the book, the page turns, the camera and the plane (`js/engine.js`), the paper toolkit (`js/paper.js`, `js/artkit.js`), tags and covers (`js/pages.js`), and the scripts `make.py` runs: `render.py`, `sound.py`, `encode.py`, `check.py`, `plan_check.py`, `sheet.py`.
- `popup-book-studio/starter/`: the tested 7 Wonders book (`book.json`, one art file per spread, `sources.md`).
- `popup-book-studio/examples/`: the test run's book, to copy from.

## License

MIT (see `LICENSE`). three.js is included unchanged under its own MIT licence. Playwright is Apache-2.0 and ffmpeg (via imageio-ffmpeg) is LGPL/GPL; both are downloaded by `setup.py`, not shipped here.
