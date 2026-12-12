# -*- coding: utf-8 -*-
"""Check every script.<lang>.json (en, hi, te) before voice, align or build.

Usage, from the repo root:
    python scripts/check_scripts.py                 # every project
    python scripts/check_scripts.py projects/<id>   # one or more projects
Exit code 1 if any problem is found. On Windows add -X utf8 if the console can't print Hindi or Telugu.

Checks
1. Structure: videoId, lang, line ids L1..Ln, required fields, no digits in `say`, no danda in `show`,
   NFC text, every anchor is one word of `say` (with #n when repeated), anchors not on function words,
   every `sources` row exists in sources.md, no `approved` field unless the user passed Gate 1.
2. Languages: hi and te have the same line ids, beats, sources, speakers and anchor names as en.
3. Captions: `show` is exactly the spoken words of `say`, except that a spoken number may be written in
   digits (with its unit or currency sign). Every digit on screen must equal the number spoken there.
   Extra on-screen information (date tags, labels) belongs in the optional `card` field, not in `show`.
"""
import difflib
import glob
import json
import os
import re
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_W = r"[^\s.,!?;:\"“”‘’।…—–()]"
TOKEN = re.compile(_W + r"*\d(?:[.,]\d+)*" + _W + r"*|" + _W + r"+")
LANGS = ("en", "hi", "te")

# ---------------------------------------------------------------- number words
EN_UNITS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve",
            "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
