# Decisions log

Newest at the bottom. Each entry: date, decision, why.

- **2026-12-08: One renderer, Remotion.** Every reviewed kit uses a time-pure page screenshotted by a browser; Remotion is that idea with a timeline, audio and a studio. Theo's and Caesar's canvas/SVG/three.js pages port to it. Blender stays phase 2 for hero shots.
- **2026-12-08: Audio first; cues keyed to spoken words.** Shared by every serious kit (Finn, Theo, Caesar, Bruce). See `doctrine/timing-contract.md`.
- **2026-12-08: Three pilot lanes: Maps, Explainers, Stories.** About 80% of the pipeline is shared; all three render cheaply on a 16 GB Mac. See `docs/niches.md`.
- **2026-12-08: Hindi and English, Hindi as a first-class language.** No kit handles Devanagari; rules in `doctrine/hindi.md`.
- **2026-12-08: Kit code may be reused directly.** The user's call: creators publish these kits for people to use. Each kit stays in its own `vendor/` folder with a source note; the repo stays private. Theo's and Caesar's kits are MIT; Finn's, Trey's and Bruce's state no licence.
- **2026-12-08: Speed first: 1080p default, no 4K.** Finn's 4K Cycles budget (45–120 s per frame) is too slow; Shorts play at 1080×1920 anyway. Eevee for stylised Blender shots; long-form hero option 1440p.
- **2026-12-08: Never copy a channel's identity.** Methods from Ricks Clips, Kurzgesagt and "history, i guess" studies are fine; looks, casts, series names and catchphrases are not. Caesar's reference frames and transcripts are not committed.
- **2026-12-08: India's official map.** Natural Earth's India point-of-view borders or a Survey of India–conformant outline for every map.
- **2026-12-08: Repo layout.** `anim-studio` lives in `SM/anim-studio/`; downloads stay in `SM/inbox/`, outside the repo.
- **2026-12-10: Monetization: YouTube first, commercial licences only.** YouTube is the one platform that pays per view from India without an invite. Facebook and Snapchat are invite-only, Instagram pays no Reels ad share in India, X needs paid Premium and TikTok is banned in India. Every asset must allow commercial use and cover each platform a video is posted to, so cross-posted videos use code-made, CC0 or CC BY music. Details in `doctrine/policy.md` and `doctrine/audio.md`.
- **2026-12-10: No ChatCut.** The user's call: ignore the ChatCut production route in Theo's `ai-history-shorts` kit. Only its story method (story checks, format rules, shot table) may be used; visuals, voice and music stay in our own pipeline.
- **2026-12-10: Blender for full story Shorts.** The user wants animated stories made with Blender + Claude, so Blender moves from "hero shots only, phase 2" to a main route for the Stories lane. The new draft style `lacquer-toy-3d` keeps it fast: toys built from primitives in code, no rigs and no simulations, Eevee at 1080p. Remotion still assembles captions, sound and the mix. First three scripts: `projects/2026-12-10-cotton-milk-statue`, `-ongole-to-brazil` and `-indian-hercules`.
