# TikTok Agent Skill

Thirteen skills that run a TikTok account — built for **Antigravity** and **Claude Code**. Free, MIT, zero external dependencies, zero API keys, zero network calls.

One skill writes your video scripts off [26 TikTok-native hook formulas](skills/tt-video/hooks.json) and scores the first line against TikTok's 1.5–2.0 second swipe threshold before you hit record. One builds 1080x1920 Photo Mode slideshows. One designs multi-part Series and Playlists without fake "part 2" hostage-taking. One writes 3–5 second Stitch & Duet pivots. One reverse-engineers outlier videos in your niche. One lints captions for the ~100-character mobile overlay box, 4,000-character TikTok Search SEO, and 3–5 niche hashtags. One scores your profile out of 100 against the strict 30-character Name and 80-character Bio caps. And one is the humanizer that strips AI slop and invisible Unicode watermarks before anything leaves your editor.

**Nothing gets posted until you say yes.** These skills write. You record, verify, and post.

---

## Install

### Antigravity

Copy the 13 `tt-*` folders into `~/.gemini/config/skills/` (or install the repo as a plugin via `plugin.json`):

```bash
git clone https://github.com/alkhayaadity/tiktok-agent-skill.git
cp -r tiktok-agent-skill/skills/tt-* ~/.gemini/config/skills/
mkdir -p ~/.gemini/config/tiktok
cp tiktok-agent-skill/templates/voice.md ~/.gemini/config/tiktok/voice.md
```

On Windows PowerShell:

```powershell
git clone https://github.com/alkhayaadity/tiktok-agent-skill.git
New-Item -ItemType Directory -Force "$HOME\.gemini\config\skills", "$HOME\.gemini\config\tiktok" | Out-Null
Copy-Item -Recurse tiktok-agent-skill\skills\tt-* "$HOME\.gemini\config\skills\"
Copy-Item tiktok-agent-skill\templates\voice.md "$HOME\.gemini\config\tiktok\voice.md"
```

### Claude Code

Install directly into `~/.claude/skills/`:

```bash
git clone https://github.com/alkhayaadity/tiktok-agent-skill.git
cp -r tiktok-agent-skill/skills/tt-* ~/.claude/skills/
mkdir -p ~/.claude/tiktok
cp tiktok-agent-skill/templates/voice.md ~/.claude/tiktok/voice.md
```

Or via marketplace plugin commands:

```
/plugin marketplace add alkhayaadity/tiktok-agent-skill
/plugin install tiktok-agent
```

### Set up `voice.md` first

Spend ten minutes filling out `~/.gemini/config/tiktok/voice.md` (or `~/.claude/tiktok/voice.md`). Every skill checks whichever file exists. Or paste three of your existing TikTok transcripts/captions and ask the agent to write `voice.md` from them.

---

## The thirteen skills

| skill | what it does |
| --- | --- |
| [`tt-video`](skills/tt-video/SKILL.md) | Raw idea into a TikTok script: 3 scored hooks from [26 TikTok formulas](skills/tt-video/hooks.json), safe-zone on-screen cards, and a timed 2s/3s beat sheet at 175 wpm. |
| [`tt-photo`](skills/tt-photo/SKILL.md) | `1080x1920` TikTok Photo Mode vertical slideshows: cover hook, 2-line swipeable beats inside safe zones, and bookmark-worthy recap closer. |
| [`tt-series`](skills/tt-series/SKILL.md) | Multi-part Series & Playlist architecture: standalone value per part, `PART X/Y` cover branding, Search-indexed Playlist titles, zero fake part-2 bait. |
| [`tt-stitch`](skills/tt-stitch/SKILL.md) | Stitch & Duet scripts: exact 3–5s clip trim points, zero greeting filler, and Frame 0 pivot lines. |
| [`tt-viral`](skills/tt-viral/SKILL.md) | Ranks collected TikToks by outlier multiple over account median (plus completion & share rate), classifies formulas, and writes `swipe.md`. |
| [`tt-caption`](skills/tt-caption/SKILL.md) | Lints captions for the ~100-char mobile video-overlay box before `... more`, 4,000-char TikTok Search SEO, 3–5 niche hashtags (flagging `#fyp`/`#viral`/`#xyzbca`), and dead URLs. |
| [`tt-profile`](skills/tt-profile/SKILL.md) | Scores your profile out of 100 against a [12-part rubric](skills/tt-profile/rubric.json) enforcing the 30-char Name, 80-char Bio, 3 Pins, Playlists, and 1,000-follower link rule. |
| [`tt-plan`](skills/tt-plan/SKILL.md) | Weekly TikTok calendar rotating 3 Search keyword pillars, Video / Photo Mode / Stitch slots, a Reply-with-Video slot, and daily comment rounds. |
| [`tt-human`](skills/tt-human/SKILL.md) | Strips 18 invisible char classes, 11 typographic tells, and TikTok AI slop (`humanize.py`), then runs a 5-check EN + ID detection panel (`detect.py`). |
| [`tt-comment`](skills/tt-comment/SKILL.md) | High-signal outbound comments across 9 proven shapes (never `"🔥🔥"` or self-promo), plus batch mode tracked in `log.md`. |
| [`tt-reply`](skills/tt-reply/SKILL.md) | Comment triage across 6 priority buckets plus a **15-second Reply-with-Video script generator** anchored on Frame 0 comment stickers. |
| [`tt-repurpose`](skills/tt-repurpose/SKILL.md) | Turns one YouTube video, podcast, livestream, or article into 5–7 standalone TikToks plus 1 Photo Mode slideshow. |
| [`tt-audit`](skills/tt-audit/SKILL.md) | TikTok Studio post-mortem on 2s drop-off, full-watch %, watch time vs duration, shares/saves per 1k, Search traffic %, and outlier multiple. |

