# The Sports Ledger — design and story playbook

Read this with `STYLE.md` before every draft. STYLE.md sets the rules (colours, fonts, sizes, facts,
images); this file is the menu of proven ideas for making each post as good as possible. If the two ever
differ, STYLE.md wins. Source: the Design Inspiration Playbook doc (claude.ai/artifact/TmZm3WbhYFTCUJTW7cjEtT).

## 0. Plan before you design (write this down for yourself first)
1. **The finding** in one sentence with its number ("IPL media rights grew 6× in 15 years").
2. **Cover type** (section 1) — different from the last post's cover.
3. **Arc** (section 2) for carousels, or the single chart for a stat card.
4. **Chart per slide** (section 3) — one chart per slide, chosen by the question it answers.
5. **Why would someone save or share this?** If there's no answer, sharpen the finding.

## 1. Cover types — rotate them so the grid never looks the same
Slides 1 AND 2 must both work as hooks: Instagram re-shows slide 2 to people who skipped slide 1.

| # | Cover | Formula | Example |
|---|---|---|---|
| 1 | Absurd unit | Big number re-expressed per tiny unit | "Every ball bowled in the IPL is worth ₹49 lakh" |
| 2 | Versus | Two numbers side by side, one small, one huge (`versus.html`) | "[Player]'s price, then vs now" |
| 3 | Question | A question the carousel answers, no number | "Why do most ISL clubs lose money every year?" |
| 4 | Ranking teaser | "Top N" with #1 hidden | "The 5 richest cricket boards. #1 isn't close." |
| 5 | Myth | Common belief in quotes + "Not quite." | "'Franchises earn from ticket sales.' Not really." |
| 6 | Tiny chart | One bold chart, one highlighted point, headline above | Media-rights line, final point amber |

Every cover: headline states the finding in under 12 words; one amber element only; keep the pillar
pill (MONEY MONDAY, DEEP DIVE…); slide 2 gives an answer or a second surprise, never a definition.

## 2. Carousel arcs — pick one per carousel (5–8 slides)
**A. Money map (Money Monday)** — how a league, club or athlete makes money.
1 hook · 2 the total (number + year + growth) · 3 the split (100% stacked bar) · 4 the biggest stream,
zoomed in · 5 amber twist (surprising cost, loss or dependency) · 6 comparison with a global peer
(IPL vs NFL, ISL vs MLS) · 7 takeaway + sources.

**B. Ranking (best for saves)** — a top-N counted down.
1 "Top N" teaser, #1 hidden · 2 how we ranked it (one metric, one source) · 3–5 countdown, 2–3 items per
slide with proportional bars · 6 amber twist: #1 and its gap to #2 · 7 full ranked chart on one slide
(the "save this" slide) + sources.

**C. Timeline (Deep Dive)** — how a number changed.
1 then vs now · 2 full-period line, nothing highlighted · 3–5 one turning point per slide, same chart,
that moment amber + one-line annotation · 6 amber twist: what's next or the counter-trend · 7 takeaway + sources.

**D. Myth-buster (Rising Sports, drives comments)**
1 the myth in quotes · 2 why people believe it (one number) · 3–4 the real numbers · 5 amber twist: the
actual answer · 6 what it means for fans, players or investors · 7 question to the audience + sources.

**E. Player cards (rankings of players, auction buys)** — cover image (stock/AI per STYLE.md) → one card
per player (STYLE.md "Player cards") → full ranked chart → takeaway + sources.

## 3. Chart chooser — the question decides the chart
| Question the slide answers | Chart | Template |
|---|---|---|
| How big is it? | Hero number (150–190 px) + one comparison line | `carousel-slide-01`, `stat-card` |
| What is it made of? | 100% stacked bar, one row; label inside segments ≥15% wide, outside otherwise | `carousel-slide-03` |
| Who's biggest? | Horizontal ranked bars, max 8, #1 amber, rest grey, values at bar ends | `ranked-bars` |
| How did it change? | Line/columns, 5–20 points, only first and last labelled, final point amber, no gridlines | `line-trend` |
| How do two things compare? | Versus split screen or paired bars, teal vs coral, values on top | `versus` |
| What's the gap? | Dumbbell: two dots joined by a line (e.g. before vs after auction price) | build from `ranked-bars` |
| How small is a share? | 10 × 10 waffle, the share in amber ("X in 100") | `waffle-100` |
| What does it cost per unit? | Unit chart, one simple square per ₹1 crore (shapes, never logos) | build from `waffle-100` |