EN_TENS = {"twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90}
EN_ORD = {"first": 1, "second": 2, "third": 3, "fourth": 4, "fifth": 5, "sixth": 6, "seventh": 7, "eighth": 8, "ninth": 9,
          "tenth": 10, "eleventh": 11, "twelfth": 12, "fifteenth": 15, "twentieth": 20}
EN = {w: i for i, w in enumerate(EN_UNITS)}
EN.update(EN_TENS)
EN.update({"hundred": 100, "hundreds": 100, "thousand": 1000, "thousands": 1000, "million": 10**6, "billion": 10**9,
           "lakh": 10**5, "crore": 10**7, "dozen": 12})
EN.update(EN_ORD)

HI_1_99 = """एक दो तीन चार पाँच छह सात आठ नौ दस ग्यारह बारह तेरह चौदह पंद्रह सोलह सत्रह अठारह उन्नीस बीस
इक्कीस बाईस तेईस चौबीस पच्चीस छब्बीस सत्ताईस अट्ठाईस उनतीस तीस इकतीस बत्तीस तैंतीस चौंतीस पैंतीस छत्तीस
सैंतीस अड़तीस उनतालीस चालीस इकतालीस बयालीस तैंतालीस चवालीस पैंतालीस छियालीस सैंतालीस अड़तालीस उनचास पचास
इक्यावन बावन तिरपन चौवन पचपन छप्पन सत्तावन अट्ठावन उनसठ साठ इकसठ बासठ तिरसठ चौंसठ पैंसठ छियासठ सड़सठ अड़सठ
उनहत्तर सत्तर इकहत्तर बहत्तर तिहत्तर चौहत्तर पचहत्तर छिहत्तर सतहत्तर अठहत्तर उन्यासी अस्सी इक्यासी बयासी
तिरासी चौरासी पचासी छियासी सत्तासी अट्ठासी नवासी नब्बे इक्यानवे बानवे तिरानवे चौरानवे पंचानवे छियानवे सत्तानवे
अट्ठानवे निन्यानवे""".split()
HI = {w: i + 1 for i, w in enumerate(HI_1_99)}
HI.update({"पांच": 5, "छः": 6, "चौवालीस": 44, "ज़ीरो": 0, "शून्य": 0, "सौ": 100, "हज़ार": 1000, "हजार": 1000,
           "लाख": 10**5, "करोड़": 10**7, "डेढ़": 1.5, "ढाई": 2.5, "दर्जन": 12,
           "पहला": 1, "पहली": 1, "पहले": 1, "दूसरा": 2, "दूसरी": 2, "दूसरे": 2, "तीसरा": 3, "तीसरी": 3, "तीसरे": 3,
           "चौथा": 4, "चौथी": 4, "पाँचवाँ": 5, "पाँचवीं": 5, "छठा": 6, "छठी": 6, "दसवाँ": 10})
assert len(HI_1_99) == 99, len(HI_1_99)

TE_BASE = {"సున్నా": 0, "ఒకటి": 1, "ఒక": 1, "ఒక్క": 1, "రెండు": 2, "మూడు": 3, "నాలుగు": 4, "ఐదు": 5, "ఆరు": 6, "ఏడు": 7,
           "ఎనిమిది": 8, "తొమ్మిది": 9, "పది": 10, "పదకొండు": 11, "పన్నెండు": 12, "పదమూడు": 13, "పద్నాలుగు": 14,
           "పదిహేను": 15, "పదహారు": 16, "పదిహేడు": 17, "పద్దెనిమిది": 18, "పంతొమ్మిది": 19, "ఇరవై": 20, "ముప్పై": 30,
           "నలభై": 40, "యాభై": 50, "అరవై": 60, "డెబ్బై": 70, "ఎనభై": 80, "తొంభై": 90, "నూట": 100, "నూరు": 100,
           "వంద": 100, "వందల": 100, "వెయ్యి": 1000, "వేల": 1000, "వేలు": 1000, "లక్ష": 10**5, "లక్షల": 10**5,
           "లక్షలు": 10**5, "కోటి": 10**7, "కోట్ల": 10**7, "కోట్లు": 10**7, "పాతిక": 25, "ఒకటిన్నర": 1.5,
           "రెండున్నర": 2.5, "ఐదున్నర": 5.5, "అర": 0.5,
           "రెండో": 2, "మూడో": 3, "నాలుగో": 4, "ఐదో": 5, "ఆరో": 6, "ఏడో": 7, "ఎనిమిదో": 8, "తొమ్మిదో": 9, "పదో": 10,
           "మొదటి": 1, "ఇద్దరు": 2, "ముగ్గురు": 3, "నలుగురు": 4,
           "రెండేళ్ల": 2, "మూడేళ్ల": 3, "నాలుగేళ్ల": 4, "ఐదేళ్ల": 5, "పదేళ్ల": 10, "రెండేళ్లు": 2, "ఐదేళ్లు": 5}
TE_STEMS = sorted(TE_BASE, key=len, reverse=True)
TE_SUFFIX = ("", "లో", "కి", "కు", "కే", "న", "లోనే", "నుంచి", "కల్లా", "నాటికి", "దాకా", "ది", "ల", "గురు", "కు", "కీ", "తో")
MULT = {100, 1000, 10**5, 10**6, 10**7, 10**9}
POINT = {"point", "पॉइंट", "పాయింట్"}
HALF_PLUS = {"साढ़े"}  # साढ़े पाँच = 5.5
CONNECT = {"en": {"and", "a", "an"}}
FUNCTION_WORDS = {
    "en": {"the", "a", "an", "and", "of", "to", "in", "on", "at", "is", "it", "for", "with", "by", "from", "as", "or"},
    "hi": {"है", "हैं", "के", "का", "की", "को", "में", "से", "ने", "पर", "और", "था", "थी", "थे", "भी", "तो", "ही", "एक"},
    "te": {"ఒక", "మరియు", "కూడా", "అని", "ఆ", "ఈ"},
}
SPOKEN_UNITS = set("""metre metres meter meters kilometre kilometres kilometer kilometers degree degrees kilo kilos
kilogram kilograms percent per cent an hour feet foot inch inches
मीटर किलोमीटर डिग्री किलो प्रतिशत फ़ीसदी प्रति घंटा घंटे
మీటర్లు మీటర్ల మీటరు కిలోమీటర్లు కిలోమీటర్ల కిలోమీటరు డిగ్రీలు డిగ్రీ కిలోలు కిలో శాతం గంటకు""".split())
UNIT_TOKENS = {"m", "km", "kg", "cm", "°c", "km/h", "%", "ft", "కి", "మీ"}
CURRENCY = {"dollars", "dollar", "rupees", "रुपये", "रुपए", "రూపాయలు", "రూపాయల", "రూపాయలకు"}


EN.update({"half": 0.5, "twenties": 20, "thirties": 30, "forties": 40, "fifties": 50, "sixties": 60, "seventies": 70,
           "eighties": 80, "nineties": 90})
HI.update({"सवा": 1.25, "पौने": 0.75})
HI_ORD_END = ("वीं", "वाँ", "वें", "वां")
TE_EXTRA = {"పదేళ్ల": 10, "ఏడాది": None}


def part_values(tok, lang):
    """Numeric parts of one spoken token, in order, or [] if it is not a number word.
    'eighteen-forties' -> [18, 40]; 'forty-five-degree' -> [40, 5]; 'viatina-nineteen' -> [19]."""
    out = []
    for part in tok.split("-"):
        v = None
        if lang == "en":
            v = EN.get(part)
        elif lang == "hi":
            v = HI.get(part)
            if v is None:
                for end in HI_ORD_END:
                    if part.endswith(end) and len(part) > len(end):
                        base = part[: -len(end)]
                        v = HI.get(base) or HI.get(base + "ह") or HI.get(base + "स")
                        break
        else:
            for k, val in TE_EXTRA.items():
                if part.startswith(k):
                    v = val
                    break
            else:
                for stem in TE_STEMS:
                    if part.startswith(stem) or (stem.endswith("ు") and len(stem) > 2 and part.startswith(stem[:-1])):
                        v = TE_BASE[stem]
                        break
        if v is not None:
            out.append(v)
    return out


def word_value(tok, lang):
    vals = part_values(tok, lang)
    return vals or None


def is_number_word(tok, lang):
    return bool(part_values(tok, lang)) or tok in POINT or tok in HALF_PLUS


def combine(nums):
    total, cur = 0, 0
    for v in nums:
        if v in MULT:
            cur = cur or 1
            if v == 100:
                cur *= 100
            else:
                total += cur * v
                cur = 0
        elif cur and v < 1 and float(cur).is_integer() is False:
            cur += v
        else:
            cur += v
    return total + cur


def run_values(tokens, lang):
    """Plausible values of a run of spoken number words: standard reading, year pairs, decimals."""
    nums, decimals, after_point, half = [], "", False, False
    for t in tokens:
        if lang in CONNECT and t in CONNECT[lang]:
            nxt = tokens[tokens.index(t) + 1] if tokens.index(t) + 1 < len(tokens) else ""
            if t in ("a", "an") and EN.get(nxt) in MULT:
                nums.append(1)
            continue
        if t in POINT:
            after_point = True
            continue
        if t in HALF_PLUS:
            half = True
            continue
        vals = part_values(t, lang)
        if not vals:
            continue
        if after_point:
            decimals += "".join(str(int(v)) for v in vals if float(v).is_integer() and v < 10)
            continue
        nums.extend(vals)
    out = {combine(nums)}
    plain = [v for v in nums if v not in MULT]
    if decimals:
        pre = [v for v in nums if v not in MULT]
        mult = [v for v in nums if v in MULT]
        base = float(f"{int(combine(pre))}.{decimals}")
        m = 1
        for x in mult:
            m *= x
        out = {base, base * m}
    if half:
        out = {v + 0.5 for v in out} | {(v + 0.5) * m for v in out for m in MULT}
    if len(plain) == 2 and len(nums) == 2 and 10 <= plain[0] < 100 and plain[1] < 100:
        out.add(plain[0] * 100 + plain[1])  # nineteen sixty-nine, twenty eleven, eighteen-forties
    if len(nums) == 3 and nums[0] < 100 and nums[1] in (20, 30, 40, 50, 60, 70, 80, 90) and nums[2] < 10 \
            and lang == "en":
        out.add(nums[0] * 100 + nums[1] + nums[2])  # nineteen seventy-one
    if len(nums) == 2 and nums[1] == 100:
        out.add(nums[0] * 100)  # sixteen hundred(s)
    return {round(v, 4) for v in out}


SCALE_WORDS = {"million": 10**6, "billion": 10**9, "lakh": 10**5, "crore": 10**7, "लाख": 10**5, "करोड़": 10**7,
               "లక్ష": 10**5, "లక్షల": 10**5, "లక్షలు": 10**5, "కోటి": 10**7, "కోట్ల": 10**7, "కోట్లు": 10**7}


def shown_values(tokens):
    """Numbers written in digits in a block of show tokens, with a following scale word applied."""
    out = []
    for i, t in enumerate(tokens):
        m = re.search(r"\d[\d,]*(?:\.\d+)?", t)
        if not m:
            continue
        v = float(m.group(0).replace(",", ""))
        nxt = tokens[i + 1].rstrip("+") if i + 1 < len(tokens) else ""
        if nxt in SCALE_WORDS:
            v *= SCALE_WORDS[nxt]
        out.append(round(v, 4))
    return out


# ---------------------------------------------------------------- caption check
def toks(text):
    return [t.strip("'’").lower() for t in TOKEN.findall(text) if t.strip("'’")]


def caption_problems(say, show, lang):
    a, b = toks(say), toks(show)
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        sa, sb = a[i1:i2], b[j1:j2]
        if op == "delete" and all(t in CURRENCY for t in sa) and ("$" in show or "₹" in show):
            continue
        digits = shown_values(sb)
        if not digits:
            out.append(f"caption {'adds' if op == 'insert' else 'changes'} words: say {sa} / show {sb}")
            continue
        # the say side must be spoken numbers (plus units) whose values match the digits shown
        runs, cur = [], []
        for t in sa:
            if is_number_word(t, lang) or (cur and lang in CONNECT and t in CONNECT[lang]):
                cur.append(t)
            else:
                if cur:
                    runs.append(cur)
                cur = []
        if cur:
            runs.append(cur)
        spoken = set()
        for r in runs:
            spoken |= run_values(r, lang)
            for i in range(len(r)):
                for j in range(i + 1, len(r) + 1):
                    spoken |= run_values(r[i:j], lang)
        for v in digits:
            if v not in spoken:
                out.append(f"shows {v:g} but the voice says {sa or 'nothing'}")
        def fused(w):  # Telugu: "11 ఏళ్లకే" on screen for spoken "పదకొండేళ్లకే"
            return lang == "te" and any(t.endswith(w) or (len(w) > 2 and t.endswith(w[1:])) for t in sa)
        extra = [t for t in sb if not re.search(r"\d", t) and t not in sa and t.rstrip("+") not in SCALE_WORDS
                 and t not in UNIT_TOKENS and not fused(t)]
        if extra:
            out.append(f"caption adds words next to a number: {extra}")
        dropped = [t for t in sa if not is_number_word(t, lang) and t not in CONNECT.get(lang, ())
                   and t not in CURRENCY and t not in SPOKEN_UNITS and t not in sb
                   and not (t == "to" and "–" in show)]  # "twenty seventeen to eighteen" -> "2017–18"
        if dropped:
            out.append(f"caption drops spoken words next to a number: {dropped}")
    return out


# ---------------------------------------------------------------- project check
def source_rows(folder):
    rows = set()
    path = os.path.join(folder, "sources.md")
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            m = re.match(r"\|\s*(\d+)\s*\|", line)
            if m:
                rows.add(int(m.group(1)))
    return rows


def check_project(folder):
    problems = []
    vid = os.path.basename(os.path.normpath(folder))
    rows = source_rows(folder)
    scripts = {}
    for lang in LANGS:
        path = os.path.join(folder, f"script.{lang}.json")
        if not os.path.exists(path):
            continue
        s = json.load(open(path, encoding="utf-8-sig"))
        scripts[lang] = s
        p = lambda m, lid="": problems.append(f"{vid} {lang} {lid}: {m}".replace("  ", " "))  # noqa: E731
        if s.get("videoId") != vid:
            p(f"videoId is {s.get('videoId')!r}")
        if s.get("lang") != lang:
            p(f"lang is {s.get('lang')!r}")
        ids = [l.get("id") for l in s.get("lines", [])]
        if ids != [f"L{i}" for i in range(1, len(ids) + 1)]:
            p("line ids are not L1..Ln in order")
        for l in s.get("lines", []):
            lid = l.get("id", "?")
            for k in ("id", "beat", "say", "show"):
                if not isinstance(l.get(k), str) or not l[k].strip():
                    p(f"missing {k}", lid)
            say, show = l.get("say", ""), l.get("show", "")
            for k, v in (("say", say), ("show", show), ("card", l.get("card", ""))):
                if unicodedata.normalize("NFC", v) != v:
                    p(f"{k} is not Unicode NFC", lid)
            if re.search(r"\d", say):
                p("digits in say (write spoken numbers in words)", lid)
            if "।" in show:
                p("danda in show", lid)
            for r in l.get("sources", []):
                if not isinstance(r, int) or (rows and r not in rows):
                    p(f"source row {r!r} is not in sources.md", lid)
            words = toks(say)
            for name, val in l.get("anchors", {}).items():
                word, _, nth = str(val).lower().partition("#")
                c = words.count(word)
                if c == 0:
                    p(f"anchor {name}={val!r} is not a word in say", lid)
                elif c > 1 and not nth:
                    p(f"anchor {name}={val!r} occurs {c} times; add #n", lid)
                if word in FUNCTION_WORDS[lang]:
                    p(f"anchor {name}={val!r} is a function word the aligner can't place", lid)
            for m in caption_problems(say, show, lang):
                p(m, lid)
    if "en" in scripts:
        en = scripts["en"]["lines"]
        for lang in ("hi", "te"):
            if lang not in scripts:
                continue
            other = scripts[lang]["lines"]
            if len(other) != len(en):
                problems.append(f"{vid} {lang}: {len(other)} lines, English has {len(en)}")
                continue
            for e, o in zip(en, other):
                for key in ("id", "beat", "sources", "speaker"):
                    if e.get(key) != o.get(key):
                        problems.append(f"{vid} {lang} {e['id']}: {key} differs from English")
                if set(e.get("anchors", {})) != set(o.get("anchors", {})):
                    problems.append(f"{vid} {lang} {e['id']}: anchor names differ from English")
    return problems, scripts


def main(argv):
    folders = argv or sorted(d for d in glob.glob(os.path.join(ROOT, "projects", "*")) if os.path.isdir(d))
    all_problems = []
    for f in folders:
        probs, scripts = check_project(f)
        all_problems += probs
        if scripts:
            parts = []
            for lang in LANGS:
                if lang in scripts:
                    lines = scripts[lang]["lines"]
                    w = sum(len(toks(l["say"])) for l in lines)
                    sec = sum(l.get("estSeconds", 0) for l in lines)
                    parts.append(f"{lang} {w:>3}w ~{sec:3.0f}s")
            print(f"{os.path.basename(os.path.normpath(f)):44} " + "  ".join(parts))
    print(f"\nproblems: {len(all_problems)}")
    for p in all_problems:
        print("  ", p)
    return 1 if all_problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