---

## Six Python CLI tools (pure stdlib, real observed outputs)

Every tool runs locally using Python 3 stdlib (`python3` or `py -3` on Windows) with UTF-8 output safety, `--json` support, and bilingual **English + Indonesian** marker recognition (`Rp`, `rb`, `jt`, `ribu`, `juta`, `jangan`, `rugi`, `bocor`, `kamu`, `aku`, `kita`, etc.).

### 1. Hook Scorer (`hookscore.py`)

```bash
py -3 skills/tt-video/hookscore.py hooks.txt
```

Real output observed on an English + Indonesian batch:

```
TIKTOK HOOK RANKING
==============================================================================
->  85.8 STRONG  Jangan rugi Rp 12jt lagi gara-gara kontrak ini.
        weakest: SPECIFICITY (75)
    84.4 STRONG  Nobody tells you 200-view TikToks test your niche.
        weakest: STAKES (70)
    81.4 STRONG  I lost $4,800 from one missing contract line.
        weakest: ADDRESS (70)
    18.4 WEAK    Wait till the end for my TikTok growth hack!
        weakest: STAKES (20)
        dealbreaker: Uses "wait/watch till the end" bait. Earn second 3 with tension, not begging.
     0.0 WEAK    Hey guys, today I want to talk about content tips
        weakest: FRONTLOAD (0)
        dealbreaker: Greeting opener. Nobody on the For You feed stops to be greeted.

Shoot the top one. If the top one is under 50, rewrite before recording.
```

### 2. Beat Sheet Timer (`beats.py`)

Tuned for TikTok's **2.0s** hook window, **3.0s** max static beat threshold, and **175 wpm** default pace:

```bash
py -3 skills/tt-video/beats.py script.txt --target 20
```

```
TIKTOK BEAT SHEET  ·  50 words  ·  ~17.1s at 175 wpm  ·  target 20.0s
============================================================================
  0:00.0   3.1s  HOOK     I lost $4,800 because of one missing contract line.
                          ^ hook runs 3.1s, past TikTok's 2.0s window
                          ^ 3.1s static beat risk (>3.0s)
  0:03.1   3.1s           Clients approved mockups, then stalled invoices for six weeks.
                          ^ 3.1s static beat risk (>3.0s)
  0:06.2   2.4s           So I added Section 4 inside Notion.
  0:08.6   2.4s  MID      Payment triggers on delivery, never on approval.
  0:11.0   2.7s           Delivery is a date. Approval is a mood.
  0:13.7   3.4s  LOOP/CTA That one line saved me $4,800 on the next project.
                          ^ 3.4s static beat risk (>3.0s)
----------------------------------------------------------------------------
  - Beat 1 takes 3.1s to say. Trim it to 5 words or fewer so the claim lands before the swipe.
  - Beat(s) 1, 2, 6 exceed 3.0s. Split the line, punch in a jump cut, or swap the Green Screen/B-roll frame.
  - Seamless replay loop: final beat echoes "$4,800, line" from beat 1. Rewatches lift completion above 100%.
  - 2.9s under target. Add ~8 words or keep it tight; tighter wins completion.
```