Never on a phone: Sankeys, chord diagrams, pies with many slices, grids of small charts.

**Graphics-desk rules (Economist/FT standard)**
- Highlight one, grey the rest: one amber series or bar, everything else `#5A6880`.
- The headline is the finding, never the topic.
- Label directly next to lines or inside bars; no legends.
- Drop gridlines and most ticks; show only the values the reader needs.
- Annotate the moment: thin line + 22 px mono label ("2017: Star wins rights").
- Bar axes start at zero; all lengths proportional.
- One chart per slide, and the slide's headline explains it.

## 4. Type, colour and layout in use
- Per slide, top to bottom: kicker (JetBrains Mono 22–24 px, amber, caps, names the section) →
  headline (Space Grotesk 700, 68–92 px, the finding) → chart or hero number → takeaway line
  (Inter 500, 28–36 px, the "so what", optionally in a `#16223A` card) → footer (mono 22 px, handle left,
  source right).
- Colour roles, fixed so followers learn the code: amber = look here; teal = growth / the subject / "us";
  coral = cost, loss, decline / the comparison; grey = context. Never let teal vs coral be the only
  difference between two things: add a text label too (colour-blind readers).
- Left-align text; centre only stat cards. Headline in the same position on every data slide.
- Max ~25 words of body text per data slide — split the slide if it needs more.
- Keep the bottom ~15% light: Instagram's dots and caption preview sit there.
- Source on every chart slide (short form in the footer); full sources in the caption and closing slide.
- Indian framing: ₹ with lakh/crore, plus a relatable comparison ("that's more than X") where it helps.

## 5. Captions and engagement
- Instagram allows max 5 hashtags per post (since Dec 2025); use 3–5, ending #TheSportsLedger.
- First line is searchable: the words people search for ("IPL team revenue", "how do IPL teams make money").
- Ask a question with a side to take: "Is ₹27 crore for one player good business?" beats "Thoughts?"
- "Save this" only on rankings and reference posts, where there's a reason to come back.
- Carousels get ~9× the saves of single images; questions draw ~37% more comments; ~70% of views come
  in the first 3 days (Metricool 2026 study via eMarketer). Remind Gaurav to reply to early comments.

Caption template:
```
[Hook: the surprising number, in words a fan would say out loud]

[2–4 short lines: the key numbers, one per line]

[One line of "so what"]

[Question with an easy, opinionated answer]

[Save this… — rankings/reference posts only]

Sources: [short list]

#[3–5 hashtags ending] #TheSportsLedger
```

## 6. Series that build habit
Repeat formats so readers learn to read them instantly (as Swiss Ramble and Front Office Sports do).
Candidate sub-series: **Franchise Files** (one IPL team's money, same 6 charts in the same order every
time), **Auction Maths** (price per run/wicket, value vs spend). Suggest one to Gaurav when a topic fits.

## 7. Reference creators — what to learn, never what to copy
Learn the approach; never copy names, branding, layouts pixel-for-pixel or artwork.
- The Swiss Ramble — a fixed set of club-finance charts in the same order for every club.
- Huddle Up — one sharp business thesis per post, told as a story with a few numbers.
- Front Office Sports — news-speed stat cards on breaking deals within 24 hours.
- Visual Capitalist — rankings as visuals, a one-line takeaway under every chart.
- Statista — question headlines, one chart per graphic, a clear source line.
- Finshots — money explained to Indian readers in plain words, lakh/crore, everyday comparisons.
- The Economist / FT graphics desks — finding-as-headline, highlight one series and grey the rest.

## 8. Pre-publish checklist — run it on the rendered JPEGs before showing Gaurav
- [ ] Cover is one of the six types and differs from the last post's cover
- [ ] Slide 2 works alone as a hook
- [ ] Every headline states a finding in under 12 words
- [ ] One amber element per slide (plus at most one amber twist slide)
- [ ] Every chart proportional, bars start at zero, labels direct, no legends
- [ ] Source line on every chart slide
- [ ] No text under 22 px (credit lines 18–20 px excepted); nothing touches the 88 px margin
- [ ] Bottom ~15% kept light; ≤ ~25 words of body text per data slide
- [ ] No real people's photos except ones Gaurav sent himself, credited on the card
- [ ] Caption: searchable first line, a question with a side to take, 3–5 hashtags, sources
- [ ] Alt text written
