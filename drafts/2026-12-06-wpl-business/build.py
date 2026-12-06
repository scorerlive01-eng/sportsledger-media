"""Builds the 7 slide HTML files for the 6 Dec 2026 WPL business carousel (Rising Sports)."""
import pathlib

OUT = pathlib.Path(__file__).parent
N = 7
MONO = "font-family: 'JetBrains Mono', monospace"
GROT = "font-family: 'Space Grotesk', sans-serif"


def page(i, body, src, bg="#0E1726", fg="#F3F0E8", rule="#26344D", muted="#9AA6B8", extra_bg=""):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>
<div style="position: relative; width: 1080px; height: 1350px; box-sizing: border-box; padding: 88px; background: {bg}; color: {fg}; font-family: Inter, sans-serif; display: flex; flex-direction: column; justify-content: space-between; overflow: hidden">
{extra_bg}
<div style="position: relative; display: flex; justify-content: space-between; align-items: center; padding-bottom: 24px; border-bottom: 1px solid {rule}; {MONO}; font-size: 22px; letter-spacing: 0.12em; color: {muted}">
<span>THE SPORTS LEDGER</span><span>{i:02d} / {N:02d}</span>
</div>
{body}
<div style="position: relative; display: flex; justify-content: space-between; align-items: center; gap: 32px; {MONO}; font-size: 22px; color: {muted}">
{src}
</div>
</div>
</body></html>"""


def kicker(t, c="#F5B642"):
    return f'<span style="{MONO}; font-size: 22px; letter-spacing: 0.12em; color: {c}">{t}</span>'


def head(t, size=72):
    return f'<p style="margin: 0; {GROT}; font-weight: 700; font-size: {size}px; line-height: 1.04; letter-spacing: -0.03em">{t}</p>'


def card(t):
    return f'<div style="background: #16223A; border-radius: 20px; padding: 30px 36px; font-size: 30px; line-height: 1.4; color: #D6DCE5">{t}</div>'


def foot(src):
    return f'<span>@thesportsledger_official</span><span style="text-align: right">{src}</span>'


slides = []

SWIPE = """<span>@thesportsledger_official</span>
<span style="display: flex; align-items: center; gap: 14px; font-size: 26px; color: #F5B642">SWIPE
<svg aria-hidden="true" width="40" height="24" viewBox="0 0 40 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12h34M26 3l10 9-10 9"></path></svg></span>"""

# 01 COVER: versus (per-match TV value)
W, H = 118.02, 7.09
slides.append(page(1, f"""<div style="display: flex; flex-direction: column; gap: 44px">
<div style="display: flex; flex-direction: column; gap: 26px">
<span style="align-self: flex-start; {MONO}; font-size: 22px; letter-spacing: 0.12em; color: #F5B642; border: 2px solid #F5B642; border-radius: 999px; padding: 10px 20px">RISING SPORTS</span>
{head('To TV, one IPL match is worth <span style="color: #F5B642">17</span> WPL matches', 80)}
</div>
<div style="display: grid; grid-template-columns: 1fr 1fr; border-top: 1px solid #26344D; border-bottom: 1px solid #26344D">
<div style="padding: 36px 32px 36px 0; border-right: 1px solid #26344D; display: flex; flex-direction: column; gap: 12px">
<span style="{MONO}; font-size: 22px; letter-spacing: 0.12em; color: #4FD1C5">WPL MATCH</span>
<span style="{GROT}; font-weight: 700; font-size: 112px; line-height: 1; letter-spacing: -0.04em">₹7 cr</span>
<span style="font-size: 28px; line-height: 1.35; color: #B7C0CE">₹951 cr deal, 2023–27</span></div>
<div style="padding: 36px 0 36px 32px; display: flex; flex-direction: column; gap: 12px">
<span style="{MONO}; font-size: 22px; letter-spacing: 0.12em; color: #F28C6B">IPL MATCH</span>
<span style="{GROT}; font-weight: 700; font-size: 112px; line-height: 1; letter-spacing: -0.04em">₹118 cr</span>
<span style="font-size: 28px; line-height: 1.35; color: #B7C0CE">₹48,390 cr deal, 2023–27</span></div>
</div>
<div role="img" aria-label="Media-rights value per match: WPL 7.09 crore rupees, IPL 118 crore rupees" style="display: flex; flex-direction: column; gap: 16px">
<div style="width: {H/W*100:.2f}%; min-width: 8px; height: 28px; border-radius: 6px; background: #4FD1C5"></div>
<div style="width: 100%; height: 28px; border-radius: 6px; background: #F28C6B"></div>
<span style="{MONO}; font-size: 22px; color: #9AA6B8">MEDIA-RIGHTS VALUE PER MATCH · BCCI, ESPNCRICINFO</span>
</div>
<p style="margin: 0; font-size: 34px; line-height: 1.35; color: #D6DCE5">So why did owners pay thousands of crores for WPL teams?</p>
</div>""", SWIPE))

# 02 RANKED BARS: franchise bids
teams = [("Gujarat Giants · Adani", 1289), ("Mumbai Indians", 912.99), ("RCB", 901), ("Delhi Capitals", 810), ("UP Warriorz · Capri Global", 757)]
bars = ""
for k, (n, v) in enumerate(teams):
    top = k == 0
    c = "#F5B642" if top else "#5A6880"
    bars += f"""<div style="display: flex; flex-direction: column; gap: 10px">
