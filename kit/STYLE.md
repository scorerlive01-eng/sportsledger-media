# The Sports Ledger — house style

Page: @thesportsledger_official. Positioning: "The data and money behind the game."
Audience: Indian sports fans who like business and numbers. Global comparisons welcome, Indian base.

## Format
- Every slide is 1080 × 1350 px (4:5). Carousels: 5–8 slides. Stat cards: 1 slide.
- Start every new post by copying the closest file in `kit/templates/` and changing the content.
  `carousel-slide-01.html` = hook slide, `-02`…`-06` = data slides (big number, cards, bars),
  `-05` = the amber "twist" slide, `-07` = closing slide with sources. `stat-card.html` = single image.
- Render with `python3 kit/render.py <out_dir> slide1.html slide2.html …`, then LOOK at every JPEG
  before showing it. Nothing may overflow or touch the 88 px margin; content must fit comfortably.

## Colours
- Background navy `#0E1726`; cards `#16223A`; divider lines `#26344D`.
- Text off-white `#F3F0E8`; secondary text `#B7C0CE`; labels `#9AA6B8`.
- Accent amber `#F5B642` (main). Chart colours: teal `#4FD1C5`, coral `#F28C6B`, grey `#5A6880`.
- One amber-background slide per carousel at most (the twist), navy text on it.

## Type
- Headlines and big numbers: Space Grotesk 700 (500 for softer lines), tight letter-spacing.
- Body: Inter 400–600. Labels, header, footer: JetBrains Mono 500, uppercase, letter-spacing 0.12em.
- Sizes: hook number 150–190 px, headlines 68–92 px, body 28–40 px, labels 22 px. Nothing under 22 px.

## Every slide
- Header: "THE SPORTS LEDGER" left, slide count ("02 / 07") or "STAT CARD" right, thin rule under it.
- Footer: "@thesportsledger_official" left, source line right.
- No emoji on slides, no stock photos, no photos of real people, no team logos or league marks.
- Charts are real and proportional (bar lengths/heights computed from the numbers).

## Facts
- Every number is looked up fresh and cited on the slide footer and in the caption.
- Use ranges where sources disagree; mark single-source figures "as reported".
- Never invent a statistic. If a figure can't be confirmed, drop it or rephrase.

## Caption
- Line 1: the hook (a surprising claim or number). Then 2–4 short lines of the key numbers.
- A question to drive comments. A "save this" line when useful. A sources line.
- 8–15 hashtags, always ending with #TheSportsLedger. Max 2,200 characters.
- Alt text: one plain sentence describing the chart and its numbers.

## Pillars
- Money Monday: how leagues, clubs and athletes make money.
- Stat Card (Wed): one striking number, single image.
- Deep Dive (Fri): 6–8 slide carousel on one big story.
- Rising Sports (Sun): padel, pickleball, kabaddi, women's sport, esports as industries.
