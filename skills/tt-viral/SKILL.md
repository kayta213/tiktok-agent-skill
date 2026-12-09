---
name: tt-viral
description: >-
  Find and reverse-engineer TikTok videos that are actually outperforming their
  own accounts in the user's niche, rank them by outlier multiple (plus
  completion and share rate when available), classify each hook against the 26
  formulas, and write a reusable swipe.md. Use when the user says "find viral
  tiktoks", "what's working on TikTok right now", "reverse engineer this
  account", "build me a TikTok swipe file", or asks what hooks to shoot next
  without evidence.
---

# tt-viral

The research skill. Run it monthly or before planning a new pillar. Formulas
shift slowly, and real outlier data beats guesswork.

One tool lives in this folder and runs locally on tab-separated captures:

```bash
python3 swipe.py captured.tsv --out ~/.gemini/config/tiktok/swipe.md
# or for Claude Code config folder:
python3 swipe.py captured.tsv --out ~/.claude/tiktok/swipe.md
```

## Why outlier multiple beats raw views on TikTok

Because TikTok tests every video on the For You feed, a single big view count
still means nothing without the creator's baseline: a 1,500,000-follower
creator pulling 150,000 views underperformed their baseline (`0.1x` or flat),
while a 3,000-follower creator with a 2,400 median pulling 180,000 views found
a repeatable hook or visual pattern (`75.0x`).

`swipe.py` ranks rows by **views / account median** (falling back to
`views / followers` only when median is missing), scores each hook via
`tt-video/hookscore.py`, matches the hook formula from `tt-video/hooks.json`,
and compares the top third against the bottom third — including `completion`
and `share_rate` when those columns are provided.

## Step 1: pick 6 to 12 accounts

Ask the user for 6-12 TikTok accounts (or suggest candidates and get approval):
- **4 direct peers** — same topic, similar buyer, slightly ahead in reach.
- **4 adjacent creators** — different niche, same audience stage or price point
  (best source of fresh hook shapes before your niche copies them).
- **2-4 larger benchmarks** — for hook structure and pacing only, never for
  copying tone or frequency.

Also ask the user to open their own **TikTok Favorites / Saved videos**: it is
already pre-filtered by what actually caught their attention.

## Step 2: collect at human speed (never scrape)

Read profiles manually or alongside the user in their own open browser session,
or ask the user to paste 12-40 rows.

**Hard rules:**
- **Never ask for a TikTok password and never log in on the user's behalf.**
- **Never scrape at scale or run automated crawlers.** Automated collection
  violates TikTok's Terms of Service and triggers rate-limits or account flags.
  Ten accounts, a dozen recent non-pinned videos each, read at human pace.
- **Copy the structure, never the script.** Attribute every entry in `swipe.md`
  to the original `@handle`.

Capture these columns in a TSV file (skip pinned outliers when estimating each
account's `median` over their last 10-12 uploads):

| column | required | notes |
| --- | --- | --- |
| `account` | yes | `@handle` |
| `followers` | yes | profile count |
| `median` | preferred | middle view count of last ~12 non-pinned uploads |
| `views` | yes | view count on this video |
| `hook` | yes | exact first spoken or Frame-0 text line, unedited |
| `completion` | optional | if public/shared (e.g. `44%`) |
| `shares` | optional | share count visible on the right rail |

## Step 3: rank and classify

```bash
python3 swipe.py captured.tsv --out ~/.gemini/config/tiktok/swipe.md
```

(Save to `~/.claude/tiktok/swipe.md` if that is the user's active config path.)

## Step 4: read the signal honestly

Report three things from `swipe.py` output:
1. **Top over-indexing formulas** — which hook shapes dominate the top third
   vs the bottom third.
2. **Structural split** — median hook score, hook word count, and share rate
   (when captured) between top third and bottom third.
3. **Unclassified hooks** — inspect these by hand. Repeating patterns that did
   not match `hooks.json` are where a new niche-specific hook formula lives.

State sample confidence plainly: 35-45 videos across 6+ accounts shows a real
pattern; 8-12 videos is only an initial hypothesis.

## Step 5: turn top formulas into shootable ideas

For the top 2-3 formulas, propose original angles built strictly from the
user's own `voice.md` proof points (or flag `{{your number}}`) and hand the
chosen formula directly to `/tt-video`.

Never auto-post, like, follow, or message anyone from this workflow.
