"""Builds the 6 companion slides + Story for 11 Dec 2026: purse left before the 16 Dec IPL auction vs 2026 finish."""
import pathlib
OUT = pathlib.Path(__file__).parent
N = 6
MONO = "font-family: 'JetBrains Mono', monospace"
GROT = "font-family: 'Space Grotesk', sans-serif"
TEAL, CORAL, AMBER, GREY = "#4FD1C5", "#F28C6B", "#F5B642", "#5A6880"
T = [("LSG", 47.45, "10th"), ("KKR", 41.65, "7th"), ("SRH", 40.15, "3rd"), ("DC", 39.50, "6th"), ("MI", 32.60, "9th"),
     ("CSK", 28.05, "8th"), ("RR", 27.05, "4th"), ("PBKS", 18.60, "5th"), ("RCB", 14.15, "Champions"), ("GT", 8.75, "Runners-up")]

def page(i, body, foot, bg="#0E1726", fg="#F3F0E8", rule="#26344D", muted="#9AA6B8"):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>
<div style="width:1080px;height:1350px;box-sizing:border-box;padding:88px;background:{bg};color:{fg};font-family:Inter,sans-serif;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden">
<div style="display:flex;justify-content:space-between;align-items:center;padding-bottom:24px;border-bottom:1px solid {rule};{MONO};font-size:22px;letter-spacing:.12em;color:{muted}"><span>THE SPORTS LEDGER</span><span>{i:02d} / {N:02d}</span></div>
{body}
<div style="display:flex;justify-content:space-between;align-items:center;gap:32px;{MONO};font-size:22px;color:{muted}">{foot}</div>
</div></body></html>"""

def kicker(t, c=AMBER): return f'<span style="{MONO};font-size:22px;letter-spacing:.12em;color:{c}">{t}</span>'
def head(t, size=72): return f'<p style="margin:0;{GROT};font-weight:700;font-size:{size}px;line-height:1.04;letter-spacing:-.03em">{t}</p>'
H = "@thesportsledger_official"

def bars(mode):
    rows = []
    for n, v, f in T:
        c, tc, vc = GREY, "#B7C0CE", "#F3F0E8"
        if (mode == 0 and n == "LSG") or (mode == 1 and n == "RCB"): c, tc, vc = AMBER, "#F3F0E8", AMBER
        if mode == 1 and n == "GT": c, tc, vc = TEAL, "#F3F0E8", TEAL
        fc = AMBER if n == "RCB" else TEAL if n == "GT" else "#9AA6B8"
        fin = f'<span style="margin-left:auto;{MONO};font-size:22px;letter-spacing:.08em;color:{fc}">{f.upper()}</span>' if mode == 1 else ""
        rows.append(f'<div style="display:flex;align-items:center;height:48px"><span style="width:110px;{MONO};font-size:24px;color:{tc}">{n}</span>'
                    f'<div style="width:{v/47.45*440:.0f}px;height:40px;border-radius:7px;background:{c}"></div>'
                    f'<span style="{GROT};font-weight:700;font-size:30px;margin-left:16px;color:{vc}">₹{v:.2f}</span>{fin}</div>')
    return f'<div style="display:flex;flex-direction:column;gap:14px">{"".join(rows)}</div>'

S = []
# 01 myth cover
S.append(page(1, f"""<div style="display:flex;flex-direction:column;gap:34px">
<span style="align-self:flex-start;{MONO};font-size:22px;letter-spacing:.12em;color:{AMBER};border:2px solid {AMBER};border-radius:999px;padding:10px 20px">MONEY · IPL AUCTION 16 DEC</span>
<p style="margin:0;{GROT};font-weight:700;font-size:104px;line-height:1.02;letter-spacing:-.035em">“Spend big, win the IPL.”</p>
<p style="margin:0;{GROT};font-weight:700;font-size:150px;line-height:.95;letter-spacing:-.04em;color:{AMBER}">Not quite.</p>
<p style="margin:0;font-size:38px;line-height:1.3;color:#B7C0CE;max-width:860px">The team with the most money for Wednesday's auction finished last in 2026.</p></div>""",
f'<span>{H}</span><span style="display:flex;align-items:center;gap:14px;font-size:26px;color:{AMBER}">SWIPE <svg aria-hidden="true" width="40" height="24" viewBox="0 0 40 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12h34M26 3l10 9-10 9"></path></svg></span>'))
# 02 purses
S.append(page(2, f"""<div style="display:flex;flex-direction:column;gap:44px"><div style="display:flex;flex-direction:column;gap:16px">{kicker("PURSE LEFT FOR 16 DEC, ₹ CRORE")}
{head("LSG have ₹47.45 crore, the most of any team")}</div>{bars(0)}</div>""",
f"<span>{H}</span><span>Business Today · myKhel · News24</span>"))
# 03 purse vs finish
S.append(page(3, f"""<div style="display:flex;flex-direction:column;gap:44px"><div style="display:flex;flex-direction:column;gap:16px">{kicker("PURSE LEFT VS IPL 2026 FINISH")}
{head("The two 2026 finalists have the least to spend")}</div>{bars(1)}</div>""",
f"<span>{H}</span><span>Finish: NewsX table · IPLT20.com</span>"))
# 04 KKR
S.append(page(4, f"""<div style="display:flex;flex-direction:column;gap:30px">{kicker("LAST YEAR'S AUCTION, DEC 2025")}
{head("The biggest spender missed the playoffs", 80)}
<p style="margin:30px 0 0;{GROT};font-weight:700;font-size:170px;line-height:.95;letter-spacing:-.04em;color:{CORAL}">₹63.85 cr</p>
<p style="margin:0;font-size:36px;color:#B7C0CE">KKR's spend: 30% of the day's ₹215.45 crore</p>
<div style="height:40px;background:#16223A;border-radius:7px"><div style="height:40px;width:29.64%;background:{CORAL};border-radius:7px"></div></div>
<div style="margin-top:20px;background:#16223A;border-radius:20px;padding:28px 34px;font-size:36px;font-weight:500">IPL 2026 result: <span style="color:{CORAL}">7th of 10</span>, 6 wins in 14</div></div>""",
f"<span>{H}</span><span>ESPNcricinfo (Dec 2025) · NewsX table</span>"))
# 05 twist
S.append(page(5, f"""<div style="display:flex;flex-direction:column;gap:30px">{kicker("THE TWIST", "#0E1726")}
{head("A small purse means a team kept most of its squad", 84)}
<p style="margin:30px 0 0;{GROT};font-weight:700;font-size:200px;line-height:.95;letter-spacing:-.04em">77%</p>
<p style="margin:0;font-size:38px;line-height:1.3;font-weight:500">₹1,002 crore of the ₹1,300 crore total went on retained players before bidding starts.</p>
<div style="height:40px;border:3px solid #0E1726;border-radius:7px"><div style="height:40px;width:77%;background:#0E1726"></div></div></div>""",
"<span>@thesportsledger_official</span><span>Business Today, 7 Dec 2026</span>", bg=AMBER, fg="#0E1726", rule="#0E1726", muted="#0E1726"))
# 06 close
S.append(page(6, f"""<div style="display:flex;flex-direction:column;gap:48px"><div style="display:flex;flex-direction:column;gap:20px">{kicker("YOUR CALL")}
{head("Can ₹47 crore buy LSG a title?", 88)}
<p style="margin:0;font-size:36px;line-height:1.35;color:#B7C0CE">Yes or no in the comments. Auction: Wed 16 Dec, Goa, 66 slots to fill.</p></div>
<div style="display:flex;flex-direction:column;gap:10px;padding-top:32px;border-top:1px solid #26344D">
<span style="{MONO};font-size:22px;letter-spacing:.12em;color:#9AA6B8">SOURCES</span>
<span style="font-size:24px;line-height:1.5;color:#B7C0CE">Purses: Business Today (7 Dec 2026), myKhel, News24, Crictoday · KKR spend: ESPNcricinfo (17 Dec 2025) · 2026 table: NewsX, Sentinel · Final: IPLT20.com, Sky Sports. Purses as reported before the trade window closed.</span></div></div>""",
f"<span>The data and money behind the game</span><span>WATCH THE REEL</span>"))
for i, h in enumerate(S, 1): (OUT / f"{i:02d}.html").write_text(h)

