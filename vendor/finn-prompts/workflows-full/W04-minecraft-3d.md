<!-- source: https://x.com/finnardley/status/2119608784993522058 · posted Mon Nov 09 01:51:29 +0000 2026 · saved 2026-12-08 for personal reference -->

minecraft story shorts are doing 10M+ views right now on brand new channels

i made this one with claude opus x blender

$0 spent on ai video gens

send this prompt to your claude code to re create this

<inputs>
Ask me for my story in one line: who the mean character is, the danger he's in, and the 2-3 people he wronged. If I have no idea, pitch me 3 and let me pick. Length 25-60 s. Every character, skin and block is mine, drawn in code: never JJ, Mikey, Maizen characters or Mojang textures.
</inputs>

<direction>
A 1080x1920 30 fps Minecraft-style story Short, built entirely in Blender from code, $0, with no game assets and no AI video.
Split screen:
- The top 640 px is the talking avatar of whoever speaks: that character sitting in a dark gaming room with a headset. It sits behind a 14 px border in the speaker's colour, with an 8 px dark divider under it.
- The bottom 1080x1280 is the block animation.
Each character owns one colour (purple 176,90,255 / orange 255,160,40 / pink 255,100,170) for the border, the headset cups, the room LEDs and their key caption words.
The world is 16x16 pixel blocks with hard nearest-neighbour pixels: grass, dirt, stone, logs, leaves, planks, water and ore. The sky runs from 178,214,255 at the horizon to 96,156,245 overhead, with flat white box clouds. Light comes from a warm sun, using the Standard view transform.
Captions show one word at a time in UPPERCASE, Montserrat Black at 96 px: white, with a 12 px black outline and a soft black shadow 4 px right and 7 px down. Key words (help, the wronged thing, bye, like, subscribe) are in the speaker's colour. The caption sits just under the divider.
Pure dialogue, no narrator. Flashbacks are sepia with a FLASHBACK tag.
Banned: JJ/Mikey/Maizen look-alikes, Mojang skins or textures, smooth interpolation, motion blur, depth of field, the Filmic or AgX look, any shot over 2.5 s, and any frame where nothing moves.
</direction>

<structure>
Length: 25-60 s, about 13 lines per 25 s. Cut every 0.7-2.3 s (median 1.3 s), about 18 shots per 25 s, at least 3 different places.
0 s: the mean character is already in danger (hanging off a cliff, trapped, sinking) and screams for help, wide then close → helper 1 walks in, low angle looking up at them, and their line hints at what he did → FLASHBACK in a new place, 2-3 shots: he does the mean thing, laughs, and it lands with a big physical payoff (something blows apart, smashes or splats); it ends on the victim crying over it → back: he begs ("I'm sorry! I was joking!"), the helper says one cold line, waves and walks off → helper 2, same shape, a different place and a different wrong → the last refusal, then the danger lands: a hand slips, a top-down shot, he falls → falling with him, his final line asks for a like and a subscribe to save him.
</structure>

<build>
1. Tools (all free, all local). Install what's missing and tell me what you installed:
   - Blender 4.2 or newer as the portable zip, run headless: `blender -b --factory-startup --python build .py -- MODE OUT [F0 F1]`. Modes: stills, final (F0 F1 re-renders a range), avatars.
   - Python with numpy, Pillow and soundfile.
   - FFmpeg.
   - faster-whisper large-v3-turbo (int8 on the CPU).
   - kokoro-onnx with kokoro-v1.0.onnx and voices-v1.0.bin.
   - Montserrat.
   - A free sad piano bed and about 12 free SFX: whoosh, pop, boom, impact, poof, sting, riser, gasp, footsteps, plus whatever the story needs.
2. Voice (Kokoro, free):
   - Show me the script before recording. Write screams with "!" and keep lines short.
   - Render every line on its own. Trim it at 0.01 amplitude, keeping 10 ms before and 50 ms after.
   - Pitch it up with asetrate, then atempo back down, so the speed stays the same.
   - Kid voices:
     - af_heart, speed 1.14, +1.5 semitones (the main kid)
     - am_echo, speed 1.08, +3 (a boy)
     - af_bella, speed 1.1, +2.5 (a girl)
     - am_puck pitched up sounds bad.
   - Gaps after lines:
     - 0.2-0.45 s normally
     - 0.7-1.2 s where the action needs room (the blast, the slip)
     - 0.9 s of tail at the end
   - Store each line's speaker, text, flashback flag, t0 and t1 in lines.json.
