"""Builds the 8 slide HTML files for the 4 Dec 2026 padel-court Deep Dive."""
import pathlib

OUT = pathlib.Path(__file__).parent
N = 8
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

# 01 COVER: absurd unit
cover_img = ""
if (OUT / "cover.jpg").exists():
    cover_img = """<img src="cover.jpg" style="position: absolute; inset: 0; width: 1080px; height: 1350px; object-fit: cover">
<div style="position: absolute; inset: 0; background: linear-gradient(180deg, rgba(14,23,38,0.93) 0%, rgba(14,23,38,0.86) 52%, rgba(14,23,38,0.55) 78%, rgba(14,23,38,0.80) 100%)"></div>"""
slides.append(page(1, f"""<div style="position: relative; display: flex; flex-direction: column; gap: 30px; margin-top: -40px">
<span style="align-self: flex-start; {MONO}; font-size: 22px; letter-spacing: 0.12em; color: #F5B642; border: 2px solid #F5B642; border-radius: 999px; padding: 10px 20px">DEEP DIVE</span>
<p style="margin: 0; {GROT}; font-weight: 500; font-size: 58px; line-height: 1.12; max-width: 880px">A ₹25 lakh padel court earns back its build cost in</p>
<p style="margin: 0; {GROT}; font-weight: 700; font-size: 184px; line-height: 0.95; letter-spacing: -0.04em; color: #F5B642">1,250 hours</p>
<p style="margin: 0; font-size: 38px; line-height: 1.3; color: #D6DCE5; max-width: 840px">of bookings at ₹2,000 an hour. That's why investors are racing to build them.</p>
</div>""", f"""<span>@thesportsledger_official</span>
<span style="display: flex; align-items: center; gap: 14px; font-size: 26px; color: #F5B642">SWIPE
<svg aria-hidden="true" width="40" height="24" viewBox="0 0 40 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12h34M26 3l10 9-10 9"></path></svg></span>""",
                   extra_bg=cover_img))

# 02 GROWTH: columns
cols = [("2022", 10, "10"), ("2023", 90, "80–100"), ("2026", 500, "~500")]
H = 400
colhtml = ""
for k, (yr, v, lab) in enumerate(cols):
    last = k == len(cols) - 1
    h = max(6, v / 500 * H)
    c = "#F5B642" if last else "#5A6880"
    colhtml += f"""<div style="flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 16px">
<span style="{GROT}; font-weight: 700; font-size: {56 if last else 44}px; color: {c if last else '#F3F0E8'}">{lab}</span>
<div style="width: 180px; height: {h:.0f}px; background: {c}; border-radius: 10px 10px 0 0"></div>
<span style="{MONO}; font-size: 22px; color: #9AA6B8">{yr}</span></div>"""
slides.append(page(2, f"""<div style="display: flex; flex-direction: column; gap: 44px">
<div style="display: flex; flex-direction: column; gap: 18px">{kicker("THE BOOM")}{head("India went from 10 padel courts to ~500 in four years", 68)}</div>
<div role="img" aria-label="Padel courts in India: 10 in 2022, 80 to 100 in 2023, about 500 in 2026" style="display: flex; align-items: flex-end; gap: 40px; height: 520px; border-bottom: 2px solid #26344D">{colhtml}</div>
{card('Players: from a few hundred in 2022 to <span style="color: #F5B642; font-weight: 600">nearly 1 lakh</span> now.').replace('#F5B642', '#4FD1C5')}
</div>""", foot("The Core (IPF), 2024 · Hudle India Padel Report 2026")))

