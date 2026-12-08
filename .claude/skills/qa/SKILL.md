---
name: qa
description: Run every render and audio check on the finished MP4, get a blind critic rating and a human listen, and write qa/report.md. Use as step 8 of make-video or before any upload.
---

# qa

Reads: `out/*.mp4`, `timeline.<lang>.json`, `shots.json`, `doctrine/gates.md`.
Writes: `projects/<id>/qa/report.md`, `qa/sheets/`.

## Steps
1. Run every check in `doctrine/gates.md` under "Render checks" and "Audio checks" on the decoded file, not on the browser page. Record the numbers.
2. Contact sheets: 1 frame every 0.5 s for Shorts, every 2 s per chapter for long-form, each tile labelled with the caption it should show [Theo moment-reel].
3. Re-transcribe the final mix and diff against the script.
4. Send the sheets and metrics (not the script or your opinion) to the `critic` agent. Fix and repeat, at most 3 rounds.
5. Ask the user to listen once with headphones; Claude can't hear the audio. Log the answer.

Report format: one table of checks (name, value, threshold, PASS/FAIL), the critic's scores, and the fix list.

Tools: `engine/tools/check.py`, `qa_motion.py`, `sheet.py` (to build on the Mac).
