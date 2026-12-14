"""Builds the 8 companion slides + Story for 14 Dec 2026: IPL 2027 auction preview, the 4 players tipped to go highest."""
import pathlib
OUT = pathlib.Path(__file__).parent
N = 8
MONO = "font-family: 'JetBrains Mono', monospace"
GROT = "font-family: 'Space Grotesk', sans-serif"
TEAL, CORAL, AMBER, GREY = "#4FD1C5", "#F28C6B", "#F5B642", "#5A6880"
H = "@thesportsledger_official"
# name, short, initials, colour, text colour, role, last price label, last price, stats, source
P = [
    ("Matheesha Pathirana", "Pathirana", "MP", "#4A2C7A", "#F3F0E8", "SRI LANKA · DEATH-OVERS PACER", "Last price: ₹18 cr, KKR, 2026 auction", 18,
     [("IPL wickets", "47"), ("IPL matches", "33"), ("Balls bowled in IPL 2026", "8", 1)], "myKhel · Outlook India"),
    ("Ben Stokes", "Stokes", "BS", "#F2C21B", "#0E1726", "ENGLAND · ALL-ROUNDER", "Last price: ₹16.25 cr, CSK, 2023", 16.25,
     [("IPL runs · hundreds", "935 · 2"), ("IPL wickets", "28"), ("Last IPL season", "2023", 1)], "myKhel · Outlook India"),
    ("Deepak Chahar", "Chahar", "DC", "#004BA0", "#F3F0E8", "INDIA · NEW-BALL SWING BOWLER", "Last price: ₹9.25 cr, MI", 9.25,
     [("IPL wickets", "96"), ("IPL matches", "103"), ("Economy, IPL 2026", "10.39", 1)], "myKhel · Wisden"),
    ("Avesh Khan", "Avesh Khan", "AK", "#1C8FD6", "#F3F0E8", "INDIA · PACER", "Last pay: ₹9.75 cr, LSG", 9.75,
     [("IPL wickets", "93"), ("IPL matches", "83"), ("Economy, IPL 2026", "11.07", 1)], "myKhel · Outlook India"),
]


def page(i, body, foot, bg="#0E1726", fg="#F3F0E8", rule="#26344D", muted="#9AA6B8"):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>
<div style="width:1080px;height:1350px;box-sizing:border-box;padding:88px;background:{bg};color:{fg};font-family:Inter,sans-serif;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden">
<div style="display:flex;justify-content:space-between;align-items:center;padding-bottom:24px;border-bottom:1px solid {rule};{MONO};font-size:22px;letter-spacing:.12em;color:{muted}"><span>THE SPORTS LEDGER</span><span>{i:02d} / {N:02d}</span></div>
{body}
<div style="display:flex;justify-content:space-between;align-items:center;gap:32px;{MONO};font-size:22px;color:{muted}">{foot}</div>
</div></body></html>"""


def kicker(t, c=AMBER): return f'<span style="{MONO};font-size:22px;letter-spacing:.12em;color:{c}">{t}</span>'
def head(t, size=72): return f'<p style="margin:0;{GROT};font-weight:700;font-size:{size}px;line-height:1.04;letter-spacing:-.03em">{t}</p>'
SWIPE = f'<span style="display:flex;align-items:center;gap:14px;font-size:26px;color:{AMBER}">SWIPE <svg aria-hidden="true" width="40" height="24" viewBox="0 0 40 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12h34M26 3l10 9-10 9"></path></svg></span>'

S = []
# 01 absurd-unit cover
S.append(page(1, f"""<div style="display:flex;flex-direction:column;gap:30px">
<span style="align-self:flex-start;{MONO};font-size:22px;letter-spacing:.12em;color:{AMBER};border:2px solid {AMBER};border-radius:999px;padding:10px 20px">SPORTS STATS · IPL AUCTION 16 DEC</span>
<p style="margin:0;{GROT};font-weight:700;font-size:190px;line-height:.95;letter-spacing:-.045em;color:{AMBER}">₹18 crore</p>
<p style="margin:0;{GROT};font-weight:700;font-size:120px;line-height:1;letter-spacing:-.04em">for 8 balls.</p>
<p style="margin:10px 0 0;font-size:38px;line-height:1.3;color:#B7C0CE;max-width:880px">That was Matheesha Pathirana's IPL 2026. On Wednesday he's one of 4 players tipped to go highest, all starting at ₹2 crore.</p></div>""",
f'<span>{H}</span>{SWIPE}'))

# 02 dumbbell: last price vs base
W = 860
rows = []
for p in P:
    x2, x1 = 2 / 18 * W, p[7] / 18 * W
    rows.append(f"""<div><div style="display:flex;justify-content:space-between;font-size:32px;font-weight:600"><span>{p[1]}</span><span style="{GROT};font-weight:700;color:{CORAL}">₹{p[7]:g} cr</span></div>