# 03 BUILD COST: range bars (solid to low, lighter to high), scale 0–25 lakh
def rangebar(label, lo, hi, color, light, maxv=25, width=600):
    wlo, whi = lo / maxv * width, (hi - lo) / maxv * width
    return f"""<div style="display: flex; flex-direction: column; gap: 14px">
<span style="font-size: 32px; font-weight: 600">{label}</span>
<div style="display: flex; align-items: center; gap: 20px">
<div style="display: flex; height: 64px"><div style="width: {wlo:.0f}px; background: {color}; border-radius: 10px 0 0 10px"></div><div style="width: {whi:.0f}px; background: {light}; border-radius: 0 10px 10px 0"></div></div>
<span style="{GROT}; font-weight: 700; font-size: 44px; color: {color if color == '#F5B642' else '#F3F0E8'}; white-space: nowrap">₹{lo}–{hi} lakh</span></div></div>"""

slides.append(page(3, f"""<div style="display: flex; flex-direction: column; gap: 56px">
<div style="display: flex; flex-direction: column; gap: 18px">{kicker("THE BUILD")}{head("One padel court costs ₹20–25 lakh, 2–3× a pickleball court")}</div>
<div role="img" aria-label="Build cost per court: padel 20 to 25 lakh rupees, premium pickleball 7 to 10 lakh rupees" style="display: flex; flex-direction: column; gap: 48px">
{rangebar("Padel court", 20, 25, "#F5B642", "rgba(245,182,66,0.45)")}
{rangebar("Premium pickleball court", 7, 10, "#5A6880", "rgba(90,104,128,0.5)")}
<span style="{MONO}; font-size: 22px; color: #9AA6B8">Lighter part of each bar = range between estimates</span>
</div>
{card("The money goes into toughened glass walls, a steel frame and turf: kit a pickleball court doesn't need.")}
</div>""", foot("The Core, 2024 · Play Padel via Tribune, 2025 (as reported)")))

# 04 PRICE: dumbbell rows on a 0–4,000 scale
rows = [("Padel 360, Worli", "Mumbai", 3500, 4000), ("7Padel", "Mumbai, by location", 1250, 3000), ("Kolkata clubs", "starting prices", 1500, 2250)]
W = 904
def x(v):
    return 14 + v / 4000 * (W - 28)
dh = ""
for name, sub, lo, hi in rows:
    dh += f"""<div style="display: flex; flex-direction: column; gap: 14px">
<div style="display: flex; justify-content: space-between; align-items: baseline"><span style="font-size: 32px; font-weight: 600">{name} <span style="font-weight: 400; color: #9AA6B8; font-size: 26px">· {sub}</span></span>
<span style="{GROT}; font-weight: 700; font-size: 34px">₹{lo:,}–{hi:,}</span></div>
<div style="position: relative; height: 36px">
<div style="position: absolute; left: 0; right: 0; top: 17px; height: 2px; background: #26344D"></div>
<div style="position: absolute; left: {x(lo):.0f}px; width: {x(hi)-x(lo):.0f}px; top: 14px; height: 8px; background: #4FD1C5; border-radius: 4px"></div>
<div style="position: absolute; left: {x(lo)-14:.0f}px; top: 4px; width: 28px; height: 28px; border-radius: 50%; background: #4FD1C5"></div>
<div style="position: absolute; left: {x(hi)-14:.0f}px; top: 4px; width: 28px; height: 28px; border-radius: 50%; background: #4FD1C5"></div>
</div></div>"""
axis = "".join(f'<span style="position: absolute; left: {x(v):.0f}px; transform: translateX({"0" if v == 0 else "-100%" if v == 4000 else "-50%"}); {MONO}; font-size: 22px; color: #9AA6B8">₹{v:,}</span>' for v in (0, 2000, 4000))
slides.append(page(4, f"""<div style="display: flex; flex-direction: column; gap: 44px">
<div style="display: flex; flex-direction: column; gap: 18px">{kicker("THE PRICE")}{head("An hour on court sells for ₹1,250–4,000")}</div>
<div role="img" aria-label="Hourly court prices: Padel 360 Worli 3,500 to 4,000 rupees; 7Padel Mumbai 1,250 to 3,000; Kolkata clubs from 1,500 to 2,250" style="display: flex; flex-direction: column; gap: 40px">
{dh}
<div style="position: relative; height: 30px">{axis}</div>
</div>
{card('Split four ways, that\'s about <span style="color: #F5B642; font-weight: 600">₹300–1,000 a player</span>: India\'s priciest racket sport, ~3× pickleball.')}
</div>""", foot("Time Out Mumbai, Aug 2026 · t2 Online, Dec 2025 · Hudle 2026")))

