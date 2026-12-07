"""Builds the 7 slide HTML files for the 7 Dec 2026 IPL franchise values carousel (Money Monday)."""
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


PILL = f'<span style="align-self: flex-start; {MONO}; font-size: 22px; letter-spacing: 0.12em; color: #F5B642; border: 2px solid #F5B642; border-radius: 999px; padding: 10px 20px">MONEY MONDAY</span>'

# 01 COVER: tiny chart — every IPL team deal price, 2008 -> 2026 (US$ million, nominal)
deals = [("2008", "RR", 67), ("2008", "RCB", 111.6), ("2021", "GT", 670), ("2021", "LSG", 940),
         ("2025", "GT", 800), ("2026", "RR", 1650), ("2026", "RCB", 1780)]
MAXV, CH = 1780, 400
cols = ""
for k, (yr, t, v) in enumerate(deals):
    last, first = k == len(deals) - 1, k == 0
    c = "#F5B642" if last else "#5A6880"
    lab = ""
    if first:
        lab = f'<span style="{GROT}; font-weight: 700; font-size: 34px; color: #F3F0E8">$67M</span>'
    if last:
        lab = f'<span style="{GROT}; font-weight: 700; font-size: 40px; color: #F5B642">$1.78B</span>'
    cols += f"""<div style="flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 10px">
{lab}<div style="width: 100%; height: {max(v/MAXV*CH, 6):.0f}px; background: {c}; border-radius: 8px 8px 0 0"></div></div>"""
labels = "".join(f'<span style="flex: 1; text-align: center; {MONO}; font-size: 22px; color: {"#F5B642" if k == len(deals)-1 else "#9AA6B8"}">{t}<br>{"’"+yr[2:]}</span>' for k, (yr, t, v) in enumerate(deals))
slides.append(page(1, f"""<div style="display: flex; flex-direction: column; gap: 40px">
<div style="display: flex; flex-direction: column; gap: 26px">{PILL}
{head('An IPL team: $67M in 2008, <span style="color: #F5B642">$1.78B</span> in 2026', 84)}</div>
<div role="img" aria-label="Price paid for IPL teams, US dollars: Rajasthan Royals 67 million in 2008, RCB 111.6 million in 2008, Gujarat Titans 670 million and Lucknow 940 million in 2021, Gujarat Titans about 800 million in 2025, Rajasthan Royals 1.65 billion and RCB 1.78 billion in 2026" style="display: flex; flex-direction: column; gap: 14px">
<div style="display: flex; align-items: flex-end; gap: 18px; height: {CH+60}px; border-bottom: 2px solid #26344D">{cols}</div>
<div style="display: flex; gap: 18px">{labels}</div>
<span style="{MONO}; font-size: 22px; color: #9AA6B8">PRICE PER TEAM DEAL, US$ · ESPNCRICINFO, AP, BLOOMBERG</span>
</div>
<p style="margin: 0; font-size: 34px; line-height: 1.35; color: #D6DCE5">What changed, and is it a bubble?</p>
</div>""", SWIPE))

# 02 THEN vs NOW per team (paired bars, same scale from zero)
def pair(team, then, now, mult, hi):
    W = 600
    return f"""<div style="display: flex; flex-direction: column; gap: 14px">
<div style="display: flex; justify-content: space-between; align-items: baseline">
<span style="font-size: 34px; font-weight: 600">{team}</span>
<span style="{GROT}; font-weight: 700; font-size: 64px; line-height: 1; color: {'#F5B642' if hi else '#F3F0E8'}">{mult}</span></div>
<div style="display: flex; align-items: center; gap: 18px"><span style="width: 90px; {MONO}; font-size: 22px; color: #9AA6B8">2008</span>
<div style="width: {then/1780*W:.0f}px; height: 40px; border-radius: 6px; background: #5A6880"></div>
<span style="{GROT}; font-weight: 700; font-size: 32px; color: #B7C0CE">${then:g}M</span></div>
<div style="display: flex; align-items: center; gap: 18px"><span style="width: 90px; {MONO}; font-size: 22px; color: #9AA6B8">2026</span>
<div style="width: {now/1780*W:.0f}px; height: 40px; border-radius: 6px; background: #4FD1C5"></div>
<span style="{GROT}; font-weight: 700; font-size: 32px">${now/1000:.2f}B</span></div></div>"""
slides.append(page(2, f"""<div style="display: flex; flex-direction: column; gap: 48px">
<div style="display: flex; flex-direction: column; gap: 18px">{kicker("THEN VS NOW")}{head("Two 2008 teams just resold for 16× and 25×", 78)}</div>
<div role="img" aria-label="Rajasthan Royals: 67 million dollars in 2008, 1.65 billion in 2026, about 25 times. RCB: 111.6 million in 2008, 1.78 billion in 2026, about 16 times." style="display: flex; flex-direction: column; gap: 48px">
{pair("Rajasthan Royals", 67, 1650, "~25×", True)}
{pair("Royal Challengers Bengaluru", 111.6, 1780, "~16×", False)}
</div>
{card("Both sold in 2026. RCB to Aditya Birla, Times Group, Blackstone and Bolt; RR to the Mittals and Adar Poonawalla.")}
</div>""", foot("ESPNcricinfo · AP · nominal US$")))