### 3. Caption Overlay & TikTok SEO Linter (`caption.py`)

Checks TikTok's **4,000-character** limit, renders the **~100-character mobile video-overlay preview box**, validates **3–5 niche hashtags** (explicitly rejecting `#fyp`, `#foryou`, `#foryoupage`, `#viral`, `#xyzbca`), flags non-clickable links, and checks TikTok Search phrases:

```bash
py -3 skills/tt-caption/caption.py caption.txt --keywords "freelance contract,invoice"
```

```
TIKTOK CAPTION LINT  ·  268 / 4000 chars  ·  4 hashtags  ·  1 ask(s)
====================================================================

  MOBILE VIDEO-OVERLAY PREVIEW (bottom-left safe zone)
  +------------------------------------------------------+
  | I lost $4,800 from one missing clause in my          |
  | freelance contract.                                  |
  |                                                      |
  | Here is the exact delivery trigger                   |
  +-------------------------------------------- ... more +

  Safe-zone note: keep burned-in video subtitles above bottom 350px so
  the overlay preview box never covers your spoken captions.

  PASS  LENGTH             268 / 4000 characters
  PASS  OVERLAY PREVIEW    63 chars, fits cleanly inside 100-char overlay
  PASS  HOOK IS CONCRETE   2 number(s)/price(s)/name(s) inside the 100-char preview
  PASS  HASHTAGS           4 niche tags: #freelancecontracts #invoicetips #designbusiness #remotework
  PASS  TAG PLACEMENT      hashtags placed below the '... more' fold
  PASS  LINKS              no dead URLs in caption
  PASS  ONE ASK            one call to action: comment a keyword
  PASS  EMOJI              0 emoji, 0.0 per 100 chars
  PASS  TIKTOK SEO         2/2 search phrase(s) present, 1 in overlay preview
--------------------------------------------------------------------
  VERDICT  READY
```

### 4. Viral Outlier & Swipe Builder (`swipe.py`)

```bash
py -3 skills/tt-viral/swipe.py captured.tsv --out ~/.gemini/config/tiktok/swipe.md
```

```
TIKTOK SWIPE FILE  ·  4 videos  ·  4 accounts  ·  baseline: account median
==================================================================================
    60.0x  hook  82  #3  POV                      @raka.design       186,000  (comp 44%, shares 1,920)
           "POV: you hit 80k views on TikTok and still got 0 clicks"
    43.4x  hook  84  #7  Nobody Tells You         @dana.ops          412,000  (comp 39%, shares 3,410)
           "Nobody tells you 200-view TikToks test your niche label"
    38.0x  hook  63  #1  Cost Confession          @kopi.sore          91,200  (comp 48%, shares 870)
           "Rugi Rp 12jt gara-gara satu klausul kontrak ini"
     1.3x  hook   5  -   unclassified             @studio.kita        15,600  (comp 12%, shares 18)
           "In today's video I am going to talk about my daily routine"
----------------------------------------------------------------------------------
WHAT IS WORKING IN THIS BATCH
  top third by outlier:  POV x1
  median hook score:     top 82  vs bottom 5
  median hook length:    top 12 words  vs bottom 12 words
  median completion:     top 44.0%  vs bottom 12.0%
  median share rate:     top 1.00%  vs bottom 0.10%
  unclassified:          1 of 4. Read those manually — new hook patterns live there.

  A small hand-collected batch is a lead, not proof. Collect 30-40 videos across
  6-10 accounts before betting your calendar on one formula.
```

### 5. Humanizer & AI Detection Panel (`humanize.py`, `detect.py`)

```bash
py -3 skills/tt-human/humanize.py slop.txt --report -o clean.txt
py -3 skills/tt-human/detect.py slop.txt rewritten.txt
```

`humanize.py` removes 18 invisible Unicode classes, 11 typographic markers, and AI/TikTok slop phrases (`"wait till the end"`, `"in today's tiktok"`, `"run don't walk"`, `"follow for more"`, `"stop scrolling"`), while flagging structural tells for manual rewrite:

