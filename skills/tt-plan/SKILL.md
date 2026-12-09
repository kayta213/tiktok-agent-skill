---
name: tt-plan
description: >-
  Build the weekly TikTok posting and engagement plan - search-keyword pillar
  rotation, video/Photo Mode/Stitch mix, Reply-with-Video slots, and daily
  comment rounds. Use when the user says "plan my TikTok week", "what should
  I post on TikTok", "TikTok content calendar", or wants a weekly schedule
  backed by their own swipe file and analytics.
---

# tt-plan

The weekly control room. Run once a week on the same day so recording stays
separate from planning.

## Read context first

Read whichever config directory exists (`~/.gemini/config/tiktok/` or
`~/.claude/tiktok/`):
- `voice.md` — niche, audience, positions, proof points, and search pillars.
- `swipe.md` — outlier formulas actually winning in their niche (`/tt-viral`).
- `log.md` — recent posts so themes and hook formulas do not repeat back-to-back.
- Findings from `/tt-audit` if run recently.

If none exist yet, ask one batched question for:
1. What they offer and who it helps.
2. Three core **TikTok Search keyword pillars** they want to own.
3. Three real events from this week (a client problem, a metric, a mistake,
   a screenshot, a question from comments).
4. Ten niche accounts worth commenting on.

## Weekly TikTok format & pillar mix

TikTok rewards consistent search-topic reinforcement plus format variety across
**4 to 7 uploads per week**:

| slot | format | purpose |
| --- | --- | --- |
| **2-3 Search / Teach videos** | `/tt-video` (Talking head / Green Screen) | Rotating across the user's 3 TikTok Search pillars |
| **1 Proof / Case Receipt** | `/tt-video` (Cost Confession or The Receipt) | Real number or screen recording that builds buyer trust |
| **1 Reply-with-Video** | `/tt-reply` -> `/tt-video` (#20 Verbatim Question) | Answering a real viewer comment from last week with a 15-30s clip |
| **1 Photo Mode carousel** | `/tt-photo` (`1080x1920`) | High-save checklist, teardown, or template for Bookmarks |
| **1 Stitch or Series part** (optional) | `/tt-stitch` or `/tt-series` | Timely niche claim pivot OR next `PART X/Y` Playlist episode |

Assign each slot a **specific angle**, a **target TikTok Search phrase**, the
**format**, and a **hook formula ID** from `tt-video/hooks.json`. Rotate the 3
search pillars so TikTok's topic classifier locks onto the account cleanly.

## Honest timing advice

Post when the user's target timezone is scrolling (typically morning commute,
lunch, or early evening local time). Say clearly: **the 2-second hook and full-watch
completion rate outweigh posting hour by 10x.** TikTok serves strong videos on
the For You feed and Search for days or weeks; obsessing over `7:14pm` vs
`7:30pm` is polishing the wrong lever.

## Daily engagement round (20 minutes before/after posting)

Build a list of 10 accounts (`5 reach` bigger niche accounts where early
comments catch Search/FYF spillover, `3 peers` at similar size, `2 potential
buyers/partners`) and hand them to `/tt-comment`. Plus reserve 15 minutes right
after posting to triage new comments via `/tt-reply` and flag the best
question for next week's **Reply-with-Video** slot.

## Output

```
TIKTOK PLAN  ·  WEEK OF SEP 15

PILLAR ROTATION:  [A] Freelance Contracts   [B] Client Pricing   [C] Notion Systems

MON  VIDEO     [A]  #1  Cost Confession    "The Rp 12jt clause missing from 90% of quotes"
                    Search: "kontrak freelancer"
TUE  PHOTO     [B]  Job B / 7 slides       "5 line-items clients never push back on"
                    Search: "cara harga jasa desain"
WED  REPLY-VID [A]  #20 Verbatim Question  Reply to @arin's comment on net-30 terms (15s)
THU  STITCH    [C]  #5  Stitch Pivot       3.5s clip on "hourly pricing" -> fixed-scope receipt
FRI  VIDEO     [B]  #10 The Receipt        "30 days quoting fixed packages: real close rate"
SAT  ENGAGE         20 min comment round + audit 2s retention on Mon/Wed uploads
SUN  VIDEO     [C]  #9  Time Collapse      "Proposal prep: 4 hours -> 15 minutes in Notion"

Say "write Monday" to script the hook, beat sheet, and caption.
```

Save the approved plan to `~/.gemini/config/tiktok/plan.md` or
`~/.claude/tiktok/plan.md`. Nothing is scheduled or auto-posted anywhere.
