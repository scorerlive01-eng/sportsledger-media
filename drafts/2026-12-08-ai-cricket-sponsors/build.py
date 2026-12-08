"""Build the 2026-12-08 AI cricket sponsors carousel (6 slides)."""
import pathlib
OUT = pathlib.Path(__file__).parent
N = 6
MONO = "font-family: 'JetBrains Mono', monospace; font-size: 22px; letter-spacing: 0.12em"
SG = "font-family: 'Space Grotesk', sans-serif"

def page(i, body, footer_right, bg="#0E1726", fg="#F3F0E8", rule="#26344D", lab="#9AA6B8", footer_left="@thesportsledger_official"):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>
<div style="width: 1080px; height: 1350px; box-sizing: border-box; padding: 88px; background: {bg}; color: {fg}; font-family: Inter, sans-serif; display: flex; flex-direction: column; justify-content: space-between">
<div style="display: flex; justify-content: space-between; align-items: center; padding-bottom: 24px; border-bottom: 1px solid {rule}; {MONO}; color: {lab}">
<span>THE SPORTS LEDGER</span><span>{i:02d} / {N:02d}</span>
</div>
{body}
<div style="display: flex; justify-content: space-between; align-items: center; font-family: 'JetBrains Mono', monospace; font-size: 22px; color: {lab}">
<span>{footer_left}</span>{footer_right}
</div>
</div>
</body></html>"""

def kicker(t, c="#F5B642"):
    return f'<span style="{MONO}; color: {c}">{t}</span>'

def headline(t, size=76):
    return f'<p style="margin: 0; {SG}; font-weight: 700; font-size: {size}px; line-height: 1.04; letter-spacing: -0.03em">{t}</p>'

def src(t):
    return f"<span>{t}</span>"

SWIPE = """<span style="display: flex; align-items: center; gap: 14px; font-size: 26px; color: #F5B642">SWIPE
<svg aria-hidden="true" width="40" height="24" viewBox="0 0 40 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12h34M26 3l10 9-10 9"></path></svg></span>"""

def card(big, small, color="#F3F0E8"):
    return f"""<div style="background: #16223A; border-radius: 20px; padding: 34px; display: flex; flex-direction: column; gap: 10px">
