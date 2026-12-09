---
name: tt-series
description: >-
  Design a multi-part TikTok series and TikTok Playlist binge architecture -
  standalone-value episodes, consistent PART X/Y cover branding, Search-indexed
  Playlist naming, and zero manipulative "part 2 coming never" bait. Use when
  the user wants to build a recurring TikTok series, organize Playlists, turn
  a big topic into numbered episodes, or increase multi-video binge sessions.
---

# tt-series

Turns a deep topic, recurring experiment, or multi-step framework into a
bingeable TikTok series and Playlist structure without ruining For You feed
distribution on individual episodes.

## Read context first

Read `~/.gemini/config/tiktok/voice.md` or `~/.claude/tiktok/voice.md`, plus
`swipe.md` and `log.md` in the same folder if present. Never invent metrics —
use `{{your number}}` if proof is missing.

## The #1 rule of TikTok series: zero hostage-taking

Manipulative `"part 2 coming when this hits 10k likes"` or chopping one
30-second answer into two 15-second halves kills trust and causes viewer drop-off
on Part 2 because the For You feed distributes **each video independently** to
cold strangers.

**Every episode must deliver complete standalone value AND naturally invite the
binge.**

- Never open Part 2 with *"If you saw Part 1..."* or *"Welcome back to Part 2"*.
- Open Part 2 with a 1.5-second self-contained hook that states the specific
  sub-problem + gives its complete payoff inside that episode.
- Only split a topic into a series when **each part holds a distinct step,
  receipt, tool, or case study** worth 25-60 seconds on its own.

## Series & TikTok Playlist architecture

1. **Playlist Title = Real Search Query.**
   Instead of `"Series 1"` or `"My Tips"`, name the Creator Playlist what
   viewers actually type into TikTok Search (e.g., `"Freelance Contract Fixes"`,
   `"Belajar Excel Kerja"`, `"30-Day Cold Outreach Test"`).
   *(Honest platform note: TikTok Creator Playlists unlock progressively once
   accounts reach Creator Playlist eligibility thresholds, typically around 10k
   followers or selected creator tiers. If the user does not see Playlists yet,
   build the exact `PART X/Y` cover branding + pinned-comment navigation now so
   it snaps cleanly into a Playlist the day the button unlocks.)*
2. **Consistent `PART X/Y` branding.**
   - Place a compact high-contrast pill badge (`PART 1/5`, `PART 2/5`) at a
     fixed coordinate inside the safe zone (`x: 70, y: 240`, clear of top tabs).
   - Keep the central 3-5 word grid cover title centered inside the ~3:4 profile
     grid crop (`tt-profile`).
   - Match the same visual colour/badge across the series so visitors scanning
     the profile grid spot the whole arc in half a second.
3. **Episode roles across a 4-to-6 part arc:**
   - **Part 1 (Anchor):** Broadest pain + big proof receipt + clear promise of
     what the next parts cover. Pin Part 1 if it converts cold traffic well.
   - **Parts 2 to N-1 (Deep dives):** One self-contained mechanism, mistake, or
     receipt per video. End by mentioning what the next part tackles (e.g.
     *"Tomorrow's Part 3 shows the exact pricing email I used after that"* —
     only if you actually intend to upload Part 3!).
   - **Final Part (System / Conversion):** Ties the pieces together, directs
     viewers to the full Playlist at the top of the profile, and runs one clear
     conversion CTA.

## Workflow

1. Inspect the topic and check whether it genuinely needs 3-6 parts (if it is
   one 30-second video, tell the user honestly and hand to `/tt-video`).
2. Map each episode with:
   - `PART X/Y` badge + centered grid cover text (<= 5 words)
   - Chosen hook formula ID from `tt-video/hooks.json` (vary formulas across parts)
   - Standalone 2-second hook line (scored via `tt-video/hookscore.py`)
   - One concrete payoff delivered inside that episode
   - Next-part bridge + pinned-comment navigation line
3. Run all spoken hooks and cover text through `/tt-human`.
4. Draft Episode 1 in full via `/tt-video` only after the user approves the arc.

## Output format

```
TIKTOK SERIES ARCHITECTURE  ·  Playlist: "Freelance Contract Fixes" (4 parts)

PART 1/4  [Pinned Anchor]  Formula #1 Cost Confession
  Cover:   PART 1/4: THE $4,800 CLAUSE
  Hook:    "$4,800 is what skipping one contract line cost me." (84 STRONG)
  Payoff:  Exact "payment on delivery" sentence to paste today.

PART 2/4  Formula #11 Wrong Way, Right Way
  Cover:   PART 2/4: REVISION CAPS
  Hook:    "Unlimited revisions killed two months of my margin." (81 STRONG)
  Payoff:  How to word a 2-round revision cap + paid overage rate.

PART 3/4  Formula #13 The Steal
  Cover:   PART 3/4: KILL FEE SCRIPT
  Hook:    "Steal this 3-line kill fee before a client ghosts." (79 STRONG)
  Payoff:  Screenshot-ready 50% upfront + cancellation clause.

PART 4/4  Formula #10 The Receipt
  Cover:   PART 4/4: 90 DAYS AFTER
  Hook:    "I used these 3 clauses for 90 days. Zero unpaid invoices." (82 STRONG)
  Payoff:  Full stack recap + point viewers to the Playlist top of profile.

Reply "draft part 1" to generate the timed beat sheet via /tt-video.
```

Nothing is scheduled or posted automatically.