<span style="font-size: 30px; font-weight: {600 if top else 500}; color: {'#F3F0E8' if top else '#B7C0CE'}">{n}</span>
<div style="display: flex; align-items: center; gap: 18px"><div style="width: {v/1289*660:.0f}px; height: 44px; border-radius: 8px; background: {c}"></div>
<span style="{GROT}; font-weight: 700; font-size: 34px; white-space: nowrap; color: {'#F5B642' if top else '#F3F0E8'}">₹{round(v):,} cr</span></div></div>"""
slides.append(page(2, f"""<div style="display: flex; flex-direction: column; gap: 44px">
<div style="display: flex; flex-direction: column; gap: 18px">{kicker("THE PRICE TAG")}{head("Five owners paid ₹4,670 crore for WPL teams", 72)}</div>
<div role="img" aria-label="Winning bids for WPL teams in 2023: Gujarat Giants (Adani) 1,289 crore; Mumbai Indians 913; RCB 901; Delhi Capitals 810; UP Warriorz (Capri Global) 757" style="display: flex; flex-direction: column; gap: 26px">{bars}</div>
{card('That’s almost <span style="color: #F3F0E8; font-weight: 600">5×</span> the league’s entire five-year TV deal.')}
</div>""", foot("BCCI via ESPNcricinfo, PTI · Jan 2023")))

# 03 SPLIT: who gets the TV money
slides.append(page(3, f"""<div style="display: flex; flex-direction: column; gap: 48px">
<div style="display: flex; flex-direction: column; gap: 18px">{kicker("WHERE THE MONEY COMES FROM")}{head("Teams keep 80% of the WPL's TV money", 76)}</div>
<div role="img" aria-label="Split of WPL media-rights money in the first five years: 80% to the five teams, 20% to the BCCI" style="display: flex; height: 140px; border-radius: 16px; overflow: hidden; gap: 6px">
<div style="width: 80%; background: #F5B642; color: #0E1726; display: flex; align-items: flex-end; padding: 18px 22px; box-sizing: border-box; {GROT}; font-weight: 700; font-size: 44px">80% teams</div>
<div style="flex-grow: 1; background: #5A6880; display: flex; align-items: flex-end; padding: 18px; box-sizing: border-box; {GROT}; font-weight: 700; font-size: 34px">20%</div>
</div>
<div style="display: flex; flex-direction: column; gap: 26px">
<div style="display: flex; gap: 24px; align-items: baseline"><span style="width: 220px; flex-shrink: 0; {GROT}; font-weight: 700; font-size: 44px">₹951 cr</span><span style="font-size: 30px; line-height: 1.35; color: #B7C0CE">Viacom18's deal for 2023–27</span></div>
<div style="display: flex; gap: 24px; align-items: baseline"><span style="width: 220px; flex-shrink: 0; {GROT}; font-weight: 700; font-size: 44px">~₹190 cr</span><span style="font-size: 30px; line-height: 1.35; color: #B7C0CE">a year, on average</span></div>
<div style="display: flex; gap: 24px; align-items: baseline"><span style="width: 220px; flex-shrink: 0; {GROT}; font-weight: 700; font-size: 44px">~₹30 cr</span><span style="font-size: 30px; line-height: 1.35; color: #B7C0CE">per team a year, if split evenly</span></div>
</div>
{card("That money arrives whether a team wins or loses. It's the floor every owner builds on.")}
</div>""", foot("BCCI, Jan 2023 · ESPNcricinfo · our maths")))

# 04 PAIRED BARS: TV share vs salary cap (per team, per season)
def pbar(label, v, c, tag):
    return f"""<div style="display: flex; flex-direction: column; gap: 12px">