<span style="{SG}; font-weight: 700; font-size: 68px; line-height: 1; color: {color}">{big}</span>
<span style="font-size: 28px; line-height: 1.35; color: #B7C0CE">{small}</span></div>"""

slides = []

# 1 — Question cover
slides.append(page(1, f"""<div style="display: flex; flex-direction: column; gap: 40px">
<span style="align-self: flex-start; {MONO}; color: #F5B642; border: 2px solid #F5B642; border-radius: 999px; padding: 10px 20px">DAILY PICK</span>
<p style="margin: 0; {SG}; font-weight: 700; font-size: 104px; line-height: 1.0; letter-spacing: -0.04em">Fantasy apps got banned.<br>Who pays for <span style="color: #F5B642">Indian cricket</span> now?</p>
<p style="margin: 0; font-size: 38px; line-height: 1.35; color: #B7C0CE; max-width: 820px">Follow the sponsor money since India's 2025 real-money gaming ban.</p>
</div>""", SWIPE))

# 2 — the hole
slides.append(page(2, f"""<div style="display: flex; flex-direction: column; gap: 44px">
<div style="display: flex; flex-direction: column; gap: 18px">
{kicker("THE HOLE")}
{headline("The gaming ban took about ₹1,000 crore out of Indian cricket")}
</div>
<div style="display: flex; flex-direction: column; gap: 12px">
<p style="margin: 0; {SG}; font-weight: 700; font-size: 176px; line-height: 0.95; letter-spacing: -0.04em; color: #F5B642">~₹1,000 cr</p>
<p style="margin: 0; font-size: 32px; line-height: 1.35; color: #B7C0CE">Dream11 + My11Circle's combined money to the BCCI, as reported when the ban passed in Aug 2025</p>
</div>
<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px">
{card("₹358 cr", "Dream11's Team India jersey deal, 2023–26. Ended early.")}
{card("₹125 cr/yr", "My11Circle as IPL fantasy partner (as reported)")}
</div>
</div>""", src("Source: PTI via ESPNcricinfo, Aug 2025")))

# 3 — Gemini
slides.append(page(3, f"""<div style="display: flex; flex-direction: column; gap: 44px">
<div style="display: flex; flex-direction: column; gap: 18px">
{kicker("AI MOVES IN · THE IPL")}
{headline("Google's Gemini signed a ₹270 crore IPL deal")}
</div>
<div style="display: flex; flex-direction: column; gap: 12px">
<p style="margin: 0; {SG}; font-weight: 700; font-size: 184px; line-height: 0.95; letter-spacing: -0.04em; color: #4FD1C5">₹270 cr</p>
<p style="margin: 0; font-size: 34px; line-height: 1.35; color: #B7C0CE">3 years, from IPL 2026 · about ₹90 cr a year</p>
</div>
<div style="background: #16223A; border-radius: 20px; padding: 34px 36px; font-size: 32px; line-height: 1.4; font-weight: 500">Same season, its rival <span style="color: #4FD1C5">ChatGPT</span> sponsored the Women's Premier League. Value not disclosed.</div>
</div>""", src("Source: PTI, Jan 2026")))

# 4 — ChatGPT + Team India, ranked bars of reported per-match bids
bids = [("Campa Cola", 1.31, "#5A6880"), ("ChatGPT", 1.20, "#F5B642"), ("SBI Life", 1.20, "#5A6880")]
mx = max(b[1] for b in bids)
rows = "".join(f"""<div style="display: flex; flex-direction: column; gap: 10px">
<span style="font-size: 30px; font-weight: 600; color: {'#F5B642' if c=='#F5B642' else '#F3F0E8'}">{n}</span>
<div style="display: flex; align-items: center; gap: 20px"><div style="width: {v/mx*640:.0f}px; height: 48px; border-radius: 8px; background: {c}"></div>
<span style="{SG}; font-weight: 700; font-size: 40px">₹{v:.2f} cr</span></div></div>""" for n, v, c in bids)
slides.append(page(4, f"""<div style="display: flex; flex-direction: column; gap: 40px">
<div style="display: flex; flex-direction: column; gap: 18px">
{kicker("AI MOVES IN · TEAM INDIA")}
{headline("ChatGPT is now a Team India home-series sponsor")}
</div>
<div style="display: flex; flex-direction: column; gap: 14px">
<span style="{MONO}; color: #9AA6B8">REPORTED FEE PER HOME MATCH</span>
<div role="img" aria-label="Campa Cola 1.31 crore, ChatGPT 1.2 crore, SBI Life 1.2 crore per match" style="display: flex; flex-direction: column; gap: 26px">{rows}</div>
</div>
<div style="background: #16223A; border-radius: 20px; padding: 30px 36px; font-size: 30px; line-height: 1.4; font-weight: 500">All three together: over ₹130 cr to March 2028, up 44% on the last cycle.</div>
</div>""", src("Source: BCCI; exchange4media")))

# 5 — amber twist
g, m = 90, 125
slides.append(page(5, f"""<div style="display: flex; flex-direction: column; gap: 48px">
{kicker("THE TWIST", "#0E1726")}
<p style="margin: 0; {SG}; font-weight: 700; font-size: 84px; line-height: 1.02; letter-spacing: -0.035em">AI money hasn't filled the gap yet</p>
<div role="img" aria-label="Gemini about 90 crore a year versus My11Circle 125 crore a year" style="display: flex; flex-direction: column; gap: 30px; padding-top: 36px; border-top: 2px solid #0E1726">
<div style="display: flex; flex-direction: column; gap: 12px"><span style="font-size: 32px; font-weight: 600">My11Circle, fantasy (as reported)</span>
<div style="display: flex; align-items: center; gap: 20px"><div style="width: {m/m*620:.0f}px; height: 56px; border-radius: 8px; background: #0E1726"></div><span style="{SG}; font-weight: 700; font-size: 48px">₹125 cr/yr</span></div></div>
<div style="display: flex; flex-direction: column; gap: 12px"><span style="font-size: 32px; font-weight: 600">Google Gemini, AI</span>
<div style="display: flex; align-items: center; gap: 20px"><div style="width: {g/m*620:.0f}px; height: 56px; border-radius: 8px; background: rgba(14,23,38,0.45)"></div><span style="{SG}; font-weight: 700; font-size: 48px">~₹90 cr/yr</span></div></div>
</div>
<p style="margin: 0; font-size: 34px; line-height: 1.35; font-weight: 500">One fantasy app paid the IPL more per year than Google's AI deal does.</p>
</div>""", src("Gemini: ₹270 cr ÷ 3 yrs, our maths"), bg="#F5B642", fg="#0E1726", rule="#0E1726", lab="#0E1726"))

# 6 — closing
slides.append(page(6, f"""<div style="display: flex; flex-direction: column; gap: 48px">
<div style="display: flex; flex-direction: column; gap: 22px">
{kicker("THE TAKEAWAY")}
<p style="margin: 0; {SG}; font-weight: 700; font-size: 80px; line-height: 1.02; letter-spacing: -0.03em">Cricket's next big sponsor category is AI, at a discount</p>
<p style="margin: 0; font-size: 34px; line-height: 1.35; color: #B7C0CE">Gaming paid big and left overnight. AI firms are buying in for less, for now.</p>
</div>
<div style="display: flex; flex-direction: column; gap: 20px">
<div style="display: flex; align-items: center; gap: 22px; background: #16223A; border-radius: 20px; padding: 30px 36px">
<span style="{SG}; font-weight: 700; font-size: 44px; color: #F5B642">?</span>
<span style="font-size: 32px; font-weight: 500">Will AI brands ever outspend fantasy apps in cricket?</span></div>
<div style="display: flex; align-items: center; gap: 22px; background: #16223A; border-radius: 20px; padding: 30px 36px">
<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#4FD1C5" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="8" r="4"></circle><path d="M2 21c0-4 3-6 7-6s7 2 7 6M19 8v6M16 11h6"></path></svg>
<span style="font-size: 32px; font-weight: 500">Follow <span style="color: #4FD1C5">@thesportsledger_official</span></span></div>
</div>
<div style="display: flex; flex-direction: column; gap: 10px; padding-top: 28px; border-top: 1px solid #26344D">
<span style="{MONO}; color: #9AA6B8">SOURCES</span>
<span style="font-size: 24px; line-height: 1.5; color: #B7C0CE">PTI via ESPNcricinfo (Aug 2025) · PTI via ETV Bharat, Outlook Business (Jan 2026) · BCCI release (Sep 2026) · exchange4media (per-match fees, as reported). Per-year Gemini figure is our maths.</span>
</div>
</div>""", "<span>DAILY PICK</span>", footer_left="The data and money behind the game"))

for i, s in enumerate(slides, 1):
    (OUT / f"{i:02d}.html").write_text(s)
print("built", len(slides))
