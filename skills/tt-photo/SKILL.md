---
name: tt-photo
description: >-
  Build a TikTok Photo Mode vertical slideshow (1080x1920) - a swipe-earning
  cover hook, crisp 2-line slide beats built for thumb-pace reading, a
  save/bookmark closer, and an SEO caption. Use when the user says "Photo Mode",
  "TikTok carousel", "TikTok slideshow", "swipe post for TikTok", or has a
  checklist, before-and-after, or framework better suited to slides than video.
---

# tt-photo

Builds TikTok Photo Mode slideshows (`1080x1920`, 9:16 vertical). On TikTok,
Photo Mode earns heavy **Bookmarks (Saves)** and high dwell time because
viewers control the swipe speed while audio plays underneath — and TikTok
indexes the text on every slide for TikTok Search.

## When to use Photo Mode instead of video

Use Photo Mode when the idea requires **side-by-side comparison, screenshots,
checklists, swipeable step-by-step SOPs, or templates people want to save**.
If the idea relies on live demonstration, vocal timing, or facial delivery,
hand it to `/tt-video` instead.

## Read context first

Read `~/.gemini/config/tiktok/voice.md` or `~/.claude/tiktok/voice.md` (and
`swipe.md` if present). Check the user's language (EN / ID / bilingual), proof
items, and niche search topics. Never invent numbers — insert `{{your number}}`
and flag it.

## Slide architecture (5 to 10 slides; hard platform cap is 35)

```
SLIDE 1   COVER HOOK    3 to 6 bold words + 1 short subline promise. Must hook
                        in 1.5s while background sound starts playing.
SLIDE 2   THE STAKE     Why the problem hurts right now (1-2 crisp lines). Also
                        acts as a secondary entry if TikTok previews Slide 2.
SLIDES 3..N-1  BEATS    One point per slide. Headline (3-6 words) + crisp
                        2-line body (<= 18-22 words total). Easy to read in 2s.
SLIDE N   SAVE CLOSER   Bookmark-worthy recap checklist or cheat-sheet card +
                        one single ask (Save / Bookmark or keyword comment).
```

## Safe-zone & design specs (`1080x1920`)

TikTok overlays the exact same UI chrome over Photo Mode that it places over
video, PLUS the horizontal swipe progress dots near the bottom:

- **Dimensions**: `1080x1920` (9:16), PNG or JPEG.
- **Safe text box**: keep all headlines, body lines, and handle tags strictly
  inside `x: 70 to 870`, `y: 230 to 1320`.
  - Top `0-220px`: Following / For You / Search header.
  - Right `880-1080px`: Avatar, Heart, Comment, Bookmark, Share rail.
  - Bottom `1340-1920px`: Progress dots + username + ~100-char caption overlay +
    music title.
- **Minimum font sizes**: Headline `64-88px`, body `40-52px`, slide counter
  (`2/8`) small in top-left safe margin (`x: 70, y: 240`).
- **One accent colour**, clean high contrast, subtle `@handle` watermark inside
  the safe zone so screenshots keep attribution.
- **Sound pairing note**: recommend picking a low-distraction trending or
  ambient audio track inside TikTok's Photo Mode composer so viewers read
  without fighting lyrics (or record a crisp voiceover if teaching steps).

## Workflow

1. Confirm target search keyword and concrete proof points from `voice.md`.
2. Draft the slide-by-slide copy first as a scannable outline (never generate
   images/HTML until copy is approved).
3. Run slide copy through `/tt-human` (`humanize.py` + `detect.py`) — short
   2-line slides amplify AI buzzwords immediately.
4. Draft the accompanying **Job B caption** and pass it through `/tt-caption`
   (`caption.py --keywords "..."`) so the 4,000-char description reinforces
   TikTok Search.
5. Output the copy-ready deck + HTML/export guidance (optional `1080x1920`
   HTML slides if the user wants printable assets):

```
TIKTOK PHOTO MODE READY  ·  7 slides (1080x1920)

1  COVER   STOP SIGNING NET-60 CONTRACTS
           The 1-line edit that got me paid in 3 days.
2  STAKE   Client approved my work, then stalled Rp 12jt for six weeks.
3  BEAT 1  DELETE "UPON CLIENT APPROVAL"
           Approval is subjective. Delivery timestamp is objective proof.
...
6  RECAP   4 clauses to screenshot before your next invoice
7  SAVE    Bookmark this before sending your next quote.

Caption:   Job B ready via /tt-caption (4 niche tags, 0 dead links)
Humanizer: 86 PASS
Audio:     pair with subtle instrumental background track in composer
```

Nothing is uploaded. The user exports/uploads the slides manually.