<span style="font-size: 30px; font-weight: 500; color: #B7C0CE"><span style="{MONO}; font-size: 22px; letter-spacing: 0.12em; color: {c}">{tag}</span>&nbsp; {label}</span>
<div style="display: flex; align-items: center; gap: 18px"><div style="width: {v/30*640:.0f}px; height: 64px; border-radius: 8px; background: {c}"></div>
<span style="{GROT}; font-weight: 700; font-size: 44px; white-space: nowrap">₹{v} cr</span></div></div>"""
slides.append(page(4, f"""<div style="display: flex; flex-direction: column; gap: 48px">
<div style="display: flex; flex-direction: column; gap: 18px">{kicker("THE WAGE BILL")}{head("TV money alone covers a squad's wages twice", 76)}</div>
<div role="img" aria-label="Per team per season: about 30 crore rupees of TV money versus a 15 crore salary cap" style="display: flex; flex-direction: column; gap: 36px">
<span style="{MONO}; font-size: 22px; color: #9AA6B8">PER TEAM, PER SEASON</span>
{pbar("TV share (approx.)", 30, "#4FD1C5", "IN")}
{pbar("Salary cap for the whole squad", 15, "#F28C6B", "OUT")}
</div>
{card('Top pay is <span style="color: #F5B642; font-weight: 600">₹3.5 cr</span> (Mandhana, Sciver-Brunt, Gardner). The big cost is the franchise fee itself.')}
</div>""", foot("Outlook · ESPNcricinfo · our maths")))

# 05 TWIST (amber)
slides.append(page(5, f"""<div style="display: flex; flex-direction: column; gap: 52px">
<span style="{MONO}; font-size: 22px; letter-spacing: 0.12em">THE TWIST</span>
<p style="margin: 0; {GROT}; font-weight: 700; font-size: 86px; line-height: 1.02; letter-spacing: -0.035em">The whole WPL is now valued below one team's price tag.</p>
<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 40px; padding-top: 40px; border-top: 2px solid #0E1726">
<div style="display: flex; flex-direction: column; gap: 12px">
<span style="{MONO}; font-size: 22px; letter-spacing: 0.12em">ADANI'S BID, 2023</span>
<span style="{GROT}; font-weight: 700; font-size: 72px; line-height: 1">₹1,289 cr</span>
<span style="font-size: 30px; line-height: 1.3; font-weight: 500">for one team, Gujarat Giants</span></div>
<div style="display: flex; flex-direction: column; gap: 12px">
<span style="{MONO}; font-size: 22px; letter-spacing: 0.12em">WHOLE WPL, 2025</span>
<span style="{GROT}; font-weight: 700; font-size: 72px; line-height: 1">₹1,275 cr</span>
<span style="font-size: 30px; line-height: 1.3; font-weight: 500">down 5.6% from ₹1,350 cr in 2024</span></div>
</div></div>""", '<span>D&amp;P Advisory, Oct 2025 · BCCI</span><span style="white-space: nowrap">Keep swiping</span>',
                   bg="#F5B642", fg="#0E1726", rule="#0E1726", muted="#0E1726"))

# 06 GLOBAL PEER: WNBA expansion fees (columns from zero)
cols = [("2023–24", "Golden State, Toronto", 50, "#5A6880"), ("2025", "Cleveland, Detroit,<br>Philadelphia", 250, "#F5B642")]
colhtml = ""
for yr, who, v, c in cols:
    hi = c == "#F5B642"
    colhtml += f"""<div style="flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 14px">
