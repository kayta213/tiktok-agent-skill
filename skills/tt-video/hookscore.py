#!/usr/bin/env python3
"""
hookscore.py - score the first line of a TikTok on the five properties that
survive TikTok's 1.5-2.0 second For You scroll-past window, and rank options.

What this is:  five local heuristics computed on your machine from text alone.
They measure whether the hook fits TikTok's fast swipe threshold (5-10 words),
carries a concrete marker (digits, $ or Rp prices, proper nouns, spoken numbers),
puts something at stake (EN + Indonesian tension markers), frontloads the
payload, and aims directly at a viewer.

What this is NOT:  a view predictor. No text scorer can predict which of two
decent hooks will travel, because TikTok distribution depends on Frame 0 motion,
audio, lighting, edit pace, and the live For You test batch. Use this to kill
weak greetings, wait-bait, and abstract lines before you hit record, then
trust your 2-second retention graph in TikTok Studio.

Each check returns 0 to 100. Higher is better.

Usage
  python3 hookscore.py hooks.txt
  python3 hookscore.py --hook "I lost $4,800 because of one missing contract line."
  python3 hookscore.py --hook "Jangan pasang #fyp kalau kamu jualan jasa Rp 500rb."
  pbpaste | python3 hookscore.py -
  python3 hookscore.py hooks.txt --json
"""

import argparse
import json
import re
import statistics
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

WPM = 175.0
WORDS_PER_SEC = WPM / 60.0

WORD_RE = re.compile(r"[A-Za-z0-9$%'’-]+")
NUMBER_RE = re.compile(
    r"(?:\$|rp\.?\s?)\d[\d.,]*(?:\s?(?:rb|jt|k|m|b|ribu|juta|miliar))?"
    r"|\b\d[\d.,]*\s?(?:%|rb\b|jt\b|k\b|x\b|ribu\b|juta\b|miliar\b|persen\b"
    r"|s\b|sec\b|secs\b|seconds?\b|detik\b|mins?\b|minutes?\b|menit\b"
    r"|hrs?\b|hours?\b|jam\b|days?\b|hari\b|weeks?\b|minggu\b"
    r"|months?\b|bulan\b|years?\b|tahun\b)?",
    re.IGNORECASE,
)
# Matches mid-sentence capitalized names/brands (3+ chars, including TikTok, CapCut, Tokopedia)
# while ignoring ALL-CAPS words and currency codes like Rp.
PROPER_RE = re.compile(r"(?<![.!?]\s)(?<!^)\b(?!(?:Rp|Idr|Usd)\b)[A-Z][A-Za-z]*[a-z][A-Za-z]+\b")
HASHTAG_RE = re.compile(r"(?:^|\s)#\w+")
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF☀-➿]")

SPOKEN_NUMBERS = {
    # English spoken quantities ("one" omitted as frequent filler)
    "zero", "two", "three", "four", "five", "six", "seven", "eight", "nine",
    "ten", "eleven", "twelve", "fifteen", "twenty", "thirty", "forty", "fifty",
    "sixty", "seventy", "eighty", "ninety", "hundred", "thousand", "million",
    "billion", "dozen", "half", "twice", "triple",
    # Indonesian spoken quantities ("satu" omitted like "one")
    "nol", "dua", "tiga", "empat", "lima", "enam", "tujuh", "delapan",
    "sembilan", "sepuluh", "sebelas", "puluhan", "ratusan", "seratus",
    "ribu", "ribuan", "seribu", "juta", "jutaan", "sejuta", "miliar",
    "setengah", "separuh",
}

MONEY_WORDS = {
    "dollars", "dollar", "bucks", "grand", "percent", "cents",
    "millionaire", "billionaire", "revenue", "profit", "salary", "rent",
    "rupiah", "persen", "perak", "gaji", "omzet", "omset", "modal",
    "harga", "biaya", "cuan",
}

