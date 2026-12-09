---
name: tt-caption
description: >-
  Write and lint a TikTok caption - optimizing the ~100-character mobile
  video-overlay preview before "... more", using the 4,000-character body for
  TikTok Search SEO, enforcing 3-5 niche hashtags (flagging #fyp/#viral/#xyzbca
  as dead weight), and checking safe-zone overlay collisions. Use when the user
  says "write the TikTok caption", "caption this TikTok", "TikTok SEO", or
  asks which hashtags to use on TikTok.
---

# tt-caption

One tool lives in this folder and runs locally:

```bash
python3 caption.py caption.txt
python3 caption.py caption.txt --keywords "freelance contract,invoice template"
python3 caption.py caption.txt --truncate 95 --json
```

It prints the **~100-character mobile video-overlay preview box** — the exact
two-line strip TikTok overlays on top of the bottom-left corner of the video
before `... more` — and lints length, concreteness, hashtags, dead links, asks,
emoji density, and TikTok Search keywords.

## Why TikTok captions work differently

1. **The overlay box is tiny (~100 characters) and sits ON the video.**
   Unlike a feed card where captions sit in clean white space below media,
   TikTok renders your username + first ~100 characters directly over the
   bottom-left of your video frame. If your burned-in subtitles sit in the
   bottom 350px, the caption literally covers your words.
2. **The full limit is 4,000 characters — built for TikTok Search SEO.**
   Expanding `... more` lets viewers read detailed breakdowns, and TikTok's
   search index reads natural keywords inside that 4,000-character body.
3. **`#fyp`, `#foryou`, `#foryoupage`, `#viral`, and `#xyzbca` are dead weight.**
   They tell TikTok Search nothing about who should see your video. Use **3 to
   5 niche-specific topic hashtags** at the very end instead.

## Decide Job A or Job B first

- **Job A (video carries the hook):** For fast talking-head, Green Screen,
  and Stitch clips where the first 2 seconds already hooked the viewer. Line 1
  reinforces the video's primary search keyword + teases the context or ask. Do
  not fight your own video hook.
- **Job B (caption carries extra weight):** For Photo Mode slideshows, recipes,
  code snippets, checklists, or complex storytimes where viewers tap `... more`
  to save steps, commands, or pricing details inside the 4,000-char body.

## The shape

```
Line 1 (<=100 chars)  Concrete hook / search phrase + clean payoff before "... more".
                      Never open on a hashtag, @mention, or greeting.
Body (up to 4,000)    Short scannable lines with natural TikTok Search phrases
                      woven into real sentences (no keyword stuffing).
The ask (one)         One clear action: bookmark/save, keyword comment, or
                      specific question for Reply-with-Video fodder.
Hashtags (3-5)        3 to 5 niche hashtags at the very bottom. Zero #fyp spam.
```

## TikTok Search 4-surface alignment

When targeting a search query (e.g., `"kontrak freelancer"` or `"freelance
contract"`), align the phrase across all four TikTok signals:
1. Say the exact phrase out loud in the video (auto-caption indexing).
2. Put the phrase on the Frame-0 on-screen card.
3. Place the exact phrase inside the caption (ideally inside the first 200
   characters).
4. Include 3-5 niche hashtags matching the topic cluster.

## Rules

- **No URLs in captions.** Links in TikTok captions are dead non-clickable
  text. Point to your bio link (only if 1,000+ followers or verified Business
  setup) or tell viewers to check a pinned comment / search term.
- **One ask only.** `caption.py` flags 0 asks or 2+ competing asks.
- **Humanize first.** Run every draft through `/tt-human` before linting so AI
  filler never occupies your precious 100-char overlay window.

## Workflow & receipt

1. Read `voice.md` (`~/.gemini/config/tiktok/voice.md` or `~/.claude/tiktok/voice.md`).
2. Decide Job A or Job B and confirm 2-3 target TikTok Search phrases.
3. Draft caption -> run `/tt-human` -> run `caption.py --keywords "..."`.
4. Fix every `FAIL` and decide intentionally on every `WARN`.
5. Output the copy-ready caption and receipt:

```
TIKTOK CAPTION READY
job:          A - reinforces 2s video hook + search intent
overlay box:  78 of 100 chars before "... more" (safe-zone: keep subs > bottom 350px)
length:       312 / 4000 chars
hashtags:     4 niche tags (#freelancecontracts #invoicetips #designbusiness #remotework)
search SEO:   2/2 phrases matched (1 in overlay preview)
humanizer:    PASS
linter:       READY
```

Nothing is posted automatically. The user pastes the caption when uploading.
