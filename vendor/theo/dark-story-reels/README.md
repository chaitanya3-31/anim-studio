# Dark Story Reels: a free Claude Code skill for creepy "He did X" story videos

Say **"make a dark story reel about a man who ..."** (or "you pick") and Claude makes a 60-80 second vertical video in one of the fastest-growing short formats: a calm narrator tells a strange, made-up story about one man and one obsession that gets worse and worse, over greyscale sketch drawings that change every second, with word-by-word captions and a quiet dark sound bed.

- **The story:** an original, fictional script by fixed rules: the shocking act in the first sentence, 4-6 escalation steps, short quoted lines, specific numbers, and a grim twist in the last sentence. About 200 words a minute, 210-260 words.
- **The pictures:** Claude draws every frame itself as SVG sketches (loose ink lines, construction strokes, flat greys, exaggerated horror faces, one accent colour). Each drawing becomes 2-3 cuts (push-ins, reframes, pans), so there's a new picture every 0.7-1 s, with grey goo dripping from the top edge.
- **Or your own images:** ask for route (b) and Claude writes one full image prompt per shot (style block, character sheet, shot) for any image tool you already have; drop the pictures in a folder and it builds the video from them.
- **The voice:** a free voice that runs on your computer, with quoted lines in a second voice and captions timed to every word.
- **The sound:** a dark bed, a heartbeat, low hits on the turns and effects on words (taps on glass, a scrape), all made in code.

You get a 1080x1920 master for Reels, Shorts and TikTok and a 1008x1152 cut for X under 10 MB, plus contact sheets and a check report.

**Example:** the 63 s reel on the page you downloaded this from (left out of this zip to keep it small), "He Practiced Smiling In The Mirror Every Morning 🪞", drawn and built entirely by the skill with the free route. Its story and drawings are in `dark-story-reels/examples/smile/`.

## What you need

A Claude subscription (Claude Code comes with Pro and Max). Nothing else: no other accounts, no API keys, no paid tools and no graphics card.

Claude Code installs these free tools once per computer, into `~/.cache/dark-story-reels` (about 900 MB):
- a Python environment with numpy, Pillow, imageio-ffmpeg (ffmpeg), kokoro-onnx, faster-whisper and websockets;
- the Kokoro-82M voice (Apache-2.0) and the faster-whisper base.en timing model (MIT);
- the caption fonts Open Sans and EB Garamond (SIL Open Font License);
- a browser to turn the drawings into pictures: Google Chrome or Microsoft Edge if you have one, or Playwright's free Chromium.

Python 3.10 or newer must be on the computer (python.org).

## Install

Copy the `dark-story-reels` folder into `~/.claude/skills/` (on Windows: `C:\Users\<you>\.claude\skills\`). That's all; Claude runs the setup the first time you use it.

## Make a video

1. Make an empty folder and open Claude Code in it.
2. Say **"make a dark story reel about ..."**, or "make a dark story reel, you pick the story".
3. Claude writes the title and the script, checks it against the rules, and shows it to you. Say "go", or give notes.
4. Claude writes the character sheet and the shot list, draws every frame (about 30-40 drawings) and shows you the contact sheet.
5. Claude records the voice, plans the cuts, makes the sound, renders both cuts and checks them: loudness, length, pace, cut rate, file size, and every cut on a contact sheet.
6. **You get** `out/<name>_9x16.mp4`, `out/<name>_x_7x8.mp4` and the title to post with it.

The machine time for a 60-second video is 5-7 minutes on a normal laptop (the drawings take seconds; the frames and encoding take the rest). Writing and drawing the story with Claude takes most of an hour.

## What's in here

- `dark-story-reels/SKILL.md`: the whole format guide (story rules, title rules, the look, characters, shot list, voice, sound, edit specs, QA checklist) and the steps Claude follows.
- `dark-story-reels/scripts/`:
  - `setup.py`: the free tools;
  - `dark_story.py`: the pipeline (`new`, `check_script`, `draw`, `prompts`, `prep`, `focus`, `voice`, `plan`, `music`, `render`, `encode`, `sheet`, `check`, `build`);
  - `draw.py`: SVG drawings to pictures in a headless browser.
- `dark-story-reels/kit/sketch.js`: the drawing kit: heads with ten expressions, mirrors and reflections, hands, props, the ink filters.
- `dark-story-reels/templates/`: a new story's starting `story.json` and `scenes.js`.
- `dark-story-reels/examples/smile/`: the example's `story.json` and `scenes.js`.

## Rules the skill keeps

Stories are original and fictional: no real people, never presented as news or true crime, and never a retelling of another creator's story. Violence is implied, never shown in detail. No text inside the drawings.

## License

MIT (see `LICENSE`). The voice model, timing model and fonts keep their own licenses (Apache-2.0, MIT, SIL OFL).
