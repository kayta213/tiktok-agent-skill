#!/usr/bin/env python3
"""
swipe.py - rank collected TikToks by outlier multiple over each account's own
median (or followers), classify hook formulas, and write a swipe file.

Raw views lie on TikTok just like everywhere else: a 1.5M-follower creator doing
200,000 views had an average upload, while a 3,000-follower creator hitting
200,000 views found a repeatable structure.

Input is a tab-separated file with a header row:

    account    followers    median    views     hook    completion    shares
    @someone   14000        4200      198000    POV: you hit 80k views with 0 clicks    41%    1840

`median` (typical recent views across the account's last ~12 non-pinned videos)
is the preferred baseline. `completion` and `shares` are optional columns.

Usage
  python3 swipe.py captured.tsv
  python3 swipe.py captured.tsv --out swipe.md
  python3 swipe.py captured.tsv --out ~/.gemini/config/tiktok/swipe.md
  python3 swipe.py captured.tsv --json
"""

import argparse
import json
import os
import re
import statistics
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
HOOKS = os.path.join(HERE, "..", "tt-video", "hooks.json")
WORD_RE = re.compile(r"[A-Za-z0-9$%'’-]+")

try:
    sys.path.insert(0, os.path.join(HERE, "..", "tt-video"))
    from hookscore import run as score_hook  # noqa: E402
except Exception:
    score_hook = None


def load_formulas(path):
    try:
        with open(path, encoding="utf-8") as fh:
            d = json.load(fh)
    except Exception:
        return None
    by_id = {h["id"]: h for h in d["hooks"]}
    order = d.get("classify_order") or sorted(by_id)
    return [
        (by_id[i]["id"], by_id[i]["name"], re.compile(by_id[i]["match"], re.IGNORECASE))
        for i in order
        if i in by_id
    ]


def classify(hook, formulas):
    if not formulas:
        return None, "unclassified"
    for fid, name, pattern in formulas:
        if pattern.search(hook):
            return fid, name
    return None, "unclassified"


def parse_count(raw):
    s = (raw or "").strip().lower().replace(",", "").replace(" ", "")
    if not s:
        return None
    mult = 1
    for suffix, factor in (("rb", 1_000), ("ribu", 1_000), ("k", 1_000),
                           ("jt", 1_000_000), ("juta", 1_000_000), ("m", 1_000_000),
                           ("b", 1_000_000_000)):
        if s.endswith(suffix):
            mult = factor
            s = s[:-len(suffix)]
            break
    try:
        return int(round(float(s) * mult))
    except ValueError:
        digits = re.sub(r"[^\d]", "", raw or "")
        return int(digits) if digits else None


def parse_percent(raw):
    s = (raw or "").strip()
    if not s:
        return None
    has_pct = "%" in s
    num_str = re.sub(r"[^0-9.]", "", s)
    if not num_str:
        return None
    try:
        val = float(num_str)
    except ValueError:
        return None
    if not has_pct and 0 < val <= 1.0:
        val *= 100.0
    return round(val, 1)


def read_rows(path):
    raw = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
    raw = raw.lstrip("\ufeff")
    lines = [l for l in raw.splitlines() if l.strip() and not l.lstrip().startswith("#")]
    if not lines:
        return []
    head = [c.strip().lower() for c in lines[0].split("\t")]
    if "views" in head and "hook" in head:
        cols, body = head, lines[1:]
    else:
        cols, body = ["account", "followers", "median", "views", "hook"], lines
    rows = []
    for line in body:
        cells = line.split("\t")
        if len(cells) < len(cols):
            cells += [""] * (len(cols) - len(cells))
        r = dict(zip(cols, [c.strip() for c in cells]))
        views = parse_count(r.get("views", ""))
        if not views or not r.get("hook"):
            continue
        r["views"] = views
        for k in ("followers", "median", "shares"):
            if k in r:
                r[k] = parse_count(r.get(k, ""))
        if "completion" in r:
            r["completion"] = parse_percent(r.get("completion", ""))
        rows.append(r)
    return rows


