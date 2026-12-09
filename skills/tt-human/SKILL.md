---
name: tt-human
description: >-
  Strip the AI fingerprint out of any TikTok script, caption, Photo Mode slide,
  comment, or Reply-with-Video draft - removing 18 invisible character classes,
  em dashes, curly quotes, and TikTok-specific slop ("wait till the end", "you
  won't believe number 3", "run don't walk", "part 2 on my page") - then score
  it on a five-check EN+ID detection panel. Use whenever text needs to sound
  human, before any script, caption, slide, comment, or reply is shown to the
  user.
---

# tt-human

Two local CLI tools live in this folder and both actually run. Never eyeball
slop cleanup or fake a score.

```bash
python3 humanize.py draft.txt --report      # clean invisible/typo/lexical slop
python3 detect.py draft.txt                  # score 5 human signals (EN + ID)
python3 detect.py before.txt after.txt       # prove before/after improvement
```

Both read `slop.json`: 18 invisible character classes, 11 typographic
substitutions, the core AI slop lexicon, and a TikTok-specific block catching
For You bait, wait-bait, and algorithm clichés. Edit `slop.json` freely to match
your voice.

## Why this matters on TikTok

TikTok lines are short and spoken at ~175 words per minute. A single `"delve
into"`, `"in today's TikTok"`, or `"wait till the end"` inside a 20-second script
destroys credibility in beat one — viewers spot a ChatGPT-generated teleprompter
script faster than any detector ever could.

## What `humanize.py` removes automatically

1. **Invisible characters (18 classes + stray `Cf` chars).** Zero-width spaces/
   joiners, word joiners, soft hyphens, BOMs, Unicode tag characters, invisible
   separators, and non-breaking/narrow spaces that survive copy-paste.
2. **Typography (11 rules).** Em dash -> comma, en dash -> hyphen, curly quotes
   -> straight quotes, horizontal ellipsis -> `...`, bullet -> hyphen, `→` -> `->`,
   cleaning orphaned punctuation left behind.
3. **Slop lexicon + TikTok bait.** Strips stock words (`delve`, `leverage`,
   `robust`, `seamless`, `ecosystem`, `testament to`) and TikTok-specific
   slop (`"wait till the end"`, `"watch until the end"`, `"you won't believe
   number 3"`, `"tiktok made me buy it"`, `"run don't walk"`, `"don't let this
   flop"`, `"the tiktok algorithm"`, `"in today's tiktok"`, `"part 2 on my page"`,
   `"part 2 in bio"`), while keeping URLs untouched.

## What gets FLAGGED (never auto-rewritten)

Structural patterns require human judgement, so `humanize.py` flags them for
you to rewrite by hand:
- `"It's not just X, it's Y"` / `"Not only X but also Y"`
- Rule-of-three triads
- One-word rhetorical staging (`"The catch?"`)
- Video preambles (`"in today's TikTok I'm going to show you"`)
- Fake `"Part 2 in bio"` / `"Wait till the end"` hooks
- `#fyp` / `#foryou` / `#xyzbca` / hashtag walls (6+)
- Emoji bullet lists, 3+ ALL-CAPS shouted words, uniform sentence cadence

## The five detection checks (EN + Indonesian aware)

`detect.py` scores five signals 0-100 (higher = more human):

| check | what it measures |
| --- | --- |
| **BURSTINESS** | variation in sentence length (`cv >= 0.55` ideal) |
| **SPECIFICITY** | concrete figures (`$`, `Rp`, `rb`, `jt`, numbers, proper nouns) per 100 words |
| **SLOP DENSITY** | remaining lexicon hits per 100 words (0 = 100 score) |
| **FINGERPRINT** | invisible chars, em dashes, curly quotes, hard spaces per 1k chars |
| **VOICE** | spoken contractions / Indonesian casual voice + personal pronouns (`I`, `you`, `aku`, `kamu`, `saya`, `kita`) minus structural tells |

The overall HUMAN SCORE weights the mean at 60% and the **weakest single check**
at 40%. `PASS` requires `>= 70` overall with no individual check under `55`.

## Honest disclaimer

`detect.py` runs five local heuristics purely on the user's machine with zero
network calls. It is **not** GPTZero, Originality, Copyleaks, Winston, or
Turnitin, and cannot guarantee third-party verdicts or promise "undetectable"
output.

## Order of operations

1. `python3 humanize.py draft.txt -o clean.txt --report`
2. Rewrite every flagged structural tell by hand in natural speech.
3. Run `python3 detect.py draft.txt clean.txt` to prove the delta.
4. If not `PASS`, fix the named weakest signal and re-check (never do blind
   loops; rewrite wooden lines if it takes more than two passes).
5. Present both the clean text and the score summary.
