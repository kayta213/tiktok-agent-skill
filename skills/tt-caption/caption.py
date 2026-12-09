#!/usr/bin/env python3
"""
caption.py - lint a TikTok caption for its ~100-character mobile overlay box,
4,000-character SEO capacity, 3-5 niche hashtags, and conversion cleanliness.

On TikTok's For You feed, the caption does not sit in clean white space below
the frame — it overlays directly onto the bottom-left of the playing video,
showing roughly 100 characters (~2 lines) before `... more`. Keeping burned-in
video subtitles above that bottom overlay zone prevents text collisions, and
keeping the first ~100 characters concrete decides whether anyone taps `more`.

TikTok allows up to 4,000 characters, making the collapsed body a prime TikTok
Search SEO surface. Generic tags (#fyp, #foryou, #foryoupage, #viral, #xyzbca)
add zero search signal and are flagged as dead weight.

Usage
  python3 caption.py caption.txt
  python3 caption.py caption.txt --keywords "freelance contract,invoice template"
  python3 caption.py caption.txt --truncate 95 --json
  pbpaste | python3 caption.py -
"""

import argparse
import json
import re
import sys
import textwrap

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

LIMIT = 4000             # TikTok caption character limit.
TRUNCATE = 100           # Approx chars visible in mobile video-overlay before "... more".
HASHTAG_MIN = 3
HASHTAG_MAX = 5

HASHTAG_RE = re.compile(r"(?:^|\s)(#[A-Za-z0-9_]+)")
MENTION_RE = re.compile(r"(?:^|\s)(@[A-Za-z0-9_.]+)")
LINK_RE = re.compile(
    r"https?://\S+|\bwww\.\S+|\b[a-z0-9-]+\.(?:com|co|io|net|org|ai|app|id|link)/\S*",
    re.IGNORECASE,
)
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF☀-➿←-⇿️]")
CONCRETE_RE = re.compile(
    r"(?:\$|rp\.?\s?)\d|\b\d[\d.,]*(?:\s?(?:rb|jt|k|ribu|juta|%))?\b|(?<!^)\b(?!(?:Rp|Idr|Usd)\b)[A-Z][A-Za-z]*[a-z][A-Za-z]+\b",
    re.MULTILINE,
)

ASKS = [
    (re.compile(r"(?i)\b(?:comment|komen|komentar)\s+(?:the word |kata |\")?[A-Z0-9]{2,}\b"), "comment a keyword"),
    (re.compile(r"(?i)\b(?:dm|message|chat)\s+(?:me|aku|saya|kami)\b"), "DM ask"),
    (re.compile(r"(?i)\b(?:save|bookmark|simpan)\s+(?:this|video|post|ini)\b"), "save/bookmark"),
    (re.compile(r"(?i)\b(?:share|bagikan|kirim)\s+(?:this|video|ini|ke)\b"), "share"),
    (re.compile(r"(?i)\b(?:follow|ikuti)\s+(?:me|for|untuk|biar)\b"), "follow"),
    (re.compile(r"(?i)\b(?:link in (?:my )?bio|cek link (?:di )?bio|klik bio)\b"), "link in bio"),
    (re.compile(r"(?i)\b(?:swipe|geser)\s+(?:left|right|kiri|kanan|through|terus|for|untuk)\b"), "swipe Photo Mode"),
    (re.compile(r"(?i)\b(?:tell me|which one|what would you|menurut kamu|pilih mana|yang mana)\b"), "answer a question"),
]

DEAD_WEIGHT_TAGS = {
    "#fyp", "#foryou", "#foryoupage", "#viral", "#xyzbca", "#fypシ",
    "#fy", "#trending", "#tiktok", "#viralvideos", "#masukberanda",
    "#beranda", "#fypindo", "#fyppage", "#explore",
}


def visible_window(text, cut):
    """What the mobile video-overlay shows on the bottom-left before '... more'."""
    flat = text.strip()
    return flat if len(flat) <= cut else flat[:cut]