3. Timing:
   - Run faster-whisper with word timestamps and the script as initial_prompt, then align the words to the script with difflib.
   - Every cut, pose snap, face swap, prop and SFX hangs on a word, never on a fixed second:
     - Cuts go 0.06 s before their word.
     - Reaction shots go 0.12 s before a line.
     - Flashbacks start 0.3 s before their first line.
   - Mouth track, one value per 30 fps frame:
     - The mouth is open when the RMS is over (70th percentile - 15 dB) AND over half the max within ±3 frames.
     - Hold every state at least 2 frames.
     - Break any open run longer than 7 frames with 2 closed frames every 6.
4. Textures:
   - Every texture is 16x16, drawn in Pillow. Jitter each pixel ±3-8 so it isn't flat.
   - Base colours: dirt 134,96,67, grass 98,160,58, stone 126,126,128, leaves 62,122,40, planks 150,120,76 (a darker line every 4th row), water 70,112,210.
   - Grass has a top texture, a side texture (green to 3-5 px, then dirt) and a dirt bottom.
   - Every image texture uses Closest interpolation with Extend.
5. World (a voxel mesher):
   - A dict maps (x, y, z) to a block type.
   - Emit one quad only for faces with no neighbour. Water emits only its top face, dropped 0.12.
   - Merge all quads of one texture into one mesh, giving every quad UVs 0..1.
   - Build each place 200 units apart on x (the cliff at 0, flashback 1 at 200, flashback 2 at 400, the avatar room at 600).
   - Split the merged meshes per place with bmesh by face centre. Keyframe hide_render only when the active place changes, or the other sets float on the horizon.
   - Trees: a 4-6 block log with a diamond of leaves. Scatter 1-block flowers. Ore specks go in walls the camera passes.
6. Characters (unit P = 1/16):
   - Body pivot 12P up. Torso 8x4x12P. Head an 8P cube on a neck pivot at the top of the torso.
   - Arms 4x4x12P hang from shoulder pivots at (±6P, 0, 10P). Legs 4x4x12P from hip pivots at (±2P, 0, 0).
   - Every box face gets its own texture:
     - the shirt front (zip, stripe or a pixel heart)
     - sleeves with a skin hand in the bottom 4 px
     - pants with shoes in the bottom 3 px
     - hair on the top and back, hair down to row 6 on the sides
     - long hair as an 8.4x1.6x11P slab behind the head
   - Faces are 16x16 textures on a plane 0.002 in front of the head:
     - Hairline rows 0-3. Eyes 2 px wide at x 3-4 and 11-12, row 7.
     - Eyes: normal (white + iris), wide (2x3 white, for scared), smug (a lid row over half an eye), happy (^ ^), and shut for crying, with light-blue tears (120,190,255) running down to row 14.
     - Brows: 2 px, up, down or sad.
     - Mouths:
       - line (4 px on row 12)
       - smirk, frown, o (2x3)
       - open (4x2 with a red tongue)
       - wail (6x3 with red)
       - laugh (with a white teeth row)
       - grin
     - Every mood gets a closed _c and an open _o face. Build one plane per face and key hide_render per frame, so only one face shows.
   - Poses (degrees, X = forward/back swing, -90 is forward, Y = sideways):
     - walk: 1.9 Hz, legs ±34, arms ±31 against them, bob 0.02·|cos|
     - run: 3.0 Hz, ±55, 10 lean
     - hands on hips: X -6, Y ±24
     - despair: Y ±145, X -20 ± 8 sin(9t)
     - flail: arms up and OUT, X -12 ± 22 sin at 3.1 Hz, Y ±(145 ± 18) at 2.3 Hz, legs ±35 at 3.6 Hz
     - hang: face OUT from the wall, arms at X -198 gripping the edge behind the head, legs kicking ±22 at 2.6 Hz, sway 0.9 Hz
     - wave: the arm to X -160, swinging ±18 at 3 Hz
     - shove: arms -80 to -95 with a 14 lean, back ease over 0.14 s
     - turn and leave: rotate over 0.22-0.25 s, then walk out
     - Talkers nod their neck. Listeners look up or down at the speaker with neck angles of 20-30.
