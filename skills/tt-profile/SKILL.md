---
name: tt-profile
description: >-
  Score a TikTok profile out of 100 against a 12-part TikTok-native rubric and
  rewrite what lost points - 30-character searchable Name field, strict
  80-character Bio limit, 3 Pinned videos, Playlists row, 1,000-follower link
  threshold check, and 3-column grid cover legibility. Use when the user says
  "optimize my TikTok profile", "fix my TikTok bio", "score my TikTok", or
  "why am I getting views but no followers".
---

# tt-profile

On TikTok, strangers arrive from a single For You video or Search query and
give your profile roughly two seconds before deciding to tap Follow, open a
Playlist, or bounce. A broken profile wastes every viral spike you earn.

## Input

Ask the user to paste or screenshot:
- Display Name (the bold searchable field, **not** `@handle`)
- `@handle`
- Current Bio text
- Follower count (needed for the 1,000-follower bio link rule) and whether
  their account is Personal/Creator or Business
- Current link destination (if unlocked)
- Creator Playlists row (if unlocked/created)
- Top 3 Pinned videos + first 9 video covers on the 3-column grid

Never log into TikTok on the user's behalf or ask for credentials.

## Score out of 100

Read `rubric.json` in this folder. Twelve TikTok-native items totaling 100
points. Score every item honestly — most unoptimized profiles land between 30
and 50, and inflated scores help nobody.

Print the score table first:

```
TIKTOK PROFILE SCORE  39/100

  name_field                  2/12   Name only ("Raka") — zero TikTok Search words
  bio_copy                    4/12   64 chars of vague labels ("Creator | Coffee | Tech")
  pinned_three                0/12   Nothing pinned; top 3 grid slots are random recent clips
  playlists_row               0/8    No Playlists active above grid
  link_in_bio                 4/8    Bio says "link in bio" at 640 followers (no clickable link yet!)
  cover_legibility            2/8    9 freeze-frames with zero centered cover titles
  ...
```

## Rewrite in fix-first descending order of points lost

1. **Display Name (strict 30-character limit; editable once per 7 days).**
   TikTok Search indexes this field heavily. Format:
   `{Name} | {Searched Niche/Topic}` (verify exact character count <= 30!).
   Give 3 crisp options and warn them about the 7-day edit cooldown before
   tapping Save.

2. **Bio (strict 80-character limit!).**
   TikTok cuts you off hard at **80 characters** — far shorter than other
   platforms. No room for filler adjectives or emoji bars.
   - Line 1: who this helps + concrete outcome.
   - Line 2: real proof number or clear next step.
   Verify exact character count (`<= 80` including line breaks!) for 3 options
   and run them through `/tt-human`.

3. **Three Pinned Videos.**
   The three highest-leverage grid slots:
   - **Pin 1 (Proof):** strongest real receipt, transformation, or case study.
   - **Pin 2 (Start Here / Offer):** clearest breakdown of what you teach or
     sell and who it is for.
   - **Pin 3 (FAQ / Viral Anchor):** best high-trust explanation or Reply-with-Video
     answering the #1 buyer question.

4. **Playlists Row & Cover Legibility.**
   - Name Creator Playlists after real TikTok Search phrases (`"Freelance Contracts"`,
     `"Belajar Excel Kerja"`). If under the Playlist unlock threshold, prep
     consistent `PART X/Y` titles so the grid still reads cleanly.
   - Keep 3-5 word grid cover text inside TikTok's center ~3:4 crop of `9:16`
     thumbnails so nothing gets clipped in the 3-column view.

5. **Link in Bio & 1,000-Follower Threshold Awareness.**
   - **Personal/Creator accounts need 1,000+ followers** before TikTok unlocks
     a clickable website link in bio. Never tell a 400-follower creator to
     "put a link in bio" — if they cannot add one yet, recommend a searchable
     brand/domain mention, pinned comment instruction, or note the trade-off of
     switching to a Business Account (unlocks bio link in many regions, but
     restricts trending Commercial Music Library sounds).
   - When unlocked: **one** clear destination matching the bio promise.

6. **Reply-with-Video & Conversion Readiness.**
   Check DM privacy alignment (non-mutuals often cannot DM on TikTok) and
   recommend keeping at least one crisp Reply-with-Video visible in the top 9.

## Output

Show the score table, exact character-counted rewrites (Name <= 30 chars, Bio
<= 80 chars), fix-first action checklist, and an honest post-rewrite projected
score (separating text fixes you can paste today from grid/pinned videos that
still need shooting).

Nothing is edited on TikTok automatically. The user pastes each field.
