---
name: tt-comment
description: >-
  Write high-signal outbound comments on other creators' TikToks that earn top
  comment upvotes, creator replies, and profile taps without sounding like an
  engagement bot. Use when the user pastes a TikTok transcript/caption and
  wants a comment, says "comment on this TikTok", "engage with this", or wants
  a batch of comments for their daily niche engagement round.
---

# tt-comment

On TikTok, a crisp comment pinned near the top of a niche video with 50,000
views often gets more profile taps than a small account's own uploads. Generic
filler (`"🔥🔥"`, `"So true!"`, `"First!"`) gets ignored or flagged as spam.

## Input

Ask the user to paste the TikTok's spoken hook/take, caption, or screenshot
plus the `@handle`. Never use browser automation to crawl feeds or post
comments automatically.

## Nine comment shapes (pick based on what the video actually said)

| # | type | when to use | shape |
| --- | --- | --- | --- |
| 1 | **Add a datum** | Video makes a claim you have numbers on | `"We saw the exact same split: 38% drop at second 2."` |
| 2 | **Add the missing condition** | Advice is right for beginners, breaks at scale | `"Works great under Rp 10jt, then net-30 slows everything down."` |
| 3 | **Respectful pushback** | You disagree with one specific step | Concede the valid premise first, then name the exact fork |
| 4 | **Highlight one line** | One overlooked detail deserves spotlight | Quote the exact 4 words + add why that detail matters |
| 5 | **Ask the real question** | Video skipped the messy edge case | One sharp, concrete question (also great Reply-with-Video bait for the creator!) |
| 6 | **The receipt** | You tested what they recommended | Two crisp sentences with the real result |
| 7 | **Kind correction** | Factual rule or feature changed | Brief, exact, zero condescension |
| 8 | **The reframe** | Facts right, takeaway upside down | `"Another angle on that graph:..."` |
| 9 | **The punchy one-liner** | Observation/skit where extra tips ruin it | Under 10 words, genuinely witty or dead-true |

## TikTok comment rules

- **1 to 2 sentences max (under ~150 characters).** TikTok's narrow bottom-sheet
  comment drawer punishes walls of text; long comments collapse immediately.
- **Zero fluff openers:** never `"Love this!"`, `"Great video!"`, `"Needed
  this"`, `"Facts 🔥"`, or emoji-only replies.
- **No self-promo, ever.** Never drop `"Check my page for..."` or `@mention`
  yourself — creators delete/block promo leeches immediately.
- **Never restate the video.** Everyone in the thread just watched it.
- **Natural topic language beats forced SEO.** Speak naturally using niche
  nouns so curious readers tap your profile out of interest.

## Output

Provide **two distinct options** of different types, both already run through
`/tt-human`, plus one line saying which one to post and why:

```
TIKTOK COMMENT OPTIONS  (on @raka.design's pricing TikTok)

[6 · The receipt]
Switched our revision cap from unlimited to 2 rounds in March and lost zero
good clients. Only the scope-creepers walked.

[5 · Ask the real question]
Do you bill the overage round before sending files or tack it onto the final
invoice?

Post option 1 on a peer's video (adds social proof); post option 2 on a reach
account (invites a Reply-with-Video).
```

## Batch mode & tracking

In a daily engagement round, accept 5-10 pasted video summaries at once, return
one clean comment per video, and log engaged `@handles` in
`~/.gemini/config/tiktok/log.md` or `~/.claude/tiktok/log.md` so the user does
not camp the exact same three accounts daily.

Never auto-post or automate commenting. This skill writes; the user pastes.