7. Animation and FX:
   - Write the whole film as one frame(t) function. Key every object every frame, then set ALL fcurve keys to CONSTANT, so it snaps like the real thing.
   - Fuse block: pops in with a back ease over 0.15 s. A white overlay box flashes, speeding up from 3 to 12 Hz until the blast.
   - Blast:
     - Build the target from loose blocks. Each launches away from the blast at 5-9 × max(0.45, 1.4 - dist/9) sideways and 4-8 up, spins ±9 rad/s, falls at gravity 20 and stops where it lands.
     - 22 smoke cubes (two thirds white with a little glow, a third grey) grow to 1.9 in 0.35 s, drift 1.4-3.4 out and shrink away after 0.45 s.
     - A 9000 W orange point light decays as e^(-7t).
     - Camera shake: 0.22·e^(-3.2t).
     - Cut to the ruin with a few loose blocks lying around.
   - Splat: 26 cubes of 0.13 (3 white : 1 red) fly out at 1.5-3.5 with gravity 9, shrinking after 0.6 s. Swap the victim to a face with splats painted on.
   - Party props: balloons bob 0.12 at 1.9 Hz on strings, plus boxes with ribbons. Candle flames glow at emission 6.
   - Fall: z = -0.5·13·t². The falling shot orbits at 2.9 units, from -28° to +22° over 3.6 s, dropping with him. Add a 260 W fill light that follows the camera in dark shafts.
8. Shots and light:
   - Vertical sensor fit (fov is vertical):
     - closes at 40-44
     - mediums at 46-52
     - wides at 56
     - a low angle at 44 looking up at whoever refuses
   - Every shot pushes 0.2-0.5 units with smoothstep. Shake = (sin 61t, cos 47t, sin 53t) × 0.01 on panicky closes.
   - Put the camera perpendicular to the line between two characters.
   - Light:
     - Sun 3.2, angle 1.5°, colour 1.0,0.96,0.9, lighting the side the camera sees.
     - World strength 0.6.
     - Clouds: flat boxes 4-8 × 3-6 × 1 at height 34, emission 0.4.
   - Render Eevee with ray tracing and shadows, 40 samples, at 1080x1280. Stills: 16 samples at 50%, 3 frames per shot (start, middle, end). Look at them before any full render.
9. Avatar strip:
   - A dark room: wall 34,30,52, shelves with coloured boxes and a black chair.
   - A 60 W blue-white area light as the monitor.
   - A headset built from boxes, its cups in the speaker's colour (emission 1.5).
   - 3 LED strips in the speaker's colour (emission 8) and a 120 W rim light in that colour.
   - Sun 0.15, world 0.2.
   - The character sits chest-up, arms slightly forward, camera at fov 34.
   - Render every face of every character as a 1080x640 still (avatars mode).
10. Edit (Pillow + FFmpeg):
   - Canvas 14,12,20.
   - Avatar:
     - Pick the avatar from the current speaker, their mood for that line, and the mouth track.
     - Zoom it 1.10 and let it breathe 1.2% at sin(2.2t).
     - Pop it on every speaker change: 1 - 0.05·e^(-14Δ)·cos(22Δ).
   - Captions:
     - Each word appears 0.03 s early, pops in as 1 + 0.18·e^(-18Δ), and stays until the next word, at most 0.9 s.
     - Strip punctuation.
   - Flashbacks:
     - The grade is 75% sepia (g·1.07+0.06, g·0.93+0.03, g·0.72) mixed with 25% of the original, plus a 45% vignette.
     - A white flash at each edge: e^(-22|t-edge|), capped at 0.95.
     - A 40 px FLASHBACK tag in the bottom right.
   - Sound:
     - Voice median at -15 dB.
     - Piano bed at -29 dB RMS, dipped to 55% inside flashbacks with 0.25 s smoothing.
     - One SFX per event, trimmed to its hit:
       - boom at -10
       - splat at -15
       - sting on the first slip at -17
       - riser on the fall at -20
       - pops at -20 to -26
       - a whoosh 0.15 s before every flashback edge at -22
       - impacts at -22
       - footsteps at -30
       - a gasp at -28
     - Mix to -14 LUFS with a tanh soft clip at 0.89.
   - Encode H.264 (slow, CRF 18, yuv420p) with AAC at 192k.
</build>

<gotchas>
- Blender colours must be 0-1 and linear. If you pass 0-255 values, the sky renders thousands of times too bright and every frame goes white.
- Folded arms, or arms raised forward, cover a block face from front and low angles. Use hips, or arms up and OUT.
- A character hanging off a ledge must face out, or you only ever see the back of his head.
- Objects built from boxes all sit at location 0. Sort them into places by their mesh's vertex centre, after view_layer.update().
- Set hide_render, then keyframe it on every frame, or old keys win and the faces never switch.
- Keep cameras out of tree leaves, and keep clouds out of the sky right behind a head, or they read as a hat.
- Kokoro gives 24 kHz audio with no word times. Resample it to 48 kHz and take the timings from faster-whisper.
- A full render is about 1.6 s a frame. Do the stills pass first and re-render only the frame ranges that changed.
</gotchas>

<start>
Ask me for my story (or pitch me 3), show me the script, then render the stills pass before the full video.
</start>
