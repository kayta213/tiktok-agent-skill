---
name: tt-repurpose
description: >-
  Turn one long asset - a YouTube video, podcast, livestream, newsletter, blog
  post, or client call transcript - into 5 to 7 standalone TikTok videos plus
  1 TikTok Photo Mode slideshow. Use when the user says "repurpose this for
  TikTok", "turn this podcast/video into TikToks", "cut this transcript up",
  or pastes long-form material wanting a full week of TikTok posts.
---

# tt-repurpose

One solid 20-to-60-minute video, podcast, or article holds a full week of
TikTok uploads — **5 to 7 standalone TikToks plus 1 TikTok Photo Mode
slideshow** — if you extract moments rather than summarizing the whole piece.

## Read context first

Read `~/.gemini/config/tiktok/voice.md` or `~/.claude/tiktok/voice.md` (and
`swipe.md` if present). Check target search keywords and proof rules. Never
invent metrics — use `{{your number}}` if missing.

## Input

Ask for the full transcript, article, newsletter, or call notes. If the user
recorded original video footage, ask if they want timestamp cut points (`MM:SS`)
so authentic live delivery can be clipped directly alongside fresh talking-head
or Green Screen takes.

## Step 1: Extract standalone atoms (never summarize)

Nobody on TikTok's For You feed cares about a recap of your YouTube video.
Pull individual stand-alone moments across six categories:

| extract | what counts |
| --- | --- |
| **Claims** | Sharp opinions that split the comment section |
| **Numbers** | Real prices, time saved, percentages, losses, test counts |
| **Stories** | Specific scenes with a client/person, mistake, and concrete cost |
| **Mechanisms** | Step-by-step `"how X actually works"` frameworks (ideal for Photo Mode!) |
| **Mistakes** | Candid admissions where something broke |
| **Quotable lines** | 1-sentence punches that work as Frame-0 text cards or Stitch hooks |

Report the exact inventory first. If an asset yields fewer than 4 solid atoms,
tell the user honestly instead of padding 3 weak fillers.

## Step 2: Map 5-7 TikToks + 1 Photo Mode slideshow

Every single piece **must stand 100% alone** for a stranger who will never watch
the original YouTube episode or read the newsletter:
- **Never write** *"As I mentioned on the podcast..."* or *"Full link in my
  YouTube bio"*.
- Vary the hook formulas across `tt-video/hooks.json` so all 5-7 TikToks do
  not open identically.
- Match each atom to the right TikTok native format:
  - **Talking head / Live clip** -> stories, claims, mistakes
  - **Green Screen Receipt** -> numbers, dashboard screenshots, emails, quotes
  - **Cold Open Demo / Screen record** -> software workflows, edits, templates
  - **TikTok Photo Mode (`tt-photo`, 1080x1920)** -> the best checklist,
    mechanism, or numbered comparison for maximum Bookmarks/Saves!

Sequence the outputs across the week: strongest contrarian/cost hook first,
mechanism Photo Mode mid-week for saves, and story/receipt closer toward the
weekend.

## Output

```
SOURCE: "Why fixed-scope design retainers beat hourly billing" (38 min video, 6,400 words)

EXTRACTED  6 claims, 8 numbers, 3 stories, 3 mechanisms, 2 mistakes

REPURPOSED WEEK (6 TikToks + 1 Photo Mode slideshow)

1  [VIDEO · Talking Head]   #1  Cost Confession   "Rp 18jt is what hourly billing cost me last Q2."
                            Clip 04:12 - 04:48  ·  Search: "harga jasa desain"
2  [VIDEO · Green Screen]   #4  Green Screen      "Look at this timesheet dispute email behind me."
                            Pair with anonymized inbox screenshot  ·  Search: "kontrak desain"
3  [PHOTO MODE · 7 slides]  /tt-photo             "5 clauses every fixed-scope quote needs"
                            High-save recap card  ·  Search: "template quotation desain"
4  [VIDEO · Storytime]      #6  Storytime         "4 hours before launch, the client asked for 12 screens."
                            Clip 18:05 - 18:52
5  [VIDEO · Cold Open]      #9  Time Collapse     "Quoting used to take 3 hours. Now 12 minutes."
                            Screen-record Notion calculator
6  [VIDEO · Contrarian]     #16 Contrarian Flip   "Hourly billing punishes fast designers."
                            Clip 27:40 - 28:05
7  [VIDEO · Reply Setup]    #20 Verbatim Question "\"Won't fixed scope make me lose money on revisions?\""
                            Direct 22s answer

Reply "write #1" or "write Photo Mode" and I will build the timed script /
slides and run /tt-human + /tt-caption on it.
```

Never auto-dump seven 300-word scripts at once — build the map, let the user
pick priority slots, then draft each through `/tt-video` or `/tt-photo` +
`/tt-human`.
