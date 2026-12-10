# -*- coding: utf-8 -*-
"""Build the reading copies (one file per language) from the script JSON files.

Usage, from the repo root:  python scripts/reading_copy.py
Reads docs/stories/index.json and projects/2026-12-10-<slug>/script.<lang>.json.
Writes docs/stories/andhra-stories.<lang>.md. Re-run after any script edit.
The reading copy shows `say` (what is spoken), one line per script line.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKEN = re.compile(r"[^\s.,!?;:\"“”‘’।…—–()]+")
PREFIX = "2026-12-10-"
TEXT = {
    "te": {
        "title": "ఆంధ్ర కథలు: చదివి రికార్డ్ చేయడానికి (తెలుగు)",
        "true": "నిజమైన కథ", "fiction": "కల్పిత కథ (ఇందులో సైన్స్ మాత్రం నిజం)",
        "true_h": "నిజమైన కథలు (20)", "fiction_h": "సొంత కథలు (5)",
    },
    "hi": {
        "title": "आंध्र की कहानियाँ: पढ़कर रिकॉर्ड करने के लिए (हिंदी)",
        "true": "सच्ची कहानी", "fiction": "काल्पनिक कहानी (इसमें विज्ञान सच्चा है)",
        "true_h": "सच्ची कहानियाँ (20)", "fiction_h": "अपनी लिखी कहानियाँ (5)",
    },
}


def build(lang):
    index = json.load(open(os.path.join(ROOT, "docs", "stories", "index.json"), encoding="utf-8"))
    t = TEXT[lang]
    out = [f"# {t['title']}", "",
           "Built by `scripts/reading_copy.py` from each project's `script." + lang + ".json`. Don't edit this file by hand: edit the script JSON and re-run.",
           "",
           "- **Drafts.** No script has passed Gate 1. Each project's `NOTES.md` lists the facts still to check.",
           "- **Stories 1–20 are true stories.** Words such as \"they say\" or \"reports say\" are there on purpose: keep them when you record.",
           "- **Stories 21–25 are original fiction** with real science. Label them as stories; never present them as true events.",
           "- Each line below is one script line. Read them in order, with a short breath between lines.",
           ""]
    missing = []
    for kind in ("true", "fiction"):
        out += [f"## {t[kind + '_h']}", ""]
        for s in index["stories"]:
            if s["kind"] != kind:
                continue
            path = os.path.join(ROOT, "projects", PREFIX + s["slug"], f"script.{lang}.json")
            if not os.path.exists(path):
                missing.append(s["slug"])
                continue
            script = json.load(open(path, encoding="utf-8"))
            lines = script["lines"]
            words = sum(len(TOKEN.findall(l["say"])) for l in lines)
            secs = sum(l.get("estSeconds", 0) for l in lines)
            out += [f"### {s['n']}. {s[lang]}", "",
                    f"`projects/{PREFIX}{s['slug']}` · {t[kind]} · {words} words · about {secs:.0f} s (pace not measured yet)", ""]
            out += [l["say"] + "  " for l in lines]
            out += [""]
    target = os.path.join(ROOT, "docs", "stories", f"andhra-stories.{lang}.md")
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out))
    return target, missing


if __name__ == "__main__":
    for lang in ("te", "hi"):
        target, missing = build(lang)
        print(os.path.relpath(target, ROOT), "missing:", missing or "none")