STAKES = {
    # English tension, loss, negation, contradiction
    "stop", "never", "wrong", "mistake", "mistakes", "lost", "lose", "losing",
    "cost", "costs", "broke", "broken", "failed", "failure", "fail", "nobody",
    "no", "not", "don't", "dont", "doesn't", "didn't", "can't", "won't",
    "quit", "quitting", "fired", "deleted", "delete", "killed", "kills", "kill",
    "replaced", "replaces", "cut", "beat", "free", "paid", "charged", "hired",
    "saved", "first", "banned", "illegal", "worst", "hate", "hated", "wasted",
    "waste", "scam", "lie", "lied", "lying", "truth", "secret", "hidden",
    "stole", "stolen", "before", "until", "instead", "but", "except", "unless",
    "problem", "risk", "danger", "warning", "regret", "wish", "should",
    "shouldn't", "still", "already", "only", "without", "versus", "vs",
    "actually",
    # Indonesian tension, cost, warning, negation
    "jangan", "berhenti", "henti", "rugi", "gratis", "hemat", "salah",
    "gagal", "rahasia", "bocor", "kena", "hilang", "habis", "terbongkar",
    "boncos", "jeblok", "batal", "nyesel", "menyesal", "bahaya", "awas",
    "ternyata", "padahal", "bukan", "nggak", "gak", "enggak", "tidak", "tak",
    "tanpa", "telat", "pecat", "dipecat", "blokir", "diblokir", "hancur",
    "ancur", "boros", "mahal", "murah", "cuma", "fatal", "tipu", "bohong",
}

WEAK_OPENERS = [
    "so", "ok", "okay", "hey", "hi", "hello", "guys", "yo", "alright",
    "welcome", "today", "basically", "honestly", "look", "listen", "um",
    "just", "let", "lets", "let's", "i wanted", "i want", "one of",
    "have you", "did you", "do you", "are you", "in this", "in today",
    "the thing", "a lot", "there is", "there are", "this is", "it is",
    "as a", "when it", "if you've", "you know",
    # Indonesian weak openers
    "halo", "hai", "teman-teman", "temen-temen", "jadi", "oke", "nah",
    "sebenarnya", "jujur", "hari ini", "di video", "kali ini", "aku mau",
    "saya mau", "gua mau", "gue mau", "tahu gak", "tau gak", "pernah gak",
]

IMPERATIVES = {
    "stop", "steal", "copy", "delete", "try", "watch", "read", "save",
    "use", "build", "make", "write", "send", "take", "start", "quit",
    "never", "always", "don't", "dont", "do", "put", "run", "check",
    "jangan", "berhenti", "henti", "hapus", "pakai", "coba", "simpan",
    "tonton", "lihat", "cek", "baca", "tiru", "ambil", "ganti", "hindari",
    "awas", "buang", "potong",
}

DEALBREAKERS = [
    (re.compile(r"(?i)\b(?:wait|watch)\s+(?:till|until)\s+the\s+end\b|\btonton\s+sampai\s+(?:habis|selesai)\b"),
     "Uses \"wait/watch till the end\" bait. Earn second 3 with tension, not begging."),
    (re.compile(r"(?i)\b(?:part\s*2|pt\.?\s*2)\s+(?:in\s+(?:my\s+)?bio|on\s+my\s+page)\b|\b(?:cek\s+bio\s+(?:buat|untuk)\s+part\s*2|lanjut\s+part\s*2)\b"),
     "\"Part 2 in bio\" bait kills completion and triggers negative comments."),
    (re.compile(r"(?i)^\s*(?:stop scrolling|don'?t scroll|jangan scroll|wait[,.]? don'?t scroll)"),
     "Opens with \"stop scrolling / don't scroll\". Asking for attention proves the line has not earned it."),
    (re.compile(r"(?i)\b(?:in (?:this|today'?s) (?:video|tiktok)|i'?m going to show you|i'?ll show you how|di video kali ini|kali ini (?:aku|saya|gue|gua) mau)\b"),
     "Video preamble. Cut the throat-clearing and start directly on the payoff."),
    (re.compile(r"(?i)^\s*(?:hey |hi |hello |what'?s up |welcome |halo (?:guys|semua|teman|temen)|hai (?:guys|semua|teman|temen))"),
     "Greeting opener. Nobody on the For You feed stops to be greeted."),
    (HASHTAG_RE,
     "Hashtag in the hook. Hashtags belong at the end of the caption, never in the hook."),
    (EMOJI_RE,
     "Emoji in the hook. On-screen hook text at 1.5s read speed has room for words, not emojis."),
]


def clamp(n):
    return max(0.0, min(100.0, n))


