# Making the Andhra stories on the Mac

What is ready (2026-12-12): 25 stories, each with an English, Hindi and Telugu script, sources, a Blender plan and notes, in `projects/2026-12-10-<slug>/`. `python scripts/check_scripts.py` passes on all of them. Reading copies for recording are in `docs/stories/`.

What is **not** ready: the engine. `engine/remotion/` and the Python helpers in `engine/tools/` are still plans (READMEs), and the `lacquer-toy-3d` style has no approved look frame yet. The first story builds them, so expect the first video to take one long session; later ones reuse everything.

## 1. Get the repo and tools
```
git clone https://github.com/chaitanya3-31/anim-studio.git   # or: git pull, if it is already there
cd anim-studio
scripts/setup-mac.sh
scripts/doctor.sh
.venv/bin/python scripts/check_scripts.py                    # expect "problems: 0"
```
`setup-mac.sh` installs git, gh, node, uv, ffmpeg, the Python packages, the fonts and the Kokoro voice model (other voice models download on first use). It does **not** install Blender or the Blender MCP add-on: the first build session asks you before installing them (both free).

## 2. Make one story end to end
Open Claude Code in the repo and say, for example:
```
/make-video continue projects/2026-12-10-ongole-to-brazil
```
It resumes from the project's `NOTES.md` and stops for you at each gate:
1. **Gate 1, script.** You approve the English, Hindi and Telugu tables (or ask for changes). Nothing is approved yet.
2. **Voice.** Default is your own voice: read the lines from `docs/stories/andhra-stories.te.md` or `.hi.md`, one take per line or one continuous take, 48 kHz WAV. Free local TTS: Kokoro (English), Indic Parler-TTS (Hindi; Telugu if an audition sounds right). Paid TTS only with your OK.
3. **Align.** Whisper word times; Telugu alignment is weaker, so check the anchors it reports.
4. **Look frame, then Gate 2.** The first story first makes one `lacquer-toy-3d` look frame through `new-style` for your OK, then the look stills.
5. **Build.** Blender renders the shots (Eevee, 1080p), Remotion adds captions and sound.
6. **QA and Gate 3.** You hear the final cut before anything is packaged.

Start with one story and one language. Once it has passed Gate 3, do the rest in batches.

## Rules the scripts follow
- `show` is the caption: exactly the spoken words, numbers as digits. Exact dates and figures that the voice doesn't say are in each line's `card` field, for on-screen cards (`doctrine/captions.md`).
- The five original stories (`mud-fridge`, `lightning-count`, `potter-ear`, `well-pebble`, `afternoon-wind`) are fiction: label them as stories when posting.
- Open questions to settle at Gate 1 are listed in each project's `NOTES.md`.