def render_box(window, truncated, out=sys.stdout, width=52):
    print("\n  MOBILE VIDEO-OVERLAY PREVIEW (bottom-left safe zone)", file=out)
    print("  +" + "-" * (width + 2) + "+", file=out)
    lines = []
    for raw in window.split("\n"):
        lines.extend(textwrap.wrap(raw, width) or [""])
    for line in lines[:6]:
        print(f"  | {line:<{width}} |", file=out)
    tail = "... more" if truncated else "(whole caption fits)"
    print("  +" + "-" * (width + 2 - len(tail) - 2) + f" {tail} " + "+", file=out)


def analyse(text, cut=TRUNCATE, keywords=None):
    text = text.rstrip()
    stripped = text.strip()
    chars = len(stripped)
    lines = stripped.split("\n") if stripped else []
    first_line = lines[0].strip() if lines else ""
    tags = HASHTAG_RE.findall(stripped)
    mentions = MENTION_RE.findall(stripped)
    links = LINK_RE.findall(stripped)
    emoji = EMOJI_RE.findall(stripped)
    window = visible_window(stripped, cut)
    truncated = chars > cut
    asks = [name for pattern, name in ASKS if pattern.search(stripped)]
    dead_tags = [t for t in tags if t.lower() in DEAD_WEIGHT_TAGS]
    keywords = [k.strip() for k in (keywords or []) if k.strip()]

    checks = []

    def add(name, status, detail):
        checks.append({"check": name, "status": status, "detail": detail})

    add("LENGTH", "FAIL" if chars > LIMIT else "PASS",
        f"{chars} / {LIMIT} characters" + (f", {chars - LIMIT} over TikTok's limit" if chars > LIMIT else ""))

    if not first_line:
        add("OVERLAY PREVIEW", "FAIL", "caption starts on a blank line")
    elif first_line.startswith("#") or first_line.startswith("@"):
        add("OVERLAY PREVIEW", "FAIL",
            "starts on a hashtag or @mention, wasting the ~100-char overlay preview")
    elif len(first_line) > cut:
        add("OVERLAY PREVIEW", "WARN",
            f"first line is {len(first_line)} chars, cut at {cut} over the video. "
            "Make sure the cut lands after a clear hook or cliff")
    else:
        add("OVERLAY PREVIEW", "PASS", f"{len(first_line)} chars, fits cleanly inside {cut}-char overlay")

    concrete_hits = CONCRETE_RE.findall(window)
    add("HOOK IS CONCRETE", "PASS" if concrete_hits else "WARN",
        f"{len(concrete_hits)} number(s)/price(s)/name(s) inside the {cut}-char preview"
        + ("" if concrete_hits else " - nothing concrete visible before '... more'"))

    if len(tags) > HASHTAG_MAX:
        add("HASHTAGS", "FAIL",
            f"{len(tags)} tags, over the {HASHTAG_MIN}-{HASHTAG_MAX} niche cap. "
            "Tag stuffing blurs topic classification")
    elif dead_tags:
        add("HASHTAGS", "FAIL" if len(dead_tags) >= 2 or len(tags) == len(dead_tags) else "WARN",
            f"dead-weight tags found ({', '.join(dead_tags[:4])}). "
            "#fyp / #foryou / #viral / #xyzbca add zero search signal; swap for 3-5 niche topics")
    elif len(tags) == 0:
        add("HASHTAGS", "WARN",
            f"0 hashtags. Add {HASHTAG_MIN}-{HASHTAG_MAX} specific topic hashtags at the bottom for TikTok Search")
    elif len(tags) < HASHTAG_MIN:
        add("HASHTAGS", "PASS",
            f"{len(tags)} niche tag(s) ({' '.join(tags)}); {HASHTAG_MIN}-{HASHTAG_MAX} is the sweet spot")
    else:
        add("HASHTAGS", "PASS", f"{len(tags)} niche tags: {' '.join(tags)}")

    if not tags:
        add("TAG PLACEMENT", "PASS", "no tags to place")
    elif any(re.search(r"(?:^|\s)" + re.escape(t) + r"\b", window) for t in tags):
        add("TAG PLACEMENT", "WARN",
            "hashtag sits inside the visible ~100-char overlay box, eating preview space")
    else:
        add("TAG PLACEMENT", "PASS", "hashtags placed below the '... more' fold")

    add("LINKS", "WARN" if links else "PASS",
        f"{len(links)} URL(s) found — TikTok captions are NOT clickable. "
        "Point to your bio link (1,000+ followers) or pinned comment"
        if links else "no dead URLs in caption")

    if len(asks) == 1:
        add("ONE ASK", "PASS", f"one call to action: {asks[0]}")
    elif not asks:
        add("ONE ASK", "WARN", "no clear CTA detected. Pick one: save, share, keyword comment, or question")
    else:
        add("ONE ASK", "WARN", f"{len(asks)} asks ({', '.join(asks)}). Pick one so viewers act")

    density = len(emoji) * 100 / max(chars, 1)
    add("EMOJI", "WARN" if density > 4 else "PASS",
        f"{len(emoji)} emoji, {density:.1f} per 100 chars"
        + (" - cluttering the overlay box" if density > 4 else ""))

    if keywords:
        low = stripped.lower()
        found = [k for k in keywords if k.lower() in low]
        missing = [k for k in keywords if k.lower() not in low]
        in_preview = [k for k in found if k.lower() in window.lower()]
        status = "PASS" if not missing else ("WARN" if found else "FAIL")
        add("TIKTOK SEO", status,
            f"{len(found)}/{len(keywords)} search phrase(s) present"
            + (f", {len(in_preview)} in overlay preview" if found else "")
            + (f". Missing: {', '.join(missing)}" if missing else ""))

    fails = sum(1 for c in checks if c["status"] == "FAIL")
    warns = sum(1 for c in checks if c["status"] == "WARN")
    verdict = "FIX" if fails else ("REVIEW" if warns else "READY")

    return {
        "characters": chars,
        "limit": LIMIT,
        "truncate_at": cut,
        "visible": window,
        "truncated": truncated,
        "first_line_chars": len(first_line),
        "hashtags": tags,
        "dead_weight_tags": dead_tags,
        "mentions": mentions,
        "links": links,
        "emoji": len(emoji),
        "asks": asks,
        "checks": checks,
        "verdict": verdict,
    }