def words(text):
    # Collapse thousand separators ("18,000", "1.500.000") so numbers count as one spoken unit.
    cleaned = re.sub(r"(?<=\d)[.,](?=\d{3}\b)", "", text)
    return WORD_RE.findall(cleaned)


def check_length(text):
    """A TikTok hook must land inside the 1.5-2.0s scroll-past window (5-10 words)."""
    w = words(text)
    n = len(w)
    secs = n / WORDS_PER_SEC
    chars = len(text.strip())
    if 5 <= n <= 10:
        score = 100.0
    elif n < 5:
        score = clamp(100 - (5 - n) * 20)
    else:
        score = clamp(100 - (n - 10) * 12)
    if chars > 55:
        score -= 12
    return clamp(score), f"{n} words, {chars} chars, ~{secs:.1f}s spoken at {int(WPM)} wpm (want 5-10 words)"


def check_specificity(text):
    """Digits, $ or Rp prices, proper nouns, and spoken quantities."""
    nums = [n.strip() for n in NUMBER_RE.findall(text) if n.strip()]
    stripped_nums = NUMBER_RE.sub(" ", text)
    propers = set(PROPER_RE.findall(stripped_nums))
    low = [w.lower().strip("'’") for w in words(stripped_nums)]
    spoken = [w for w in low if w in SPOKEN_NUMBERS or w in MONEY_WORDS]
    hits = len(nums) + len(propers) + len(spoken)
    score = 15.0 if hits == 0 else clamp(45 + hits * 30)
    found = ", ".join(nums[:2] + sorted(propers)[:2] + spoken[:2])
    return score, (f"{hits} concrete marker(s)" + (f": {found}" if found else
                   " - no number, no price, no name, nothing checkable"))


def check_stakes(text):
    """Tension, loss, contradiction, or cost (EN + Indonesian)."""
    w = [x.lower().strip("'’") for x in words(text)]
    hits = [x for x in w if x in STAKES]
    markers = sorted(set(hits))
    if re.search(r"(?:\$|rp\.?\s?)\d|\b\d[\d.,]*\s?(?:rb|jt|ribu|juta)\b", text, re.IGNORECASE):
        if "a price" not in markers:
            markers.append("a price")
    n = len(markers)
    score = {0: 20.0, 1: 70.0}.get(n, 100.0)
    detail = f"{n} tension marker(s)" + (f": {', '.join(markers[:4])}" if markers else
                                         " - nothing is at stake in this line")
    return clamp(score), detail


def check_frontload(text):
    """Payload must hit in the first four words before the thumb moves."""
    w = words(text)
    if not w:
        return 0.0, "empty"
    low = [x.lower().strip("'’") for x in w]
    opener = " ".join(low[:2])
    penalty = 0
    hit_opener = None
    for weak in WEAK_OPENERS:
        if opener.startswith(weak + " ") or opener == weak or low[0] == weak:
            penalty, hit_opener = 30, weak
            break
    payload = None
    for i, token in enumerate(low):
        if (token in STAKES or token in SPOKEN_NUMBERS or token in MONEY_WORDS
                or NUMBER_RE.match(w[i]) or (i and PROPER_RE.match(w[i]))):
            payload = i
            break
    if payload is None:
        base = 30.0
        where = "no payload word anywhere in the line"
    elif payload <= 3:
        base = 100.0
        where = f"payload at word {payload + 1}"
    elif payload <= 6:
        base = 70.0
        where = f"payload at word {payload + 1}, move closer to word 1"
    else:
        base = 40.0
        where = f"payload at word {payload + 1}, way past the 2s cutoff"
    detail = where + (f"; weak opener \"{hit_opener}\"" if hit_opener else "")
    return clamp(base - penalty), detail


def check_address(text):
    """Aimed directly at the viewer (EN + Indonesian), imperative, or first-person."""
    low = text.lower()
    w = [x.lower().strip("'’") for x in words(text)]
    if re.search(r"\b(you|your|you're|youre|yourself|kamu|kalian|lu|lo|elu|anda|mu)\b", low):
        return 100.0, "speaks directly to the viewer"
    if w and w[0] in IMPERATIVES:
        return 90.0, f"imperative opener (\"{w[0]}\")"
    if re.search(r"\b(i|my|me|we|our|aku|gue|gua|gw|saya|kita|kami|ku)\b", low):
        return 70.0, "first person, no viewer named"
    return 35.0, "third person, nobody in the room"