<div style="position:relative;height:44px;margin-top:10px"><div style="position:absolute;top:20px;left:0;right:0;height:3px;background:#26344D"></div>
<div style="position:absolute;top:18px;left:{18+x2:.0f}px;width:{x1-x2:.0f}px;height:7px;background:{GREY}"></div>
<div style="position:absolute;top:4px;left:{x2:.0f}px;width:36px;height:36px;border-radius:50%;background:{AMBER}"></div>
<div style="position:absolute;top:4px;left:{x1:.0f}px;width:36px;height:36px;border-radius:50%;background:{CORAL}"></div></div></div>""")
S.append(page(2, f"""<div style="display:flex;flex-direction:column;gap:40px"><div style="display:flex;flex-direction:column;gap:16px">{kicker("LAST PRICE OR PAY VS ₹2 CR BASE PRICE")}
{head("They cost ₹53.25 crore last time. Now ₹2 crore each.", 70)}</div>
<div style="display:flex;flex-direction:column;gap:30px">{"".join(rows)}</div>
<div style="display:flex;gap:40px;font-size:28px;color:#B7C0CE"><span><span style="color:{AMBER}">●</span> ₹2 cr base price</span><span><span style="color:{CORAL}">●</span> last price or pay</span></div></div>""",
f"<span>{H}</span><span>myKhel · Outlook India · Wisden</span>"))


# 03-06 player cards (no-photo design with a photo slot)
def card(i, p):
    stats = "".join(f"""<div style="display:flex;justify-content:space-between;align-items:baseline;padding:16px 0;border-top:1px solid #26344D">
<span style="font-size:32px;color:#B7C0CE">{s[0]}</span><span style="{GROT};font-weight:700;font-size:54px;color:{AMBER if len(s) > 2 else '#F3F0E8'}">{s[1]}</span></div>""" for s in p[8])
    return page(i, f"""<div style="display:flex;flex-direction:column;gap:26px">{kicker(f"TIPPED TO GO HIGHEST · {i-2} OF 4")}