def analyse(rows, formulas):
    used_median = any(r.get("median") for r in rows)
    for r in rows:
        base = r.get("median") or r.get("followers") or 0
        r["baseline"] = base
        r["outlier"] = round(r["views"] / base, 2) if base else None
        r["formula_id"], r["formula"] = classify(r["hook"], formulas)
        r["words"] = len(WORD_RE.findall(r["hook"]))
        if r.get("shares") is not None and r["views"]:
            r["share_rate"] = round(r["shares"] * 100 / r["views"], 2)
        else:
            r["share_rate"] = None
        if score_hook:
            _, overall, verdict, _ = score_hook(r["hook"])
            r["hook_score"], r["hook_verdict"] = round(overall, 1), verdict
        else:
            r["hook_score"], r["hook_verdict"] = None, None

    ranked = sorted(rows, key=lambda r: -(r["outlier"] or 0))
    third = max(1, len(ranked) // 3)
    top, bottom = ranked[:third], ranked[-third:]

    def med(items, key):
        vals = [i[key] for i in items if i.get(key) is not None]
        return round(statistics.median(vals), 1) if vals else None

    counts = {}
    for r in top:
        counts[r["formula"]] = counts.get(r["formula"], 0) + 1

    return {
        "baseline": "account median" if used_median else "follower count",
        "n": len(ranked),
        "accounts": len({r.get("account", "") for r in ranked if r.get("account")}),
        "videos": ranked,
        "top_formulas": sorted(counts.items(), key=lambda kv: -kv[1]),
        "top_hook_score": med(top, "hook_score"),
        "bottom_hook_score": med(bottom, "hook_score"),
        "top_words": med(top, "words"),
        "bottom_words": med(bottom, "words"),
        "top_completion": med(top, "completion"),
        "bottom_completion": med(bottom, "completion"),
        "top_share_rate": med(top, "share_rate"),
        "bottom_share_rate": med(bottom, "share_rate"),
        "unclassified": sum(1 for r in ranked if r["formula"] == "unclassified"),
    }


def render(a, out=sys.stdout):
    head = (f"TIKTOK SWIPE FILE  ·  {a['n']} videos  ·  {a['accounts']} accounts  ·  "
            f"baseline: {a['baseline']}")
    print("\n" + head, file=out)
    print("=" * max(len(head), 82), file=out)
    for r in a["videos"]:
        mult = f"{r['outlier']:.1f}x" if r["outlier"] else "   ?"
        score = f"{r['hook_score']:.0f}" if r["hook_score"] is not None else " -"
        fid = f"#{r['formula_id']:<2}" if r["formula_id"] else "-  "
        extras = []
        if r.get("completion") is not None:
            extras.append(f"comp {r['completion']:.0f}%")
        if r.get("shares") is not None:
            extras.append(f"shares {r['shares']:,}")
        extra_str = f"  ({', '.join(extras)})" if extras else ""
        print(f"  {mult:>7}  hook {score:>3}  {fid} {r['formula'][:24]:<24} "
              f"{r.get('account', '')[:16]:<16} {r['views']:>9,}{extra_str}", file=out)
        print(f"           \"{r['hook'][:96]}\"", file=out)
    print("-" * max(len(head), 82), file=out)
    print("WHAT IS WORKING IN THIS BATCH", file=out)
    if a["top_formulas"]:
        print("  top third by outlier:  "
              + ", ".join(f"{n} x{c}" for n, c in a["top_formulas"][:4]), file=out)
    if a["top_hook_score"] is not None:
        print(f"  median hook score:     top {a['top_hook_score']:.0f}  "
              f"vs bottom {a['bottom_hook_score']:.0f}", file=out)
    print(f"  median hook length:    top {a['top_words']} words  "
          f"vs bottom {a['bottom_words']} words", file=out)
    if a["top_completion"] is not None:
        print(f"  median completion:     top {a['top_completion']:.1f}%  "
              f"vs bottom {a['bottom_completion'] if a['bottom_completion'] is not None else '?'}%", file=out)
    if a["top_share_rate"] is not None:
        bot_sr = f"{a['bottom_share_rate']:.2f}%" if a["bottom_share_rate"] is not None else "?"
        print(f"  median share rate:     top {a['top_share_rate']:.2f}%  "
              f"vs bottom {bot_sr}", file=out)
    print(f"  unclassified:          {a['unclassified']} of {a['n']}. Read those manually — "
          "new hook patterns live there.", file=out)
    print("\n  A small hand-collected batch is a lead, not proof. Collect 30-40 videos across\n"
          "  6-10 accounts before betting your calendar on one formula.\n", file=out)


def to_markdown(a):
    lines = [
        "# TikTok Swipe File",
        "",
        f"{a['n']} videos across {a['accounts']} accounts. Ranked by multiple over {a['baseline']}.",
        "",
    ]
    for r in a["videos"]:
        mult = f"{r['outlier']:.1f}x" if r["outlier"] else "?"
        lines.append(f"## {mult}  {r['formula']}  ({r.get('account', '')})")
        lines.append(f"- views: {r['views']:,}  baseline: {r['baseline']:,}")
        lines.append(f"- hook score: {r['hook_score']} ({r['hook_verdict']})  words: {r['words']}")
        if r.get("completion") is not None:
            lines.append(f"- completion: {r['completion']}%")
        if r.get("shares") is not None:
            lines.append(f"- shares: {r['shares']:,} ({r['share_rate']}% share rate)")
        lines.append(f"- hook: \"{r['hook']}\"")
        lines.append("")
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description="Rank collected TikToks by outlier multiple.")
    ap.add_argument("input", nargs="?", default="-", help="TSV file, or - for stdin")
    ap.add_argument("--hooks", default=HOOKS, help="path to tt-video/hooks.json")
    ap.add_argument("--out", help="write the swipe file as markdown to this path")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    rows = read_rows(args.input)
    if not rows:
        print("no usable rows. Need a tab-separated file with at least views and hook.",
              file=sys.stderr)
        sys.exit(2)
    formulas = load_formulas(args.hooks)
    a = analyse(rows, formulas)
    if not formulas:
        print("note: hooks.json not found, formulas not named. Pass --hooks.", file=sys.stderr)
    if score_hook is None:
        print("note: hookscore.py not importable, hook scores skipped.", file=sys.stderr)

    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        render(a)

    if args.out:
        path = os.path.expanduser(args.out)
        parent = os.path.dirname(os.path.abspath(path))
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(to_markdown(a))
        print(f"wrote {path}", file=sys.stderr)


if __name__ == "__main__":
    main()