# 05 PAYBACK maths: bars of hours to recover ₹25 lakh
pb = [(1500, 1667), (2000, 1250), (3000, 833), (4000, 625)]
bars = ""
for price, hrs in pb:
    hi = price == 2000
    c = "#F5B642" if hi else "#5A6880"
    bars += f"""<div style="display: flex; align-items: center; gap: 24px">
<span style="width: 210px; flex-shrink: 0; font-size: 30px; font-weight: {600 if hi else 500}; color: {'#F3F0E8' if hi else '#B7C0CE'}">₹{price:,}/hr</span>
<div style="flex-grow: 1; display: flex; align-items: center; gap: 18px">
<div style="width: {hrs/1667*480:.0f}px; height: 48px; border-radius: 8px; background: {c}"></div>
<span style="{GROT}; font-weight: 700; font-size: 34px; white-space: nowrap; color: {'#F5B642' if hi else '#F3F0E8'}">{hrs:,} hrs</span></div></div>"""
slides.append(page(5, f"""<div style="display: flex; flex-direction: column; gap: 44px">
<div style="display: flex; flex-direction: column; gap: 18px">{kicker("THE PAYBACK MATHS")}{head("At ₹2,000 an hour, 1,250 booked hours repay the court")}</div>
<div style="display: flex; flex-direction: column; gap: 20px">
<span style="{MONO}; font-size: 22px; color: #9AA6B8">HOURS OF BOOKINGS TO EARN BACK ₹25 LAKH</span>
<div role="img" aria-label="Hours to recover 25 lakh: 1,667 at 1,500 an hour; 1,250 at 2,000; 833 at 3,000; 625 at 4,000" style="display: flex; flex-direction: column; gap: 26px">{bars}</div>
</div>
{card("Four booked hours a day gets there in about 10 months, before rent, staff and power. One operator says its courts pay back in 18–24 months.")}
</div>""", foot("Our maths: ₹25 lakh ÷ hourly rate · PadelPark via The Core, 2024")))

# 06 TWIST (amber)
slides.append(page(6, f"""<div style="display: flex; flex-direction: column; gap: 52px">
<span style="{MONO}; font-size: 22px; letter-spacing: 0.12em">THE CATCH</span>
<p style="margin: 0; {GROT}; font-weight: 700; font-size: 88px; line-height: 1.02; letter-spacing: -0.035em">Just 40 venues take 75% of India's padel bookings.</p>
<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 40px; padding-top: 40px; border-top: 2px solid #0E1726">
<div style="display: flex; flex-direction: column; gap: 12px">
<span style="{MONO}; font-size: 22px; letter-spacing: 0.12em">WHERE IT'S PACKED</span>
<span style="font-size: 34px; line-height: 1.3; font-weight: 500">Delhi NCR has 636 active players per court, Mumbai 505. The national average is 305.</span></div>
<div style="display: flex; flex-direction: column; gap: 12px">
<span style="{MONO}; font-size: 22px; letter-spacing: 0.12em">WHERE IT ISN'T</span>
<span style="font-size: 34px; line-height: 1.3; font-weight: 500">In some areas, courts are going up faster than players, one operator warned in 2025.</span></div>
</div></div>""", '<span>Hudle 2026 · Play Padel via Tribune, 2025</span><span style="white-space: nowrap">Keep swiping</span>',
                   bg="#F5B642", fg="#0E1726", rule="#0E1726", muted="#0E1726"))