<div style="background:#16223A;border-radius:28px;overflow:hidden">
<div style="height:300px;background:{p[3]};color:{p[4]};display:flex;align-items:center;justify-content:center;{GROT};font-weight:700;font-size:160px;letter-spacing:-.02em">{p[2]}</div>
<div style="padding:30px 40px 14px">
<p style="margin:0;{GROT};font-weight:700;font-size:68px;line-height:1;letter-spacing:-.03em">{p[0]}</p>
<p style="margin:14px 0 18px;{MONO};font-size:22px;letter-spacing:.12em;color:#9AA6B8">{p[5]}</p>{stats}</div></div>
<div style="display:flex;justify-content:space-between;align-items:baseline"><span style="font-size:30px;color:#B7C0CE">{p[6]}</span>
<span style="{GROT};font-weight:700;font-size:44px">Base: <span style="color:{AMBER}">₹2 cr</span></span></div></div>""",
                f"<span>{H}</span><span>{p[9]}</span>")


for k, p in enumerate(P):
    S.append(card(3 + k, p))

# 07 amber twist
S.append(page(7, f"""<div style="display:flex;flex-direction:column;gap:26px">{kicker("FORM CHECK · SYED MUSHTAQ ALI TROPHY 2026", "#0E1726")}
{head("One of the four is already in rhythm", 84)}
<p style="margin:30px 0 0;{GROT};font-weight:700;font-size:190px;line-height:.95;letter-spacing:-.045em">12 wickets</p>
<p style="margin:0;{GROT};font-weight:700;font-size:64px">in 7 games, economy 7.13</p>
<div style="margin-top:20px;background:rgba(14,23,38,.1);border-radius:20px;padding:28px 34px;font-size:36px;font-weight:500;line-height:1.3">Deepak Chahar, bowling for Rajasthan, weeks after Mumbai Indians released him. In IPL 2026 his economy was 10.39.</div></div>""",
f"<span>{H}</span><span>Wisden (30 Nov 2026) · myKhel</span>", bg=AMBER, fg="#0E1726", rule="#0E1726", muted="#0E1726"))

# 08 close
opts = "".join(f'<div style="background:#16223A;border-radius:18px;padding:24px 28px;{GROT};font-weight:700;font-size:44px">{n}</div>' for n in ["1 · Pathirana", "2 · Stokes", "3 · Chahar", "4 · Avesh Khan"])
S.append(page(8, f"""<div style="display:flex;flex-direction:column;gap:30px">{kicker("YOUR CALL · WED 16 DEC, GOA")}
{head("Who goes for the most on Wednesday?", 84)}
<div style="display:grid;grid-template-columns:1fr 1fr;gap:18px">{opts}</div>
<p style="margin:0;font-size:32px;line-height:1.35;color:#B7C0CE">Comment the number and the price. 282 players, 66 slots (25 overseas). The record to beat: Rishabh Pant, ₹27 cr (2025).</p>
<p style="margin:0;{MONO};font-size:22px;letter-spacing:.06em;line-height:1.6;color:#9AA6B8">SOURCES: OUTLOOK INDIA · THE FEDERAL · ETV BHARAT · MYKHEL · WISDEN · NEWS24</p></div>""",
f"<span>{H}</span><span>Predictions are previews, not prices</span>"))

for k, h in enumerate(S, 1):
    (OUT / f"{k:02d}.html").write_text(h)

# Story 1080x1920
story = f"""<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>
<div style="width:1080px;height:1920px;box-sizing:border-box;padding:260px 88px 420px;background:#0E1726;color:#F3F0E8;font-family:Inter,sans-serif;display:flex;flex-direction:column;gap:40px">
<div style="display:flex;justify-content:space-between;padding-bottom:24px;border-bottom:1px solid #26344D;{MONO};font-size:24px;letter-spacing:.12em;color:#9AA6B8"><span>THE SPORTS LEDGER</span><span>IPL AUCTION · WED 16 DEC</span></div>
{kicker("PREDICT THE TOP BUY")}
<p style="margin:0;{GROT};font-weight:700;font-size:112px;line-height:1.02;letter-spacing:-.035em">Who goes for the most<span style="color:{AMBER}">?</span></p>
<p style="margin:0;font-size:40px;line-height:1.3;color:#B7C0CE">All four start at ₹2 crore. Last time they cost ₹53.25 crore between them.</p>
<div style="flex:1;border:3px dashed #26344D;border-radius:28px;display:flex;align-items:center;justify-content:center;{MONO};font-size:24px;letter-spacing:.12em;color:#5A6880">QUIZ STICKER HERE</div>
<p style="margin:0;{MONO};font-size:22px;letter-spacing:.12em;color:#9AA6B8">FULL BREAKDOWN IN THE REEL · @THESPORTSLEDGER_OFFICIAL</p></div></body></html>"""
(OUT / "story.html").write_text(story)
print("built", len(S), "slides + story")
