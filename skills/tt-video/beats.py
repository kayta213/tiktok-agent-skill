#!/usr/bin/env python3
"""
beats.py - turn a TikTok script into a timed beat sheet before you shoot it.

Estimates spoken timecodes at a words-per-minute pace (default 175 wpm for
TikTok) and flags the four killers on the For You feed:
  1. A hook running past TikTok's 2.0-second swipe cutoff.
  2. A static beat over 3.0 seconds with no cut, angle change, or B-roll shift.
  3. Three beats in a row with no concrete number, price, or proper noun.
  4. A flat ending with no seamless replay loop back into beat 1.

Usage
  python3 beats.py script.txt
  python3 beats.py script.txt --target 30
  python3 beats.py script.txt --wpm 190 --target 20
  pbpaste | python3 beats.py -
  python3 beats.py script.txt --json
"""

import argparse
import json
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

WORD_RE = re.compile(r"[A-Za-z0-9$%'’-]+")
SENT_RE = re.compile(r"[^.!?]+[.!?]*")
CONCRETE_RE = re.compile(
    r"(?:\$|rp\.?\s?)\d|\b\d[\d.,]*(?:\s?(?:rb|jt|k|ribu|juta|%))?\b|(?<!^)\b(?!(?:Rp|Idr|Usd)\b)[A-Z][A-Za-z]*[a-z][A-Za-z]+\b",
    re.MULTILINE,
)

STOPWORDS = {
    # English
    "the", "a", "an", "and", "or", "but", "if", "of", "to", "in", "on", "for",
    "with", "that", "this", "it", "is", "are", "was", "were", "be", "been",
    "you", "your", "i", "my", "me", "we", "our", "they", "them", "he", "she",
    "so", "just", "not", "no", "do", "did", "does", "have", "has", "had",
    "will", "can", "at", "as", "by", "from", "out", "up", "off", "one", "all",
    "now", "here", "there", "when", "what", "how",
    # Indonesian
    "yang", "dan", "di", "ke", "dari", "ini", "itu", "untuk", "buat", "dengan",
    "sama", "atau", "tapi", "kalau", "kalo", "jika", "karena", "jadi", "saja",
    "aja", "sudah", "udah", "belum", "bisa", "ada", "adalah", "akan", "pada",
    "oleh", "dalam", "kamu", "kalian", "aku", "saya", "kita", "kami", "gue",
    "gua", "lu", "lo", "nggak", "gak", "tidak", "tak", "juga", "lagi", "biar",
    "terus", "nih", "tuh", "kok", "sih", "deh", "dong", "satu", "rp",
}

HOOK_WINDOW = 2.0        # seconds. Past 2.0s on TikTok, the FYF viewer already swiped.
MAX_BEAT = 3.0           # seconds before a static frame causes drop-off.
ABSTRACT_RUN = 3         # consecutive beats with zero concrete figures/names.


def words(text):
    cleaned = re.sub(r"(?<=\d)[.,](?=\d{3}\b)", "", text)
    return WORD_RE.findall(cleaned)


def pretty(token):
    return re.sub(r"(\d)(?=(\d{3})+$)", r"\1,", token)


def tc(seconds):
    m, s = divmod(seconds, 60)
    return f"{int(m)}:{s:04.1f}"


def split_beats(raw, wps):
    """One line is one beat, unless a line runs well over MAX_BEAT."""
    beats = []
    for line in [l.strip() for l in raw.splitlines()]:
        if not line:
            continue
        if len(words(line)) / wps <= MAX_BEAT * 1.4:
            beats.append(line)
            continue
        parts = [p.strip() for p in SENT_RE.findall(line) if p.strip()]
        buf = ""
        for part in parts:
            candidate = (buf + " " + part).strip()
            if buf and len(words(candidate)) / wps > MAX_BEAT:
                beats.append(buf)
                buf = part
            else:
                buf = candidate
        if buf:
            beats.append(buf)
    return beats


