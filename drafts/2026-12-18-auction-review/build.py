"""Builds the 6 companion slides + Story for 18 Dec 2026: IPL 2027 auction review, did teams buy runs, wickets or hype?
Data: Business Standard sold list (68 players, Rs 223.25 cr, roles as listed); role sums are ours (sold.csv)."""
import pathlib
OUT = pathlib.Path(__file__).parent
N = 6
MONO = "font-family: 'JetBrains Mono', monospace"
GROT = "font-family: 'Space Grotesk', sans-serif"
TEAL, CORAL, AMBER, GREY = "#4FD1C5", "#F28C6B", "#F5B642", "#5A6880"
H = "@thesportsledger_official"
ROLES = [("Bowlers", 118.55, 27), ("All-rounders", 46.70, 18), ("Batters", 30.35, 18), ("Keepers", 27.65, 5)]
TOTAL = 223.25
TOP = [("Matheesha Pathirana", "MI", "BOWLER", 28), ("Sonny Baker", "DC", "BOWLER", 24), ("Siddharth Joon", "LSG", "KEEPER", 19.75),
       ("B. Yeswanth", "SRH", "BOWLER", 15.25), ("Nahid Rana", "RR", "BOWLER", 15)]


def page(i, body, foot, bg="#0E1726", fg="#F3F0E8", rule="#26344D", muted="#9AA6B8"):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>
<div style="width:1080px;height:1350px;box-sizing:border-box;padding:88px;background:{bg};color:{fg};font-family:Inter,sans-serif;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden">
<div style="display:flex;justify-content:space-between;align-items:center;padding-bottom:24px;border-bottom:1px solid {rule};{MONO};font-size:22px;letter-spacing:.12em;color:{muted}"><span>THE SPORTS LEDGER</span><span>{i:02d} / {N:02d}</span></div>
{body}
<div style="display:flex;justify-content:space-between;align-items:center;gap:32px;{MONO};font-size:22px;color:{muted}">{foot}</div>
</div></body></html>"""


def kicker(t, c=AMBER): return f'<span style="{MONO};font-size:22px;letter-spacing:.12em;color:{c}">{t}</span>'
def head(t, size=72): return f'<p style="margin:0;{GROT};font-weight:700;font-size:{size}px;line-height:1.04;letter-spacing:-.03em">{t}</p>'
def cr(v): return f"{v:g}" if v == int(v) else f"{v:.2f}"
SWIPE = f'<span style="display:flex;align-items:center;gap:14px;font-size:26px;color:{AMBER}">SWIPE <svg aria-hidden="true" width="40" height="24" viewBox="0 0 40 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12h34M26 3l10 9-10 9"></path></svg></span>'
SRC = "Business Standard · our sums"
S = []

# 01 tiny-chart cover: 100% stacked bar, bowlers amber
W = 904
segs = "".join(f'<div style="width:{v / TOTAL * W:.0f}px;height:100%;background:{AMBER if k == 0 else ["", "#5A6880", "#4A5870", "#3B4860"][k]};border-right:{"0" if k == 3 else "3px solid #0E1726"};box-sizing:border-box"></div>' for k, (n, v, p) in enumerate(ROLES))
labels = "".join(f'<div style="width:{v / TOTAL * W:.0f}px;font-size:{30 if k == 0 else 24}px;color:{AMBER if k == 0 else "#B7C0CE"};{GROT if k == 0 else ""};font-weight:{700 if k == 0 else 500}">{["Bowlers 53%", "AR 21%", "Bat 14%", "WK 12%"][k]}</div>' for k, (n, v, p) in enumerate(ROLES))
S.append(page(1, f"""<div style="display:flex;flex-direction:column;gap:34px">
<span style="align-self:flex-start;{MONO};font-size:22px;letter-spacing:.12em;color:{AMBER};border:2px solid {AMBER};border-radius:999px;padding:10px 20px">SPORTS STATS · IPL AUCTION REVIEW</span>
{head("Runs, wickets or hype? Teams bought wickets.", 92)}
<div style="display:flex;height:120px;width:{W}px;border-radius:14px;overflow:hidden;margin-top:20px">{segs}</div>
<div style="display:flex;width:{W}px;margin-top:-14px">{labels}</div>
<p style="margin:10px 0 0;font-size:36px;line-height:1.35;color:#B7C0CE;max-width:880px">₹53 of every ₹100 spent at the 16 Dec auction went on bowlers. Specialist batters got ₹14.</p></div>""",
f'<span>{H}</span>{SWIPE}'))

# 02 role bars
rows = "".join(f"""<div><div style="display:flex;justify-content:space-between;align-items:baseline"><span style="font-size:36px;font-weight:600;color:{'#F3F0E8' if k == 0 else '#B7C0CE'}">{n}</span><span style="{MONO};font-size:22px;color:#9AA6B8">{p} PLAYERS</span></div>
<div style="display:flex;align-items:center;margin-top:12px"><div style="width:{v / 118.55 * 600:.0f}px;height:60px;border-radius:8px;background:{AMBER if k == 0 else GREY}"></div><span style="{GROT};font-weight:700;font-size:44px;margin-left:20px;color:{AMBER if k == 0 else '#F3F0E8'}">₹{cr(v)} cr</span></div></div>""" for k, (n, v, p) in enumerate(ROLES))
S.append(page(2, f"""<div style="display:flex;flex-direction:column;gap:46px"><div style="display:flex;flex-direction:column;gap:16px">{kicker("WHERE ₹223.25 CRORE WENT, BY ROLE")}
{head("Bowlers got ₹118.55 crore, more than everyone else combined", 70)}</div>
<div style="display:flex;flex-direction:column;gap:32px">{rows}</div>
<div style="background:#16223A;border-radius:20px;padding:28px 34px;font-size:30px;line-height:1.4;color:#D6DCE5">68 players sold. Roles as listed by Business Standard; Stokes counts as an all-rounder, Joon as a keeper.</div></div>""",
f"<span>{H}</span><span>{SRC}</span>"))

# 03 top 5
rows = "".join(f"""<div><div style="display:flex;justify-content:space-between;font-size:34px;font-weight:600"><span>{n} <span style="{MONO};font-size:22px;color:#9AA6B8">{tm}</span></span><span style="{MONO};font-size:22px;letter-spacing:.12em;color:{TEAL if r == 'BOWLER' else '#9AA6B8'}">{r}</span></div>
<div style="display:flex;align-items:center;margin-top:10px"><div style="width:{v / 28 * 640:.0f}px;height:48px;border-radius:8px;background:{TEAL if r == 'BOWLER' else GREY}"></div><span style="{GROT};font-weight:700;font-size:42px;margin-left:18px">₹{cr(v)} cr</span></div></div>""" for n, tm, r, v in TOP)
S.append(page(3, f"""<div style="display:flex;flex-direction:column;gap:46px"><div style="display:flex;flex-direction:column;gap:16px">{kicker("TOP 5 BUYS, ₹ CRORE")}
{head("Four of the five priciest buys are bowlers", 72)}</div>
<div style="display:flex;flex-direction:column;gap:30px">{rows}</div>
<div style="background:#16223A;border-radius:20px;padding:28px 34px;font-size:30px;line-height:1.4;color:#D6DCE5">The four bowlers cost <span style="color:{AMBER};font-weight:600">₹82.25 crore</span>, more than a third of the whole auction.</div></div>""",
f"<span>{H}</span><span>Business Standard</span>"))

# 04 waffle: uncapped share 36
dots = "".join(f'<div style="width:46px;height:46px;border-radius:50%;background:{AMBER if k < 36 else "#26344D"}"></div>' for k in range(100))
S.append(page(4, f"""<div style="display:flex;flex-direction:column;gap:48px"><div style="display:flex;flex-direction:column;gap:16px">{kicker("THE HYPE BILL")}
{head("₹36 of every ₹100 went on uncapped players", 72)}</div>
<div style="display:flex;gap:56px;align-items:center"><div role="img" aria-label="36 of 100 dots highlighted" style="display:grid;grid-template-columns:repeat(10,46px);gap:14px">{dots}</div>
<div style="display:flex;flex-direction:column;gap:28px;font-size:30px;line-height:1.35;color:#B7C0CE">
<div><span style="display:inline-block;width:26px;height:26px;border-radius:50%;background:{AMBER};vertical-align:-3px;margin-right:14px"></span>43 uncapped players: ₹79.85&nbsp;cr</div>
<div><span style="display:inline-block;width:26px;height:26px;border-radius:50%;background:#26344D;vertical-align:-3px;margin-right:14px"></span>25 capped players: ₹143.40&nbsp;cr</div></div></div>
<div style="background:#16223A;border-radius:20px;padding:28px 34px;font-size:30px;line-height:1.4;color:#D6DCE5">Uncapped = yet to play international cricket. 29 of the 68 buys went at the ₹30 lakh minimum.</div></div>""",
f"<span>{H}</span><span>Business Standard</span>"))

# 05 amber twist
TW = [("Siddharth Joon + B. Yeswanth, 2 uncapped", 35), ("All 18 specialist batters", 30.35)]
bars = "".join(f"""<div><div style="font-size:34px;font-weight:600">{n}</div>
<div style="display:flex;align-items:center;margin-top:14px"><div style="width:{v / 35 * 640:.0f}px;height:72px;border-radius:10px;background:{'#0E1726' if k == 0 else 'transparent'};border:4px solid #0E1726;box-sizing:border-box"></div><span style="{GROT};font-weight:700;font-size:50px;margin-left:20px">₹{cr(v)} cr</span></div></div>""" for k, (n, v) in enumerate(TW))
S.append(page(5, f"""<div style="display:flex;flex-direction:column;gap:46px"><div style="display:flex;flex-direction:column;gap:16px">{kicker("THE TWIST", "#0E1726")}
{head("Two uncapped players cost more than all 18 batters", 80)}</div>
<div style="display:flex;flex-direction:column;gap:40px">{bars}</div>
<p style="margin:0;font-size:32px;line-height:1.4;font-weight:500">Joon, 20, keeper-batter, LSG: ₹19.75 cr. Yeswanth, 21, Andhra leg-spinner, SRH: ₹15.25 cr. Both went for 50× their ₹30 lakh base or more.</p></div>""",
f"<span>{H}</span><span>Business Standard · Khelnow</span>", bg=AMBER, fg="#0E1726", rule="#0E1726", muted="#0E1726"))

# 06 close
S.append(page(6, f"""<div style="display:flex;flex-direction:column;gap:40px">{kicker("YOUR CALL")}
{head("Did teams get it right?", 92)}
<p style="margin:0;{GROT};font-weight:700;font-size:64px;line-height:1.1;color:{AMBER}">Comment RUNS, WICKETS or HYPE: what wins IPL 2027?</p>
<div style="border-top:1px solid #26344D;padding-top:30px;font-size:26px;line-height:1.5;color:#B7C0CE">Sources: Business Standard sold list (16 Dec 2026, 68 players, ₹223.25 cr; Brut reports ₹221.45 cr); Khelnow (Yeswanth). Role totals are our sums of the sold list.</div></div>""",
f"<span>{H}</span><span>Watch the Reel</span>"))

for k, html in enumerate(S, 1):
    (OUT / f"{k:02d}.html").write_text(html)

# Story (1080 x 1920)
(OUT / "story.html").write_text(f"""<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0}}#s{{width:1080px;height:1920px;background:#0E1726;color:#F3F0E8;font-family:Inter,sans-serif;position:relative;overflow:hidden}}
.mono{{{MONO};letter-spacing:.12em}}.g{{{GROT};font-weight:700;letter-spacing:-.035em}}
</style></head><body><div id="s">
<div class="mono" style="position:absolute;left:88px;right:88px;top:240px;display:flex;justify-content:space-between;font-size:26px;color:#9AA6B8;padding-bottom:24px;border-bottom:1px solid #26344D"><span>THE SPORTS LEDGER</span><span>STORY QUIZ</span></div>
<div style="position:absolute;left:88px;right:88px;top:380px">
<div class="mono" style="font-size:28px;color:{AMBER}">IPL AUCTION · ₹223 CRORE SPENT</div>
<div class="g" style="font-size:104px;line-height:1.02;margin-top:34px">Runs, wickets or hype?</div>
<div style="font-size:46px;color:#B7C0CE;margin-top:36px;line-height:1.3">Which got the most auction money?</div>
<div style="margin-top:60px;height:420px;border:3px dashed #26344D;border-radius:24px;display:flex;align-items:center;justify-content:center"><span class="mono" style="font-size:24px;color:#5A6880">QUIZ STICKER HERE</span></div>
</div>
<div class="mono" style="position:absolute;left:88px;bottom:400px;font-size:24px;color:#9AA6B8">@THESPORTSLEDGER_OFFICIAL · ANSWER IN THE NEW REEL</div>
</div></body></html>""")
print("built", len(S), "slides + story")
