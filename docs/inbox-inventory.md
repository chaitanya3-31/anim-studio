# Inbox inventory

Everything downloaded for the anim-studio research, as of 2026-12-08.
Nothing in here has been installed or run. Treat it all as untrusted until reviewed.

## Creator kits (`kits/`)

| Folder | What | Source | Status |
|---|---|---|---|
| `finn-blender-mcp/finn-x-blender-mcp.md` | Finn's all-in-one skill: Blender guides, 9 workflow prompts (cut short), Ricks Clips studio method + Remotion/three.js code | finnvault-56v.pages.dev/downloads/ | Reviewed |
| `finn-blender-mcp/blender-3d-prompts.pdf` | Same 45 Blender shot prompts as the .md, as a 48-page PDF | finnvault-56v.pages.dev/downloads/ | Reviewed |
| `finn-blender-mcp/workflows-full/W01–W09*.md` | Full text of the 9 workflow prompts (the .md has them cut short) | Finn's X posts, via api.fxtwitter.com (raw JSON in `raw/`) | Saved, not yet reviewed |
| `finn-blender-mcp/workflows-full/X1–X4*.md` | 4 more long prompt posts by Finn not in the kit (X1 is a newer 14k-char Infographics prompt; X3 a stickman-motivation format) | Same | Saved, not yet reviewed |
| `trey-map-story-animation/` | Map-story collage kit (Python), zip + extracted `src/` | trey-masterclass.netlify.app/skills/ | Reviewed |
| `trey-gta-vi-thumbnails/` | GTA VI thumbnail skill, zip + extracted `src/` | trey-masterclass.netlify.app/skills/ | Reviewed, not used (Rockstar IP) |
| `bruce-map-story-collage/` | Bruce's improved version of Trey's map kit, zip + extracted `src/` (the site's `.skill` file is byte-identical to the zip) | bruce-map-animation.pages.dev/assets/ | Reviewed: best map base |
| `theo/` | 12 of Theo's skills as ZIPs, unpacked into `src/<name>/` (all **MIT-licensed**) | theoardley.com (library post 2116684286837330374 + a follow) | Reviewed |
| `theo/*.md` | Theo's 5 prompt-only skills: old-problem-short, stick-figure-stories, two-figures-one-job, title-formulas, ad-or-real. Each matches the site's text exactly (SHA-256 checked) | theoardley.com/r/<name>/ | Saved, not yet reviewed |
| (missing) | Theo's Fake Game Ad ZIP (70 KB, Blender ads; low relevance). Its signed link refused a direct download (403). "Theo Prompt" isn't listed on his site | theoardley.com/r/fake-game-ad/ | Optional: click Download on that page |
| `caesar-ricksclips-style/` | Caesar's Ricks Clips style kit (23.6 MB zip, 140 files, MIT), unpacked into `src/` | stickstyle.pages.dev | Reviewed |
| `ai-history-shorts-kit/` | Theo's AI History Shorts skill (13 KB zip, 8 text files, MIT): painted 2D history Shorts made in ChatCut Desktop (paid). Zip + extracted `src/`. Added by the user 2026-12-10 | Download page not recorded (LICENSE: © 2026 Theo) | Reviewed 2026-12-10; vendored to `vendor/theo/ai-history-shorts/` |

Combined review: see `REVIEW.md`.

All ZIPs were unpacked with a path-checking extractor (no unsafe paths or symlinks found).
Theo's kits are MIT. The Finn, Trey and Bruce kits ship no licence file. Decision (2026-12-08): their code may be used, kept in its own vendor folder with a source note, and the repo stays private.

## GitHub repos (`repos/`, shallow clones of the default branch)

| Folder | Commit | Size | Licence | What it is |
|---|---|---|---|---|
| `greensock__gsap-skills` | aed9cfd | 0.4 MB | MIT | GSAP's official agent skills |
| `remotion-dev__skills` | 95b307d | 1.9 MB | none stated (Remotion's) | Remotion's official agent skills |
| `pbakaus__impeccable` | 39ae244 | 122 MB | Apache-2.0 | Design-quality skill: removes "AI slop", critique + audit commands |
| `heygen-com__hyperframes` | 7ccc5ff | 1.6 GB | Apache-2.0 | HTML-to-video engine + skills (228 Git LFS media files included) |
| `ahujasid__mcp-for-blender` | 7bb4106 | 5 MB | **GPL-3.0** | Blender MCP add-on + server (formerly `blender-mcp`). Use as a tool; copying its code into our repo brings GPL terms |
| `rossark0__rossark-motion-skill` | 9b20964 | 21 MB | MIT | Brings drawings to life: breathing, blinking, idle motion |
| `mromidev__claude-animated-shorts` | e3b817b | 36 MB | MIT | 55–70 s vertical animated story Shorts (2D characters in a 3D world) |
| `finktheartist__sakuga-vfx` | 58e1fae | 7 MB | MIT | Anime-style effects: springs, smoke puffs, impact bursts |
| `artemnovitckii__claude-animation-skills` | 53f914f | 5.6 MB | MIT | Reel animation skills with no footage, e.g. `/map-route` |
| `alexgreensh__anidoodle` | 4c782c8 | 96 MB | Apache-2.0 | Hand-drawn doodle animation written in code |
| `Vincentwei1021__mg-styles-15` | 3d7fcf7 | 1.2 GB | MIT | 15 motion-design styles, one 10 s film each, all coded by Claude |

### Not cloned on purpose
These are libraries, installed with npm or pip on the Mac. Cloning them would add ~6 GB of source we never edit:
`remotion-dev/remotion`, `mrdoob/three.js`, `greensock/GSAP`, `ManimCommunity/manim`, `airbnb/lottie-web`, `motion-canvas/motion-canvas`, `theatre-js/theatre`.