def analyse(raw, wpm=175, target=None):
    wps = wpm / 60.0
    beats = split_beats(raw, wps)
    if not beats:
        return None

    rows, clock = [], 0.0
    for i, text in enumerate(beats):
        n = len(words(text))
        dur = n / wps
        rows.append({
            "n": i + 1,
            "start": round(clock, 2),
            "dur": round(dur, 2),
            "words": n,
            "text": text,
            "concrete": len(CONCRETE_RE.findall(text)),
            "label": "",
            "flags": [],
        })
        clock += dur
    total = clock

    for r in rows:
        if r["n"] == 1 or r["start"] + r["dur"] <= HOOK_WINDOW:
            r["label"] = "HOOK"
    rows[-1]["label"] = "LOOP/CTA" if rows[-1]["label"] != "HOOK" else "HOOK/CTA"
    half = total / 2
    for r in rows:
        if not r["label"] and r["start"] <= half < r["start"] + r["dur"]:
            r["label"] = "MID"

    notes = []
    if rows[0]["dur"] > HOOK_WINDOW:
        rows[0]["flags"].append(f"hook runs {rows[0]['dur']:.1f}s, past TikTok's {HOOK_WINDOW:.1f}s window")
        notes.append(f"Beat 1 takes {rows[0]['dur']:.1f}s to say. Trim it to "
                     f"{max(3, int(HOOK_WINDOW * wps))} words or fewer so the claim lands before the swipe.")
    if rows[0]["concrete"] == 0:
        notes.append("Beat 1 has no number, price, or specific name. Abstract hooks lose the 2-second FYF test.")

    for r in rows:
        if r["dur"] > MAX_BEAT:
            r["flags"].append(f"{r['dur']:.1f}s static beat risk (>{MAX_BEAT:.1f}s)")
    long_beats = [r["n"] for r in rows if r["dur"] > MAX_BEAT]
    if long_beats:
        notes.append(f"Beat(s) {', '.join(map(str, long_beats))} exceed {MAX_BEAT:.1f}s. "
                     "Split the line, punch in a jump cut, or swap the Green Screen/B-roll frame.")

    run, start = 0, None
    for r in rows:
        if r["concrete"] == 0:
            run += 1
            start = start if start is not None else r["n"]
            if run == ABSTRACT_RUN:
                notes.append(f"Beats {start}-{r['n']} have nothing concrete in them. "
                             "Anchor one of them with a real figure, tool, or name.")
        else:
            run, start = 0, None

    first = {w.lower().strip("'’") for w in words(rows[0]["text"]) if w.lower().strip("'’") not in STOPWORDS}
    last = {w.lower().strip("'’") for w in words(rows[-1]["text"]) if w.lower().strip("'’") not in STOPWORDS}
    loop = sorted(pretty(w) for w in first & last)
    if loop:
        notes.append(f"Seamless replay loop: final beat echoes \"{', '.join(loop[:3])}\" from beat 1. "
                     "Rewatches lift completion above 100%.")
    else:
        notes.append("No replay loop. The last beat shares no anchor word with beat 1, so playback hits a wall. "
                     "Echo one concrete word from beat 1 or end mid-bridge into the opener.")

    if target:
        delta = total - target
        if abs(delta) <= target * 0.1:
            notes.append(f"Length is on target ({total:.1f}s against {target}s).")
        elif delta > 0:
            notes.append(f"{delta:.1f}s over target. Cut about {int(delta * wps)} words.")
        else:
            notes.append(f"{-delta:.1f}s under target. Add ~{int(-delta * wps)} words or keep it tight; tighter wins completion.")

    return {
        "wpm": wpm,
        "hook_window": HOOK_WINDOW,
        "max_beat": MAX_BEAT,
        "target": target,
        "total_seconds": round(total, 2),
        "total_words": sum(r["words"] for r in rows),
        "loop_tokens": loop[:3],
        "beats": rows,
        "notes": notes,
    }


def render(a, out=sys.stdout):
    head = (f"TIKTOK BEAT SHEET  ·  {a['total_words']} words  ·  ~{a['total_seconds']:.1f}s "
            f"at {a['wpm']} wpm" + (f"  ·  target {a['target']}s" if a["target"] else ""))
    print("\n" + head, file=out)
    print("=" * max(len(head), 76), file=out)
    for r in a["beats"]:
        label = f"{r['label']:<9}" if r["label"] else " " * 9
        print(f"  {tc(r['start'])}  {r['dur']:4.1f}s  {label}{r['text']}", file=out)
        for f in r["flags"]:
            print(f"  {'':>6}  {'':>5}  {'':<9}^ {f}", file=out)
    print("-" * max(len(head), 76), file=out)
    for n in a["notes"]:
        print(f"  - {n}", file=out)
    print("", file=out)


def main():
    ap = argparse.ArgumentParser(description="Time a TikTok script into a 2-second beat sheet.")
    ap.add_argument("input", nargs="?", default="-", help="script file, or - for stdin")
    ap.add_argument("--wpm", type=float, default=175, help="speaking rate (default 175)")
    ap.add_argument("--target", type=float, help="target length in seconds")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    raw = raw.lstrip("\ufeff")
    a = analyse(raw, wpm=args.wpm, target=args.target)
    if not a:
        print("empty script", file=sys.stderr)
        sys.exit(2)
    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        render(a)
    sys.exit(0)


if __name__ == "__main__":
    main()