# 03 HERO NUMBER: league business value
def row(n, t):
    return f'<div style="display: flex; gap: 24px; align-items: baseline"><span style="width: 230px; flex-shrink: 0; {GROT}; font-weight: 700; font-size: 48px">{n}</span><span style="font-size: 30px; line-height: 1.35; color: #B7C0CE">{t}</span></div>'
slides.append(page(3, f"""<div style="display: flex; flex-direction: column; gap: 44px">
<div style="display: flex; flex-direction: column; gap: 18px">{kicker("THE WHOLE LEAGUE")}{head("The IPL is now worth over $20 billion", 76)}</div>
<div style="display: flex; flex-direction: column; gap: 8px">
<span style="{GROT}; font-weight: 700; font-size: 180px; line-height: 1; letter-spacing: -0.045em; color: #F5B642">$20.6B</span>
<span style="{MONO}; font-size: 22px; letter-spacing: 0.12em; color: #9AA6B8">IPL BUSINESS VALUE, 2026</span></div>
<div style="display: flex; flex-direction: column; gap: 24px; padding-top: 32px; border-top: 1px solid #26344D">
{row("+11.4%", "growth on last year's value")}
{row("$4.3B", "the IPL brand alone, before any team")}
{row("$1.8B+", "total league revenue this season")}
</div></div>""", foot("Houlihan Lokey, Jul 2026")))

# 04 RANKED BARS: franchise brand values 2026 (top 8)
teams = [("RCB", 312), ("Mumbai Indians", 264), ("Kolkata Knight Riders", 245), ("Chennai Super Kings", 244),
         ("Sunrisers Hyderabad", 168), ("Rajasthan Royals", 161), ("Punjab Kings", 158), ("Gujarat Titans", 157)]
bars = ""
for k, (n, v) in enumerate(teams):
    top = k == 0
    bars += f"""<div style="display: flex; align-items: center; gap: 18px">
<span style="width: 300px; flex-shrink: 0; font-size: 26px; font-weight: {600 if top else 500}; color: {'#F3F0E8' if top else '#B7C0CE'}">{n}</span>
<div style="width: {v/312*460:.0f}px; height: 38px; border-radius: 6px; background: {'#F5B642' if top else '#5A6880'}"></div>
<span style="{GROT}; font-weight: 700; font-size: 30px; white-space: nowrap; color: {'#F5B642' if top else '#F3F0E8'}">${v}M</span></div>"""
slides.append(page(4, f"""<div style="display: flex; flex-direction: column; gap: 40px">
<div style="display: flex; flex-direction: column; gap: 18px">{kicker("WHO'S WORTH MOST")}{head("RCB is cricket's first $300M team brand", 76)}</div>
<div role="img" aria-label="IPL team brand values 2026, US dollars: RCB 312 million, Mumbai Indians 264, Kolkata Knight Riders 245, Chennai Super Kings 244, Sunrisers Hyderabad 168, Rajasthan Royals 161, Punjab Kings 158, Gujarat Titans 157" style="display: flex; flex-direction: column; gap: 20px">
<span style="{MONO}; font-size: 22px; color: #9AA6B8">TEAM BRAND VALUE, 2026, US$</span>
{bars}</div>
{card('Also: Delhi $156M, Lucknow $122M. Brand value is one slice of a team, not its sale price.')}
</div>""", foot("Houlihan Lokey, Jul 2026")))