def render(a, out=sys.stdout):
    head = (f"TIKTOK CAPTION LINT  ·  {a['characters']} / {a['limit']} chars  ·  "
            f"{len(a['hashtags'])} hashtags  ·  {len(a['asks'])} ask(s)")
    print("\n" + head, file=out)
    print("=" * max(len(head), 66), file=out)
    render_box(a["visible"], a["truncated"], out=out)
    print("\n  Safe-zone note: keep burned-in video subtitles above bottom 350px so", file=out)
    print("  the overlay preview box never covers your spoken captions.", file=out)
    print("", file=out)
    for c in a["checks"]:
        print(f"  {c['status']:<5} {c['check']:<18} {c['detail']}", file=out)
    print("-" * max(len(head), 66), file=out)
    print(f"  VERDICT  {a['verdict']}\n", file=out)


def main():
    ap = argparse.ArgumentParser(description="Lint a TikTok caption for overlay preview and TikTok SEO.")
    ap.add_argument("input", nargs="?", default="-", help="caption file, or - for stdin")
    ap.add_argument("--truncate", type=int, default=TRUNCATE,
                    help=f"overlay preview cutoff before '... more' (default {TRUNCATE})")
    ap.add_argument("--keywords", default="", help="comma-separated TikTok Search phrases to check")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    raw = raw.lstrip("\ufeff")
    kws = [k for k in args.keywords.split(",") if k.strip()] if args.keywords else []
    a = analyse(raw, cut=args.truncate, keywords=kws)
    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        render(a)
    sys.exit(0 if a["verdict"] == "READY" else 1)


if __name__ == "__main__":
    main()
