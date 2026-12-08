---
name: package
description: Write titles, description with sources and credits, tags, chapters, captions files and a thumbnail brief, then get Gate 3 approval. Use as step 9 of make-video.
---

# package

Reads: the brief, `script.<lang>.json`, `sources.md`, `credits.md`, `qa/report.md`, the channel card.
Writes: `projects/<id>/package.json` (schema `schemas/package.schema.json`), `out/captions.<lang>.srt`.

## Contents
- **Titles**: 3 options per language using the channel's title rule. The most impossible-sounding true one first [Caesar]. No clickbait the video doesn't pay off.
- **Description**: 2–3 lines of summary, then sources (from `sources.md`), credits (from `credits.md`, e.g. Natural Earth, Sentinel-2 2016 CC BY 4.0), and any disclosure needed (`policy.md`).
- **Chapters** for long-form, from beat starts.
- **Captions**: an SRT per language from `show` text and timeline times.
- **Thumbnail brief**: one idea, 3 words or fewer of text, the key image, the style's palette. Images are made by the user (e.g. ChatGPT Plus) or in code.
- Tags and hashtags.

## Gate 3
Show the final MP4 path(s), the QA summary and the package. **Wait for the user's approval.** Never upload or publish; the user does that.