# 05 TWIST (amber): valuers disagree
def tcol(lbl, num, sub):
    return f"""<div style="display: flex; flex-direction: column; gap: 12px">
<span style="{MONO}; font-size: 22px; letter-spacing: 0.12em">{lbl}</span>
<span style="{GROT}; font-weight: 700; font-size: 80px; line-height: 1">{num}</span>
<span style="font-size: 28px; line-height: 1.3; font-weight: 500">{sub}</span></div>"""
slides.append(page(5, f"""<div style="display: flex; flex-direction: column; gap: 52px">
<span style="{MONO}; font-size: 22px; letter-spacing: 0.12em">THE TWIST</span>
<p style="margin: 0; {GROT}; font-weight: 700; font-size: 84px; line-height: 1.02; letter-spacing: -0.035em">One valuer says the IPL shrank. Buyers paid record prices anyway.</p>
<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 40px; padding-top: 40px; border-top: 2px solid #0E1726">
{tcol("D&amp;P ADVISORY", "$8.8B", "in 2025, down from $11.2B in 2023, as reported")}
{tcol("HOULIHAN LOKEY", "$20.6B", "in 2026, up 11.4% in a year")}
</div>
<p style="margin: 0; font-size: 32px; line-height: 1.35; font-weight: 600">Valuations are opinions. A sale price is a fact.</p>
</div>""", '<span>Bloomberg via ThePrint · Houlihan Lokey</span><span style="white-space: nowrap">Keep swiping</span>',
                   bg="#F5B642", fg="#0E1726", rule="#0E1726", muted="#0E1726"))

# 06 WHY: three drivers
def why(n, t, b):
    return f"""<div style="display: flex; gap: 28px; align-items: flex-start; padding: 28px 0; border-top: 1px solid #26344D">
<span style="width: 270px; flex-shrink: 0; {GROT}; font-weight: 700; font-size: 52px; line-height: 1.05; color: #4FD1C5">{n}</span>
<div style="display: flex; flex-direction: column; gap: 8px"><span style="font-size: 32px; font-weight: 600; line-height: 1.25">{t}</span>
<span style="font-size: 27px; line-height: 1.35; color: #B7C0CE">{b}</span></div></div>"""
slides.append(page(6, f"""<div style="display: flex; flex-direction: column; gap: 30px">
<div style="display: flex; flex-direction: column; gap: 18px">{kicker("WHY PRICES KEEP CLIMBING")}{head("A huge TV deal, and only 10 seats", 76)}</div>
<div style="display: flex; flex-direction: column">
{why("$6.2–6.4B", "TV and streaming, 2023–27", "Locked-in income for five seasons")}
{why("10 teams", "No new seats since 2021", "The last two cost $670M and $940M")}
{why("Pay upfront", "Resales need cash on day one", "So billionaires team up with Blackstone-style funds")}
</div></div>""", foot("AP · Bloomberg via ThePrint")))

# 07 CLOSE
slides.append(page(7, f"""<div style="display: flex; flex-direction: column; gap: 44px">
<div style="display: flex; flex-direction: column; gap: 22px">
{kicker("THE TAKEAWAY")}
<p style="margin: 0; {GROT}; font-weight: 700; font-size: 76px; line-height: 1.02; letter-spacing: -0.03em">IPL teams are now trophy assets for global money.</p>
<p style="margin: 0; font-size: 32px; line-height: 1.35; color: #B7C0CE">The current TV deal ends after 2027. The next one decides whether $1.78B was cheap.</p>
</div>
<div style="display: flex; flex-direction: column; gap: 20px">
<div style="display: flex; align-items: center; gap: 22px; background: #16223A; border-radius: 20px; padding: 28px 36px">
<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#F5B642" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"></path></svg>
<span style="font-size: 32px; font-weight: 500">$1.78B for RCB: bargain or bubble?</span></div>
<div style="display: flex; align-items: center; gap: 22px; background: #16223A; border-radius: 20px; padding: 28px 36px">
<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#4FD1C5" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="8" r="4"></circle><path d="M2 21c0-4 3-6 7-6s7 2 7 6M19 8v6M16 11h6"></path></svg>
<span style="font-size: 32px; font-weight: 500">Wednesday: purse left per team before 16 Dec</span></div>
</div>
<div style="display: flex; flex-direction: column; gap: 10px; padding-top: 28px; border-top: 1px solid #26344D">
<span style="{MONO}; font-size: 20px; letter-spacing: 0.12em; color: #9AA6B8">SOURCES</span>
<span style="font-size: 23px; line-height: 1.5; color: #B7C0CE">ESPNcricinfo (2008 bids) · AP via Al Jazeera (Mar 2026) · Bloomberg via ThePrint (Mar 2026) · Business Today (May 2026) · Houlihan Lokey IPL Valuation Study (Jul 2026). Multiples are our maths, nominal US$.</span>
</div></div>""", '<span>The data and money behind the game</span><span>MONEY MONDAY</span>'))

for i, s in enumerate(slides, 1):
    (OUT / f"{i:02d}.html").write_text(s)
print("wrote", len(slides))