```
HUMANIZE REPORT
---------------
19 machine artefacts removed, 3 structural tells flagged for rewrite

2. TYPOGRAPHY
-------------
    1x  — EM DASH  -> ,
    3x  ’ RIGHT SINGLE QUOTE  -> '

3. SLOP LEXICON
---------------
    1x  wait till the end  -> (deleted)   [tiktok-bait]
    1x  in today's tiktok  -> (deleted)   [tiktok-openers]
    1x  follow for more  -> (deleted)   [tiktok-closers]
    1x  stop scrolling  -> (deleted)   [tiktok-openers]
    1x  run don't walk  -> (deleted)   [tiktok-slop]
    1x  game-changing  -> big   [adjectives]
    1x  effortlessly  -> easily   [adjectives]
    1x  furthermore  -> also   [connectives]
    1x  delve into  -> look at   [verbs]
    1x  ecosystem  -> system   [nouns]
    1x  seamless  -> clean   [adjectives]
    1x  holistic  -> whole   [adjectives]
    1x  moreover  -> also   [connectives]
    1x  elevate  -> improve   [verbs]
    1x  unlock  -> get   [verbs]

4. STRUCTURAL TELLS  (not auto-fixed - rewrite these yourself)
--------------------------------------------------------------
    1x  "It's not just X, it's Y"
        Say the one thing you actually mean. Delete the setup half.
    1x  Hashtag wall (6+)
        Use 3 to 5 niche hashtags max. TikTok search reads caption text, not tag walls.
    3x  Generic #fyp / #xyzbca tag spam
        Delete generic FYP tags. Spend those slots on specific search keywords.
```

Before/after comparison with `detect.py`:

```
TIKTOK AI DETECTION PANEL  -  readme_slop.txt
================================================================
  BURSTINESS    ######################## 100.0
                variation 0.73 across 8 sentences (want 0.55+)
  SPECIFICITY   ####....................  18.0
                1 concrete markers, 1.5 per 100 words (want 4+)
  SLOP DENSITY  ........................   0.0
                14 stock terms, 20.9 per 100 words (delve into, ecosystem, effortlessly, elevate, ...)
  FINGERPRINT   ........................   0.0
                0 invisible, 1 em dash, 3 curly quote, 0 ellipsis, 0 hard space
  VOICE         ########................  34.8
                1.5 contractions/casual markers, 4.5 personal pronouns per 100 words, 6 structural tell(s) [hashtag-wall, fyp-tag-spam, stop-scroll, follow-bait]
----------------------------------------------------------------
  HUMAN SCORE   ####....................  18.3   FLAGGED

  Weakest signal: SLOP DENSITY. Fix that first.


TIKTOK AI DETECTION PANEL  -  readme_rewritten_pass.txt
================================================================
  BURSTINESS    ####################....  81.7
                variation 0.61 across 5 sentences (want 0.55+)
  SPECIFICITY   ######################## 100.0
                4 concrete markers, 7.4 per 100 words (want 4+)
  SLOP DENSITY  ######################## 100.0
                0 stock terms, 0.0 per 100 words
  FINGERPRINT   ######################## 100.0
                0 invisible, 0 em dash, 0 curly quote, 0 ellipsis, 0 hard space
  VOICE         #####################...  86.6
                1.9 contractions/casual markers, 9.3 personal pronouns per 100 words, 0 structural tell(s)
----------------------------------------------------------------
  HUMAN SCORE   #####################...  88.9   PASS

  18.3 FLAGGED  ->  88.9 PASS   (+70.6)
```

---

## Honest limits & design choices

- **Never auto-posts or automates engagement.** These skills write scripts, captions, slides, and replies; you publish, comment, and record inside TikTok. Automated posting/commenting bots risk account throttling or bans.
- **Never scrapes or asks for passwords.** `/tt-viral` reads manually captured rows at human speed (`swipe.py`) instead of running headless crawlers against TikTok.
- **Local heuristics, not external detector or view-prediction APIs.** `hookscore.py` catches weak openers, greetings, wait-bait, and abstract hooks before you record; it cannot predict viral distribution, which depends on Frame 0 visuals, lighting, audio, edit pace, and live For You test batches. Similarly, `detect.py` models measurable writing tells offline and does not claim GPTZero or Turnitin verdicts.
- **Zero fabricated proof.** When your `voice.md` lacks real metrics, drafts return `{{your number}}` and flag it.
- **Platform rules move.** TikTok's Display Name limit (30 chars, 7-day cooldown), Bio limit (80 chars), 4,000-char caption cap, Playlist unlock thresholds, and 1,000-follower personal bio link rule can vary by region and update over time. Always trust the live TikTok composer if a threshold shifts.

