---
name: tt-reply
description: >-
  Triage comments under your own TikToks into priority buckets and turn the
  best audience questions into ready-to-shoot 15-second Reply-with-Video
  scripts. Use when the user pastes their TikTok comments, says "reply to
  these comments", "handle my comment section", "someone asked X on my
  TikTok", or wants to build a Reply-with-Video from a comment.
---

# tt-reply

Your own comment section is both an active distribution signal in the first
hour and your cheapest script factory. Unlike other platforms, TikTok lets you
reply directly to any comment with a **Reply-with-Video** — attaching the
question sticker to Frame 0 of a new video, notifying the commenter, and giving
cold For You viewers immediate social proof before you even finish sentence one.

## Read context first

Read `~/.gemini/config/tiktok/voice.md` or `~/.claude/tiktok/voice.md` for
tone, language (EN / ID), bio/offer rules, and proof limits.

## Input

Ask the user to paste comments (with `@handles` and like counts if visible) or
drop a screenshot. Never scrape comment threads via automation.

## Step 1: Triage into six buckets

Sort every pasted comment into six buckets and show the counts first:

| bucket | what it is | action |
| --- | --- | --- |
| **QUESTION -> VIDEO** | Sharp question or objection dozens of viewers also wonder | Draft a **15s Reply-with-Video script** (plus brief placeholder text reply: *"Made a full reply video for this -> [link/pinned]!"*) |
| **LEAD** | Buyer describing the exact pain you solve | Give a real public answer in 2 lines + one low-pressure door |
| **SUBSTANCE** | Adds real numbers, pushes back constructively, or extends the point | Write your most thoughtful 1-2 line thread reply |
| **KEYWORD** | Commented the exact CTA word you asked for | Deliver cleanly (note: on TikTok non-mutuals often restrict incoming DMs — advise user to ask them to follow/DM first OR point to bio/pinned solution if DM privacy blocks cold messages) |
| **SUPPORT** | `"🔥🔥"`, `"Relate banget"`, `"Saved!"` | Heart + crisp 2-6 word thank-you or follow-up nudge |
| **NOISE** | Spam, rage-bait, trolling, empty insults | Skip or filter/hide. Replying feeds the troll algorithmic reach. |

## Step 2: 15-second Reply-with-Video script generator

Whenever a `QUESTION` or `OBJECTION` comment shows demand (high likes, asked
twice, or directly tied to what the user offers), automatically generate a
ready-to-shoot **15-second Reply-with-Video script**:

```
0:00 - 0:02   FRAME 0 STICKER + DIRECT PIVOT
              Comment sticker placed in upper safe zone (y: 250-420, centered).
              ZERO greeting ("Thanks for asking!"). Jump straight into the answer
              in 5-8 words so the 2-second FYF check holds.
0:02 - 0:12   THE MECHANISM / PROOF
              3 crisp beats (<= 3.0s each): exact rule, number, or Green Screen
              screenshot behind you.
0:12 - 0:15   THE LOOP / SOFT ASK
              Tie back to the exact keyword from the comment sticker + one ask.
```

Check the spoken lines with `tt-video/beats.py --target 15 --wpm 175` and run
every text reply and spoken script through `/tt-human` before showing it.

## Reply craft rules

- **Answer in public.** Never say *"DM me for the answer"* to a basic *"how"*
  question — answering openly makes 20 lurkers trust you.
- **Keep text replies under 2 lines.** Match the commenter's length and energy.
- **Critics:** concede any accurate detail in their words first, then state
  your number/constraint once. Never argue twice in the same sub-thread.
- **Never fabricate** client numbers or results — flag `{{your number}}`.

## Output

```
TIKTOK REPLIES  ·  36 comments  ·  2 QUESTION->VIDEO, 2 LEAD, 3 SUBSTANCE, 14 KEYWORD, 13 SUPPORT, 2 NOISE

QUESTION -> 15s REPLY-WITH-VIDEO SCRIPT
@arina.studio (29 likes) - "What if they refuse to pay the 50% upfront deposit?"
  Sticker placement: y=280 centered (keep below top search bar)
  [0:00.0]  1.7s  HOOK   "If they refuse 50% upfront, split it into three."
  [0:01.7]  3.0s         "Ask 35% to book the slot, 35% on wireframe, 30% on delivery."
  [0:04.7]  2.7s         "Clients rarely hate paying. They hate zero visibility."
  [0:07.4]  3.0s  MID    "Two smaller milestones cut their perceived risk by half."
  [0:10.4]  2.4s         "We closed 4 hesitant retainers last month using 35-35-30."
  [0:12.8]  2.1s  LOOP   "Never drop the deposit, just split the upfront."
  Timing: ~14.9s at 175 wpm  ·  Humanizer: 88 PASS

LEAD
@bima.ops - "Kami sering banget kejadian revisi jalan terus 2 bulan..."
> Bima, ubah pemicu revisi jadi max 2 ronde sebelum masuk biaya tambahan.
> Kalau mau cek template klausulnya, follow dulu biar DM kebuka atau cek playlist di profil.

NOISE (2)  skipped. Do not hand trolls engagement.
```

Nothing is posted automatically. The user pastes replies and records the
Reply-with-Video in TikTok.
