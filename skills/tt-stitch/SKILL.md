---
name: tt-stitch
description: >-
  Write TikTok Stitch and Duet scripts - trimming the borrowed clip to 3-5
  seconds on the exact peak claim, cutting all greeting filler, and pivoting
  on Frame 0 of your take. Use when the user wants to Stitch a video, Duet a
  post, react to a viral claim in their niche, or pastes a creator's take and
  asks how to respond on video.
---

# tt-stitch

Turns someone else's viral claim, tutorial, or bad advice into a high-retention
Stitch or Duet without looking like a reaction leech or wasting the critical
handoff second.

## Read context first

Read `~/.gemini/config/tiktok/voice.md` or `~/.claude/tiktok/voice.md`. Check
the user's positions, tone, language (EN / ID), and real proof items. Never
fabricate test results or numbers — use `{{your number}}` if missing.

## Why most Stitches fail at second 5

Viewers already spent 3 to 5 seconds watching the borrowed clip. By the time
TikTok cuts to your camera, their thumb is poised to swipe. Opening your half
with *"Hey guys, I saw this video..."* or *"Honestly I totally agree..."*
wastes the only breath you had to establish contrast.

**Zero greeting. Pivot on Frame 0 of your cut.**

## Stitch rules (3-5s clip + Frame 0 pivot)

1. **Trim the borrowed clip to 3.0-5.0 seconds max.** Cut right on the single
   juiciest claim, misconception, or surprising moment. Cut before they finish
   hedging or laughing.
2. **Verify permissions & tone.** Check that Stitch/Duet is enabled on the
   target video, and critique the *claim, pricing model, or edge case*, never
   punch down on a smaller creator personally.
3. **Start your half mid-pivot (Frame 0):**
   - Put a 3-5 word safe-zone card on Frame 0 of *your* cut (`"EXCEPT LOOK AT THIS"`,
     `"WE TESTED WITH $400"`, `"MISSING ONE STEP"`).
   - Your very first syllable must shift the frame: `"Except..."`, `"Wait—..."`,
     `"That breaks the moment..."`, `"I tested this for 14 days..."`.
4. **Keep your spoken half 12 to 25 seconds** and verify pacing with
   `tt-video/beats.py --target 20` (remembering the 3-5s borrowed clip counts
   toward total watch length!).

## Four Stitch frameworks

| framework | borrowed 3-5s clip | your Frame-0 pivot | best when |
| --- | --- | --- | --- |
| **1. The Missing Condition** | Confident blanket rule | `"That works—until you hit {specific edge case}."` | Advice is 80% right but burns beginners |
| **2. The Receipt Test** | Bold outcome promise | `"I spent {money/time} testing this exact trick. Here is the spreadsheet."` | You actually ran the experiment or Green Screen proof |
| **3. The Insider Context** | Outsider guess or shock | `"Here is why companies actually price it that way."` | Explaining the real back-office mechanism |
| **4. The 5x Upgrade** | Slow or messy hack | `"Good idea, here is the 10-second version with zero manual work."` | Adding speed without mocking the original |

## Duet rules (side-by-side split)

Use **Duet** (Left/Right split or React layout) instead of Stitch when the
original video needs to keep playing while you demonstrate:
- **Live Fact-Check / Silent Overlay:** Point or react silently with crisp
  on-screen callouts in your `540x1920` column while showing real math or a
  checklist.
- **Side-by-Side Execution:** Perform the cleaner workflow live beside the
  messy original.
- **Safe-zone constraint:** In a Left/Right Duet, your camera gets half the
  width (`540px`). Keep on-screen text stacked vertically inside `y: 250-1320`
  within your half, and keep the right column (`x: 880-1080`) clear of heart/
  bookmark buttons if you occupy the right panel!

## Workflow

1. Ask the user to paste the original video's spoken quote/transcript (plus
   duration and whether it has a visual demo) and choose **Stitch** or
   **Duet**.
2. Pinpoint the **exact 3-5 second trim timestamps** (`start - end` and exact
   final spoken word of the clip).
3. Draft 2 pivot options using the frameworks above, verify timing with
   `tt-video/beats.py`, and run all spoken lines + overlay cards through
   `/tt-human`.
4. Output the production sheet:

```
TIKTOK STITCH SCRIPT READY  ·  Framework #2 (The Receipt Test)

BORROWED CLIP (3.8s)
  Trim:     0:04.2 -> 0:08.0 ("Just never lower your freelance rates, ever.")
  Cut right on "ever." — zero dead air.

YOUR CUT (Frame 0 -> ~17.5s)
  On-screen card (Frame 0): TESTED ON 14 PROPOSALS
  [0:00.0] "Except look at what happens when you hold rates with zero proof."
  [0:02.4] "I tested fixed pricing on 14 quotes last quarter." (Green Screen: Notion table)
  ...
  [0:15.1] "Keep the rate, change the deliverable scope in line two."

Pacing check: beats.py ~17.5s (+ 3.8s clip = 21.3s total)
Humanizer:    85 PASS
```

Nothing is published or stitched automatically. The user trims and records in
TikTok.
