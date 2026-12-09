---
name: tt-audit
description: >-
  Post-mortem on what you already posted using TikTok Studio analytics -
  2-second drop-off, full-watch completion %, average watch time vs video
  duration, shares, saves, search traffic share, and outlier multiple. Use when
  the user pastes TikTok Studio numbers or screenshots and asks "why did this
  TikTok flop", "read my TikTok analytics", "audit my TikTok account", or
  "what should I stop making".
---

# tt-audit

Every general TikTok rule in this pack is just a starting hypothesis. The
user's own **last 20 to 40 TikToks in TikTok Studio** are the ground truth.

## Input

Ask the user for whatever they can export or screenshot from **TikTok Studio**:
- Per-video summary (last 20-40 uploads): title/hook, duration, views, average
  watch time, watched full video (%), likes, comments, **shares**, **favorites/
  saves**, and new followers.
- Retention curves (especially the **0-2s drop-off cliff**) for their 3 best
  and 3 worst recent videos.
- Traffic source breakdown (**For You %**, **Search %**, **Following %**,
  **Profile %**).
- Also read `~/.gemini/config/tiktok/log.md` or `~/.claude/tiktok/log.md` if
  present so hook formula IDs from `hooks.json` map cleanly to outcomes.

Never ask for TikTok credentials or scrape the user's dashboard.

## The metrics that actually run TikTok

Ignore vanity Likes and raw views in isolation. Compute and rank on these:

| metric | formula / source | what it actually diagnoses |
| --- | --- | --- |
| **Outlier multiple** | `views / median views` (exclude pinned spikes when finding median) | Whether a post truly broke past the account's normal batch |
| **2-second retention** | % of viewers still watching at `0:02` on retention graph | **The hook grade.** Under ~55-60% at 2s usually kills FYF batch expansion early |
| **Watched full video %** | Straight from TikTok Studio | Whether the middle payoff held attention to the end |
| **Watch time vs duration** | `avg watch time / video length` | `>= 85%` is healthy on 20-40s clips; `> 100%` means loops/replays kicked in |
| **Shares per 1,000 views** | `(shares / views) * 1000` | #1 viral multiplier — viewers putting their social name on your clip |
| **Saves per 1,000 views** | `(favorites / views) * 1000` | Utility/reference signal (especially high on Photo Mode & checklists) |
| **Search traffic %** | % of views from TikTok Search | Compounding evergreen demand vs pure FYF lottery |
| **Follows per 1,000 views** | `(new followers / views) * 1000` | Whether the profile + Playlists converted cold traffic |

## Diagnose the bottleneck honestly

Separate these three distinct failures before prescribing fixes:

1. **Stuck at 200-350 views + steep drop before `0:02`:**
   This is a **Frame 0 / 2-second hook problem** (greeting, slow breath, static
   face, weak text placement, or unreadable hook). Fix via `/tt-video` and
   `hookscore.py`.
2. **Good 2-second hold (>65%), steep drop at `0:05-0:10`, low full-watch %:**
   This is a **pacing / middle-beat problem** (static shots > 3s, delayed
   payoff, or bait without receipts). Fix via `/tt-video` (`beats.py`) and
   Green Screen / B-roll swaps.
3. **High FYF views + low Follows per 1,000 views:**
   **Not a video problem — it is a profile problem.** Cold visitors tapped your
   name and left because your Bio, 3 Pinned videos, or topic clarity failed.
   Stop tweaking hooks and run `/tt-profile` immediately.

Check pattern dimensions across top 5 vs bottom 5 by outlier multiple:
- 2s retention gap
- Hook formula ID (`tt-video/hooks.json`)
- Format (Talking head vs Green Screen vs Photo Mode vs Stitch vs Reply-with-Video)
- Duration bucket (`<15s`, `15-30s`, `30-60s`, `60s+`)
- Search keyword presence in speech + caption
- Posting hour — **check last**, because it rarely explains a 10x spread.

State sample size and confidence honestly (30 videos supports a clear verdict;
6 videos is a noisy early signal).

## Output

```
TIKTOK STUDIO AUDIT  ·  28 videos  ·  Oct 1 - Nov 12  ·  median 2,900 views

TOP 5 BY OUTLIER MULTIPLE
  31.4x  #4  Green Screen   91,100 views  91% avg watch  38% full  14.2 shares/1k  18% Search
  14.8x  #1  Cost Confess   42,900 views  84% avg watch  31% full   9.5 shares/1k   6% Search
  ...

BOTTOM 5
   0.2x  #14 Numbered          580 views  36% avg watch  11% full   0.0 shares/1k   1% Search
  ...

WHAT TIKTOK STUDIO DATA SAYS
1. The 2-second drop-off separates everything: top 5 hold 69% at 0:02 vs 39% on bottom 5.
2. Green Screen receipts (4 videos) average 14.1x outlier vs 1.2x on bare talking-head tips.
3. Photo Mode checklists drive 26.4 saves/1k (4x higher than video), even at lower raw views.
4. Follows per 1k views sit at 1.1 across your top 3 FYF spikes — profile conversion is leaking
   (go run /tt-profile on your 80-char bio and top 3 pins).

STOP:   bare talking-head listicles with no visual proof on Frame 0.
DOUBLE: Green Screen receipt hooks + 1 weekly Photo Mode checklist.
NEXT:   update /tt-plan pillar rotation and run /tt-profile before your next upload.
```