# Story 1080x1920
(OUT / "story.html").write_text(f"""<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0}}#s{{width:1080px;height:1920px;background:#0E1726;color:#F3F0E8;font-family:Inter,sans-serif;position:relative;overflow:hidden}}
.mono{{font-family:'JetBrains Mono',monospace;letter-spacing:.12em}}.g{{font-family:'Space Grotesk',sans-serif;font-weight:700;letter-spacing:-.035em}}
</style></head><body><div id="s">
<div class="mono" style="position:absolute;left:88px;right:88px;top:240px;display:flex;justify-content:space-between;font-size:26px;color:#9AA6B8;padding-bottom:24px;border-bottom:1px solid #26344D"><span>THE SPORTS LEDGER</span><span>STORY POLL</span></div>
<div style="position:absolute;left:88px;right:88px;top:380px">
<div class="mono" style="font-size:28px;color:#F5B642">IPL AUCTION · WED 16 DEC · GOA</div>
<div class="g" style="font-size:100px;line-height:1.03;margin-top:24px">LSG have <span style="color:#F5B642;white-space:nowrap">₹47.45 cr</span>, the most of any team.</div>
<div style="font-size:44px;color:#B7C0CE;margin-top:36px;line-height:1.3">They finished last in 2026. Champions RCB have ₹14.15 cr.</div>
<div class="g" style="font-size:72px;line-height:1.08;margin-top:64px">Does spending big at the auction win the IPL?</div>
<div style="margin-top:44px;height:260px;border:3px dashed #26344D;border-radius:24px;display:flex;align-items:center;justify-content:center"><span class="mono" style="font-size:24px;color:#5A6880">POLL STICKER HERE</span></div>
</div>
<div class="mono" style="position:absolute;left:88px;bottom:400px;font-size:24px;color:#9AA6B8">@THESPORTSLEDGER_OFFICIAL · NEW REEL ON THE PAGE</div>
</div></body></html>""")