---

## Files

```
plugin.json                            Antigravity plugin manifest
.claude-plugin/plugin.json             Claude Code plugin manifest
.claude-plugin/marketplace.json        Claude Code marketplace manifest
templates/voice.md                     Creator voice & proof profile template
templates/voice-id.md                  Bahasa Indonesia creator voice profile template
tests/test_tools.py                    Automated unittest & CLI test suite
.github/workflows/ci.yml               GitHub Actions CI (Python 3.10 & 3.12)
CONTRIBUTING.md                        Contribution guide for formulas, slop, and tests
skills/tt-video/hooks.json             26 TikTok-native hook formulas + regexes
skills/tt-video/hookscore.py           5-property hook scorer (EN + ID)
skills/tt-video/beats.py               2.0s/3.0s timed beat sheet estimator (175 wpm)
skills/tt-viral/swipe.py               Outlier multiple & formula classifier
skills/tt-caption/caption.py           ~100-char overlay preview & 4,000-char SEO linter
skills/tt-profile/rubric.json          12-part 100-point TikTok profile rubric
skills/tt-human/slop.json              18 invisible classes, 11 typographic rules, AI + TikTok slop
skills/tt-human/humanize.py            3-pass machine-artefact stripper
skills/tt-human/detect.py              5-check local detection panel (EN + ID)
skills/tt-*/SKILL.md                   All 13 TikTok workflow skills
```

---

## What Alkhaya Added

13 TikTok-native skills (`tt-video`, `tt-photo`, `tt-series`, `tt-stitch`, `tt-caption`, `tt-profile`, `tt-plan`, `tt-human`, `tt-comment`, `tt-reply`, `tt-repurpose`, `tt-viral`, `tt-audit`), 26 TikTok hook formulas, 1.5-2.0s hook & 175 wpm beat pacing, 4,000-char SEO + 100-char overlay caption linter, 100-point profile rubric, bilingual English + Bahasa Indonesia (`EN + ID`) scoring & humanizer support, Windows UTF-8 safe stdlib Python, Antigravity plugin manifest (`plugin.json`), automated `unittest` suite, and GitHub Actions CI.

## Attribution & Alkhaya Social Agent Skill Suite

- **Attribution (MIT License):** Architecture, verification honesty, 3-pass humanizer / 5-check detection structure, and the base English slop lexicon are derived from Jake Schincariol's [`instagram-agent-skill`](https://github.com/Jakeschincariol/instagram-agent-skill) (`Copyright (c) 2026 Jake Schincariol`, MIT License).
- **Maintainer:** Built and maintained by **Alkhaya** ([github.com/alkhayaadity](https://github.com/alkhayaadity) | [lynk.id/al_zy](https://lynk.id/al_zy) | IG `@adityalkhaya` | TikTok `@zerovibecode` | YouTube `@mulaicodedari0`).
- **Companion Repositories:**
  - [`tiktok-agent-skill`](https://github.com/alkhayaadity/tiktok-agent-skill) (13 TikTok skills, `tt-*`)
  - [`youtube-agent-skill`](https://github.com/alkhayaadity/youtube-agent-skill) (13 YouTube skills, `yt-*`)
  - [`facebook-agent-skill`](https://github.com/alkhayaadity/facebook-agent-skill) (13 Facebook skills, `fb-*`)
  - [`threads-agent-skill`](https://github.com/alkhayaadity/threads-agent-skill) (12 Meta Threads skills, `th-*`)
  - [`instagram-agent-skill` (fork)](https://github.com/alkhayaadity/instagram-agent-skill) (upstream by Jake Schincariol)
  - [`Bahasabening`](https://github.com/alkhayaadity/Bahasabening) (open-source Indonesian prompt & token compressor)

## License

Dual-copyright MIT License: `Copyright (c) 2026 Alkhaya` and `Portions derived from instagram-agent-skill, Copyright (c) 2026 Jake Schincariol`. See [LICENSE](LICENSE).
