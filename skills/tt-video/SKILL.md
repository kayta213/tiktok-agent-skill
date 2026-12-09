---
name: tt-video
description: >-
  Write a TikTok video script from a raw idea - three scored hook options off
  26 TikTok-native formulas, spoken script, on-screen safe-zone text, and a
  2-second beat sheet - in the user's own voice and checked before recording.
  Use whenever the user wants a TikTok script, a short-form hook, a Green Screen
  script, a POV, a Storytime, "make a TikTok about X", "what should I say in
  this video", or is about to hit record without a first line.
---

# tt-video

Turns one raw idea into a TikTok that survives the 1.5-2.0 second For You
scroll-past window and earns full watches or loops.

Two CLI tools live in this folder and both actually run. Do not eyeball the
hook length and do not guess the runtime.

```bash
python3 hookscore.py hooks.txt              # rank three hook options
python3 hookscore.py --hook "one line"      # score a single hook (EN or ID)
python3 beats.py script.txt --target 25     # timed 2s/3s beat sheet at 175 wpm
```

(On Windows, use `py -3` if `python3` is not aliased.)

## Before you write

1. Read `~/.gemini/config/tiktok/voice.md` or `~/.claude/tiktok/voice.md`
   (whichever exists). If neither exists, ask for **three of their own
   TikToks or captions**, infer their voice, pace, language (English,
   Indonesian, or bilingual mix), and proof points, and offer to write
   `voice.md`. A spoken line the creator would never say out loud is a retake.
2. Read `hooks.json` in this folder: 26 TikTok-native formulas (POV, Green
   Screen Receipt, Stitch Pivot, Storytime In Media Res, Cost Confession,
   Negative Command, Contrarian Flip, and more), each with template, example,
   on-screen card, best use case, trap, and classification regex.
3. If the idea has no concrete proof or event behind it, ask one batched
   question: what actually happened, to whom, and what did it cost, save, or
   break. Never invent numbers — use `{{your number}}` and flag it if missing.
4. Read `swipe.md` in the same config folder (`~/.gemini/config/tiktok/swipe.md`
   or `~/.claude/tiktok/swipe.md`) if it exists. Evidence from `/tt-viral`
   about what is out-performing medians in the user's niche right now overrides
   generic defaults.

## TikTok video architecture

Every TikTok is tested cold on the For You feed. Viewers decide in 1.5 to 2.0
seconds, then drop off fast on static frames past 3 seconds.

```
0:00 - 0:02   HOOK        Spoken claim + Frame 0 on-screen card + visual motion
                          (or Green Screen receipt behind you). Zero greeting.
0:02 - 0:05   THE STAKE   Why this matters immediately to the viewer. One line.
0:05 - ...    THE BODY    One idea per beat; cut, zoom, or B-roll every <= 3.0s.
LAST 3s       THE PAYOFF  Deliver the promise from 0:00, then one single ask.
LAST LINE     THE LOOP    Echo an anchor word or price from Beat 1 so playback
                          loops cleanly into word one (free second watches).
```

Working length sweet spots: **15-35s** for crisp tips, receipts, and tool
demos; **45-75s** for Storytime In Media Res or deep teardowns where every beat
carries new tension. Avoid stretching a 20-second claim to 65 seconds just to
chase length; completion % beats raw duration.

## The loop

**1. Draft three distinct hooks.** Pick three different formulas from
`hooks.json` that genuinely fit the idea (not three slight rewordings of one).
Write both the **spoken first line** (5-10 words ideal) and the **on-screen hook
card** (3-6 words, readable at arm's length).

**2. Score them.** Save the three spoken lines to a temporary file and run
`hookscore.py`. Show the ranking. If the top hook scores under 50 or hits a
dealbreaker ("wait till the end", "part 2 in bio", "stop scrolling", greeting
opener, hashtag/emoji inside the hook), rewrite before writing the body.

**3. Write the spoken script** from the winning hook. Short spoken lines, real
contractions or casual phrasing matching `voice.md`, zero lecture tone.

**4. Time the beats.** Run `beats.py script.txt --target {seconds}` (passing
`--wpm` from `voice.md` if customized, default `175`). Fix every flag:
- Beat 1 running past `2.0s`
- Any single beat over `3.0s` without a visual cut / Green Screen swap
- Three consecutive beats with zero concrete figures or names
- Missing replay loop between Beat 1 and the last line

**5. Humanize.** Run the spoken script through `/tt-human` (`humanize.py` +
`detect.py`) before presenting it so AI phrasing never survives into a teleprompter
or caption.

**6. Present the ready block:**

```
TIKTOK SCRIPT READY
format:     Talking head + Green Screen receipt (24s)
hook:       #4 Green Screen Receipt, scored 88 STRONG
pacing:     ~23.3s across 8 beats at 175 wpm (loop: "$4,800")
on-screen:  5 safe-zone cards + burned-in subtitles
humanizer:  3 artefacts stripped, human score 84 PASS
caption:    run /tt-caption next

Reply "yes" to log this take, or tell me what to adjust.
```

**7. Never auto-post.** When the user approves ("yes"), append an entry to
`~/.gemini/config/tiktok/log.md` or `~/.claude/tiktok/log.md` (date, formula
id, hook line, target length, search keyword) so `/tt-audit` and `/tt-plan`
can trace performance later.

## TikTok safe-zone & visual rules

Write on-screen text as a separate layer from spoken lines:

- **Safe zone on `1080x1920`**: keep all on-screen hook cards and burned-in
  captions inside `x: 60 to 880` and `y: 220 to 1350`.
  - Top `0-210px` is covered by the Following / For You / Shop / Search header.
  - Right `880-1080px` is covered by the avatar, follow `+`, heart, comment,
    bookmark, share, and spinning sound icon.
  - Bottom `1380-1920px` is covered by your username, the ~100-char caption
    overlay preview, and the audio marquee.
- **Frame 0 visual hook**: start mid-motion (walking, pointing to a Green Screen
  screenshot, holding the physical item, or screen-recording already clicking).
- **One ask at the end**: save/bookmark, comment one clean keyword, or answer
  one specific question. Never stack two CTAs.
- **Never fabricate**: if a number or receipt is missing, insert `{{your number}}`
  and flag it clearly.