CHECKS = ["LENGTH", "SPECIFICITY", "STAKES", "FRONTLOAD", "ADDRESS"]


def run(text):
    results = {
        "LENGTH": check_length(text),
        "SPECIFICITY": check_specificity(text),
        "STAKES": check_stakes(text),
        "FRONTLOAD": check_frontload(text),
        "ADDRESS": check_address(text),
    }
    flags = [msg for pattern, msg in DEALBREAKERS if pattern.search(text)]
    scores = [results[c][0] for c in CHECKS]
    overall = statistics.mean(scores) * 0.6 + min(scores) * 0.4 - len(flags) * 25
    overall = clamp(overall)
    verdict = "STRONG" if overall >= 70 and min(scores) >= 55 and not flags else (
        "OK" if overall >= 50 else "WEAK")
    return results, overall, verdict, flags


def bar(score, width=24):
    filled = round(score / 100 * width)
    return "#" * filled + "." * (width - filled)


def render_one(text, results, overall, verdict, flags, out=sys.stdout):
    print("\nTIKTOK HOOK SCORE", file=out)
    print("=" * 66, file=out)
    print(f"  \"{text.strip()}\"\n", file=out)
    for name in CHECKS:
        score, detail = results[name]
        print(f"  {name:<13} {bar(score)} {score:5.1f}", file=out)
        print(f"  {'':<13} {detail}", file=out)
    print("-" * 66, file=out)
    print(f"  {'HOOK SCORE':<13} {bar(overall)} {overall:5.1f}   {verdict}", file=out)
    for f in flags:
        print(f"\n  DEALBREAKER  {f}", file=out)
    if verdict != "STRONG":
        weakest = min(CHECKS, key=lambda c: results[c][0])
        if results[weakest][0] < 100:
            print(f"\n  Weakest property: {weakest}. Fix that one and re-run.", file=out)
    print("", file=out)


def render_table(rows, out=sys.stdout):
    print("\nTIKTOK HOOK RANKING\n" + "=" * 78, file=out)
    for i, r in enumerate(rows, 1):
        mark = "->" if i == 1 else "  "
        hook = r["hook"] if len(r["hook"]) <= 62 else r["hook"][:59] + "..."
        print(f"{mark} {r['score']:5.1f} {r['verdict']:<7} {hook}", file=out)
        w_score = r["checks"][r["weakest"]]["score"]
        if w_score < 100:
            print(f"        weakest: {r['weakest']} ({w_score:.0f})", file=out)
        for f in r["flags"]:
            print(f"        dealbreaker: {f}", file=out)
    print("\nShoot the top one. If the top one is under 50, rewrite before recording.\n",
          file=out)


def main():
    ap = argparse.ArgumentParser(description="Score a TikTok hook on five properties.")
    ap.add_argument("input", nargs="?", default="-", help="file with one hook per line, or -")
    ap.add_argument("--hook", help="score a single hook given on the command line")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    if args.hook:
        lines = [args.hook.lstrip("\ufeff")]
    else:
        raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
        raw = raw.lstrip("\ufeff")
        lines = [line.strip() for line in raw.splitlines() if line.strip()]
    if not lines:
        print("nothing to score", file=sys.stderr)
        sys.exit(2)

    payload = []
    for line in lines:
        results, overall, verdict, flags = run(line)
        payload.append({
            "hook": line,
            "checks": {k: {"score": round(v[0], 1), "detail": v[1]} for k, v in results.items()},
            "weakest": min(CHECKS, key=lambda c: results[c][0]),
            "flags": flags,
            "score": round(overall, 1),
            "verdict": verdict,
        })

    if args.json:
        print(json.dumps(payload if len(payload) > 1 else payload[0], indent=2, ensure_ascii=False))
        return

    if len(payload) == 1:
        results, overall, verdict, flags = run(lines[0])
        render_one(lines[0], results, overall, verdict, flags)
    else:
        render_table(sorted(payload, key=lambda r: (1 if r["flags"] else 0, -r["score"])))

    sys.exit(0 if max(p["score"] for p in payload) >= 70 else 1)


if __name__ == "__main__":
    main()