<span style="{GROT}; font-weight: 700; font-size: {64 if hi else 48}px; color: {c if hi else '#F3F0E8'}">${v}M</span>
<div style="width: 220px; height: {v/250*380:.0f}px; background: {c}; border-radius: 10px 10px 0 0"></div>
<span style="{MONO}; font-size: 22px; color: #9AA6B8; text-align: center">{yr}<br>{who.upper().replace("<BR>","<br>")}</span></div>"""
slides.append(page(6, f"""<div style="display: flex; flex-direction: column; gap: 44px">
<div style="display: flex; flex-direction: column; gap: 18px">{kicker("THE GLOBAL BET")}{head("WNBA entry fees jumped 5× in two years", 76)}</div>
<div style="display: flex; flex-direction: column; gap: 16px">
<span style="{MONO}; font-size: 22px; color: #9AA6B8">FEE PER NEW WNBA TEAM</span>
<div role="img" aria-label="WNBA expansion fee per team: 50 million dollars for Golden State and Toronto, 250 million dollars for Cleveland, Detroit and Philadelphia in 2025" style="display: flex; align-items: flex-end; gap: 40px; height: 500px; border-bottom: 2px solid #26344D">{colhtml}</div>
</div>
{card("Women's leagues are being priced on what they could become. WPL owners made the same bet.")}
</div>""", foot("Bloomberg · Front Office Sports, Jun 2025")))

# 07 CLOSE
slides.append(page(7, f"""<div style="display: flex; flex-direction: column; gap: 48px">
<div style="display: flex; flex-direction: column; gap: 22px">
{kicker("THE TAKEAWAY")}
<p style="margin: 0; {GROT}; font-weight: 700; font-size: 80px; line-height: 1.02; letter-spacing: -0.03em">The WPL's real test is its next TV deal.</p>
<p style="margin: 0; font-size: 34px; line-height: 1.35; color: #B7C0CE">The ₹951 cr deal ends after the 2027 season. A far bigger renewal is how owners earn back their bids.</p>
</div>
<div style="display: flex; flex-direction: column; gap: 20px">
<div style="display: flex; align-items: center; gap: 22px; background: #16223A; border-radius: 20px; padding: 28px 36px">
<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#F5B642" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"></path></svg>
<span style="font-size: 32px; font-weight: 500">Was ₹1,289 cr for one team smart? Tell us</span></div>
<div style="display: flex; align-items: center; gap: 22px; background: #16223A; border-radius: 20px; padding: 28px 36px">
<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#4FD1C5" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="8" r="4"></circle><path d="M2 21c0-4 3-6 7-6s7 2 7 6M19 8v6M16 11h6"></path></svg>
<span style="font-size: 32px; font-weight: 500">Monday: what IPL franchises are worth</span></div>
</div>
<div style="display: flex; flex-direction: column; gap: 10px; padding-top: 28px; border-top: 1px solid #26344D">
<span style="{MONO}; font-size: 20px; letter-spacing: 0.12em; color: #9AA6B8">SOURCES</span>
<span style="font-size: 23px; line-height: 1.5; color: #B7C0CE">BCCI media-rights releases (2022, 2023) · ESPNcricinfo · PTI via ThePrint · Business Today · D&amp;P Advisory via Deccan Herald (2025) · Outlook (Oct 2026) · Bloomberg · Front Office Sports. Per-team TV share is our maths.</span>
</div></div>""", '<span>The data and money behind the game</span><span>RISING SPORTS</span>'))

for i, s in enumerate(slides, 1):
    (OUT / f"{i:02d}.html").write_text(s)
print("wrote", len(slides))
