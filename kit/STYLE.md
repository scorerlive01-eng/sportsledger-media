# The Sports Ledger — house style

Page: @thesportsledger_official. Positioning: "The data and money behind the game."
Audience: Indian sports fans who like numbers. About half the posts are pure sports (records, streaks,
match and tournament numbers, "who's better" debates settled with stats); the other half are money.
Global comparisons welcome, Indian base.

## Reels first (from 8 Dec 2026)
- Every post leads with a Reel: 1080 × 1920, 12–25 s, MP4 (H.264, 30 fps). The carousel or stat card is the
  companion post, made only when the topic needs the depth.
- Second 1 is the hook: the single biggest number or the quiz question on screen, moving, no intro, no logo.
- Build Reels in HTML + code animation (see PLAYBOOK.md section 9; copy
  `drafts/2026-12-06-wpl-business/reel/` as the starting point). Same colours, fonts and source rules as slides;
  keep text out of the top 220 px and bottom 380 px (Instagram UI).
- No music is added by us. Gaurav posts every Reel himself from the app so he can add trending audio
  (his standing choice, 9 Dec 2026): after his ok, send him the final MP4, cover and caption; never publish a Reel.

## Format
- Every slide is 1080 × 1350 px (4:5). Carousels: 5–8 slides. Stat cards: 1 slide.
- Start every new post by copying the closest file in `kit/templates/` and changing the content.
  `carousel-slide-01.html` = hook slide, `-02`…`-06` = data slides (big number, cards, bars),
  `-05` = the amber "twist" slide, `-07` = closing slide with sources. `stat-card.html` = single image.
  Chart templates (content in them is PLACEHOLDER; edit the data block at the bottom, sizes are computed):
  `ranked-bars.html` = top-N horizontal bars, #1 amber; `line-trend.html` = change over time with one
  annotated moment; `waffle-100.html` = 10 × 10 dot grid for "X in 100" shares; `versus.html` = two
  numbers side by side (works as a cover or a data slide).
  Match templates (content is PLACEHOLDER; edit the MATCH / NUM block, everything else is computed):
  `match-result.html` = result card with both scores, top performers and runs per over;
  `match-number.html` = "number of the match" on amber, with a dot grid ("share") or bars ("compare") as proof.
  Post them as a two-slide carousel (result, then number) or singly. The number may run up to 440 px here.
  Both print SAMPLE NUMBERS until `sample: false`; set that only when every figure is checked. If the result card
  shows DATA ERROR, the overs don't add up to the total: fix the data. Sportmonks data is cleared for our own
  Instagram and YouTube only, so don't cross-post these to Facebook without their OK.
- Design ideas (cover types, carousel arcs, chart chooser, captions, pre-publish checklist) live in
  `kit/PLAYBOOK.md`. Read it before every draft and run its checklist on the rendered slides.
- Render with `python3 kit/render.py <out_dir> slide1.html slide2.html …`, then LOOK at every JPEG
  before showing it. Nothing may overflow or touch the 88 px margin; content must fit comfortably.

## Colours
- Background navy `#0E1726`; cards `#16223A`; divider lines `#26344D`.
- Text off-white `#F3F0E8`; secondary text `#B7C0CE`; labels `#9AA6B8`.
- Accent amber `#F5B642` (main). Chart colours: teal `#4FD1C5`, coral `#F28C6B`, grey `#5A6880`.
- One amber-background slide per carousel at most (the twist), navy text on it.
- Colour roles: amber = "look here" (the one number or bar that matters), teal = growth / the subject,
  coral = cost, loss / the comparison, grey = context. Highlight one thing, grey the rest.

## Type
- Headlines and big numbers: Space Grotesk 700 (500 for softer lines), tight letter-spacing.
- Body: Inter 400–600. Labels, header, footer: JetBrains Mono 500, uppercase, letter-spacing 0.12em.
- Sizes: hook number 150–190 px, headlines 68–92 px, body 28–40 px, labels 22 px. Nothing under 22 px.

## Every slide
- Header: "THE SPORTS LEDGER" left, slide count ("02 / 07") or "STAT CARD" right, thin rule under it.
- Footer: "@thesportsledger_official" left, source line right.
- No emoji on slides, no stock photos, no photos of real people, no team logos or league marks.
- Charts are real and proportional (bar lengths/heights computed from the numbers), bar axes start at 0.
- Headlines state the finding ("X grew 6× in 15 years"), not the topic ("X 2008–2023").
- Source line on every chart slide, not only the closing slide.

## Facts
- Every number is looked up fresh and cited on the slide footer and in the caption.
- Use ranges where sources disagree; mark single-source figures "as reported".
- Never invent a statistic. If a figure can't be confirmed, drop it or rephrase.

## Caption
- Line 1: the hook (a surprising claim or number). Then 2–4 short lines of the key numbers.
- A question to drive comments. A "save this" line when useful. A sources line.
- 3–5 hashtags (Instagram's limit is 5 per post), always ending with #TheSportsLedger. Max 2,200 characters.
- Alt text: one plain sentence describing the chart and its numbers.

## Images
- Use images where they lift a post (e.g. "most expensive IPL buys"): a strong cover or background, then the numbers.
- Allowed sources:
  1. Free-licence stock photos of the sport, not of people: stadiums, pitch, ball, bat, distant crowds
     (e.g. Unsplash, Pexels; check each licence allows commercial use).
  2. AI-generated scenes (Higgsfield): auction paddles, gavels, rupee notes on a pitch, empty stadiums at dusk.
     Never a real player's face or likeness, never team or league logos.
- Never download or use photos of real people (players, owners, officials) from the web, whatever the site or
  licence, and never team/league photos from official websites.
- Darken or overlay photos (e.g. navy at 55–70% opacity) so the text stays readable; keep the house colours.

## Player cards
- Trading-card style, one player per card: name, price, team colours (no logo), role, the key stat.
- Every card has a photo slot. By default it shows the no-photo design (player initials on a team-colour block).
- A player photo is used ONLY if Gaurav sends it himself in the draft chat, with its credit and licence
  (e.g. from Wikimedia Commons, "Photo: <name>, CC BY-SA 4.0"). Place it, print the credit line on the card
  (JetBrains Mono, 18–20 px, bottom of the photo), and show the updated card before posting.
- With the draft, list each player with a Wikimedia Commons search link so he can pick photos quickly:
  https://commons.wikimedia.org/w/index.php?search=<Player+Name>&title=Special:MediaSearch&type=image
- A missing photo never holds up a post: the card goes out in the no-photo design.

## Pillars (about 50/50 sports and money)
- Sports Stats: records, streaks, match and tournament numbers, player comparisons, "best ever" debates
  settled with data. Live moments first (India matches, the auction, finals, records falling).
- Money: how leagues, clubs and athletes make money (deals, auctions, sponsors, media rights, valuations),
  including rising sports and women's sport.
- Fan Quiz: an interactive Reel (guess the price, higher or lower, guess the player or team from the numbers,
  this or that). The answer comes at the end; the caption asks for guesses in the comments.