# 07 WAFFLE: India's share of world courts (500 / 58,300 = 0.86% -> 1 dot)
dots = "".join(f'<div style="width:40px;height:40px;border-radius:50%;background:{"#F5B642" if i == 0 else "#26344D"}"></div>' for i in range(100))
slides.append(page(7, f"""<div style="display: flex; flex-direction: column; gap: 48px">
<div style="display: flex; flex-direction: column; gap: 18px">{kicker("THE HEADROOM")}{head('India has under <span style="color: #F5B642">1 in 100</span> of the world\'s padel courts', 68)}</div>
<div style="display: flex; gap: 56px; align-items: center">
<div role="img" aria-label="Waffle: about 1 of 100 dots for India's roughly 500 courts out of 58,300 worldwide" style="display: grid; grid-template-columns: repeat(10, 40px); gap: 12px">{dots}</div>
<div style="display: flex; flex-direction: column; gap: 28px; font-size: 30px; line-height: 1.35; color: #B7C0CE">
<div><span style="display: inline-block; width: 26px; height: 26px; border-radius: 50%; background: #F5B642; vertical-align: -3px; margin-right: 14px"></span>India: ~500</div>
<div><span style="display: inline-block; width: 26px; height: 26px; border-radius: 50%; background: #26344D; vertical-align: -3px; margin-right: 14px"></span>World: 58,300</div>
</div></div>
{card("The world added about 7,900 courts in 2025, roughly 22 a day. Hudle expects India's padel market to grow about 10× by 2036.")}
</div>""", foot("Playtomic Global Padel Report 2026 · Hudle 2026")))

# 08 CLOSE
slides.append(page(8, f"""<div style="display: flex; flex-direction: column; gap: 48px">
<div style="display: flex; flex-direction: column; gap: 22px">
{kicker("THE TAKEAWAY")}
<p style="margin: 0; {GROT}; font-weight: 700; font-size: 80px; line-height: 1.02; letter-spacing: -0.03em">A padel court is a property bet with a net in the middle.</p>
<p style="margin: 0; font-size: 34px; line-height: 1.35; color: #B7C0CE">In a packed city, 1,250 hours come fast. In the wrong spot, they may never come.</p>
</div>
<div style="display: flex; flex-direction: column; gap: 20px">
<div style="display: flex; align-items: center; gap: 22px; background: #16223A; border-radius: 20px; padding: 28px 36px">
<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#F5B642" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3h12v18l-6-4-6 4z"></path></svg>
<span style="font-size: 32px; font-weight: 500">Save this before you build one</span></div>
<div style="display: flex; align-items: center; gap: 22px; background: #16223A; border-radius: 20px; padding: 28px 36px">
<svg aria-hidden="true" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#4FD1C5" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="8" r="4"></circle><path d="M2 21c0-4 3-6 7-6s7 2 7 6M19 8v6M16 11h6"></path></svg>
<span style="font-size: 32px; font-weight: 500">Sunday: the business of the WPL</span></div>
</div>
<div style="display: flex; flex-direction: column; gap: 10px; padding-top: 28px; border-top: 1px solid #26344D">
<span style="{MONO}; font-size: 20px; letter-spacing: 0.12em; color: #9AA6B8">SOURCES</span>
<span style="font-size: 23px; line-height: 1.5; color: #B7C0CE">The Core (May 2024) · Tribune / Play Padel (Apr 2025) · Time Out Mumbai (Aug 2026) · t2 Online (Dec 2025) · Hudle India Padel Report 2026 via Passionate in Marketing and KhelNow · Playtomic Global Padel Report 2026. Payback hours are our maths; costs and prices as reported.</span>
</div></div>""", '<span>The data and money behind the game</span><span>DEEP DIVE</span>'))

for i, s in enumerate(slides, 1):
    (OUT / f"{i:02d}.html").write_text(s)
print("wrote", len(slides))
