"""Builds the 6 slide HTML files for the 9 Dec 2026 post: Gukesh vs Sindarov, the world title match in numbers."""
import pathlib

OUT = pathlib.Path(__file__).parent
N = 6
MONO = "font-family: 'JetBrains Mono', monospace"
GROT = "font-family: 'Space Grotesk', sans-serif"
TEAL, CORAL, AMBER, GREY = "#4FD1C5", "#F28C6B", "#F5B642", "#5A6880"


def page(i, body, src, bg="#0E1726", fg="#F3F0E8", rule="#26344D", muted="#9AA6B8"):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0}}</style></head><body>
<div style="position: relative; width: 1080px; height: 1350px; box-sizing: border-box; padding: 88px; background: {bg}; color: {fg}; font-family: Inter, sans-serif; display: flex; flex-direction: column; justify-content: space-between; overflow: hidden">
<div style="display: flex; justify-content: space-between; align-items: center; padding-bottom: 24px; border-bottom: 1px solid {rule}; {MONO}; font-size: 22px; letter-spacing: 0.12em; color: {muted}">
<span>THE SPORTS LEDGER</span><span>{i:02d} / {N:02d}</span>
</div>
{body}
<div style="display: flex; justify-content: space-between; align-items: center; gap: 32px; {MONO}; font-size: 22px; color: {muted}">
{src}
</div>
</div>
</body></html>"""


def kicker(t, c=AMBER):
    return f'<span style="{MONO}; font-size: 22px; letter-spacing: 0.12em; color: {c}">{t}</span>'


def head(t, size=76):
    return f'<p style="margin: 0; {GROT}; font-weight: 700; font-size: {size}px; line-height: 1.04; letter-spacing: -0.03em">{t}</p>'


def card(t):
    return f'<div style="background: #16223A; border-radius: 20px; padding: 30px 36px; font-size: 30px; line-height: 1.4; color: #D6DCE5">{t}</div>'


def foot(src):
    return f'<span>@thesportsledger_official</span><span style="text-align: right">{src}</span>'


SWIPE = """<span>@thesportsledger_official</span>
<span style="display: flex; align-items: center; gap: 14px; font-size: 26px; color: #F5B642">SWIPE
<svg aria-hidden="true" width="40" height="24" viewBox="0 0 40 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12h34M26 3l10 9-10 9"></path></svg></span>"""
PILL = f'<span style="align-self: flex-start; {MONO}; font-size: 22px; letter-spacing: 0.12em; color: {AMBER}; border: 2px solid {AMBER}; border-radius: 999px; padding: 10px 20px">SPORTS STATS · WORLD CHESS TITLE</span>'

slides = []

# 01 COVER — versus: match score, race to 7.5
TRACK = 904
def race(name, sub, pts, c):
    w = pts / 7.5 * TRACK
    return f"""<div style="display: flex; flex-direction: column; gap: 12px">
<div style="display: flex; justify-content: space-between; align-items: baseline">
<span style="font-size: 36px; font-weight: 600">{name} <span style="{MONO}; font-size: 22px; letter-spacing: 0.12em; color: {c}">{sub}</span></span>
<span style="{GROT}; font-weight: 700; font-size: 96px; line-height: 1; letter-spacing: -0.04em">{pts:g}</span></div>
<div style="position: relative; height: 44px; background: #16223A; border-radius: 8px">
<div style="width: {w:.0f}px; height: 44px; background: {c}; border-radius: 8px"></div></div></div>"""

slides.append(page(1, f"""<div style="display: flex; flex-direction: column; gap: 46px">
<div style="display: flex; flex-direction: column; gap: 26px">{PILL}
{head('Gukesh must win <span style="color: #F5B642">both</span> last games to keep his crown', 84)}</div>
<div role="img" aria-label="Match score after 12 of 14 games: Sindarov 7, Gukesh 5. First to 7.5 points wins." style="position: relative; display: flex; flex-direction: column; gap: 34px">
{race('Sindarov', 'CHALLENGER', 7, CORAL)}
{race('Gukesh', 'CHAMPION', 5, TEAL)}
<div style="display: flex; justify-content: space-between; {MONO}; font-size: 22px; color: #9AA6B8"><span>SCORE AFTER 12 OF 14 GAMES</span><span style="color: #F3F0E8">7.5 WINS →|</span></div>
</div>
</div>""", SWIPE))

# 02 GAME STRIP — 12 games, 4 decisive
games = [(1, "24 NOV", "D"), (2, "25 NOV", "D"), (3, "26 NOV", "D"), (4, "28 NOV", "D"), (5, "29 NOV", "S"), (6, "30 NOV", "S"),
         (7, "2 DEC", "D"), (8, "3 DEC", "D"), (9, "4 DEC", "D"), (10, "6 DEC", "D"), (11, "7 DEC", "G"), (12, "8 DEC", "S")]
note = {6: "25 MOVES", 11: "68 MOVES", 12: "33 MOVES"}
tiles = ""
for g, d, r in games:
    bg, fg, lab = {"D": ("#16223A", "#9AA6B8", "DRAW"), "S": (CORAL, "#0E1726", "SINDAROV"), "G": (TEAL, "#0E1726", "GUKESH")}[r]
    tiles += f"""<div style="background: {bg}; border-radius: 14px; height: 196px; padding: 18px 10px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: space-between; color: {fg}">
<span style="{GROT}; font-weight: 700; font-size: 44px; line-height: 1; color: {'#0E1726' if r != 'D' else '#F3F0E8'}">G{g}</span>
<span style="{MONO}; font-size: 22px; font-weight: 500; letter-spacing: -0.02em">{lab}</span></div>"""
slides.append(page(2, f"""<div style="display: flex; flex-direction: column; gap: 44px">
<div style="display: flex; flex-direction: column; gap: 18px">{kicker('12 GAMES, 4 WINNERS')}
{head('8 draws. Of the 4 wins, <span style="color: #F5B642">Sindarov took 3</span>')}</div>
<div role="img" aria-label="Results of games 1 to 12: games 1 to 4 drawn, Sindarov won games 5 and 6, games 7 to 10 drawn, Gukesh won game 11, Sindarov won game 12." style="display: grid; grid-template-columns: repeat(6, 1fr); gap: 14px">{tiles}</div>
{card('Gukesh broke through in Game 11 after 68 moves. Sindarov hit back the next day in 33, on his 21st birthday.')}
</div>""", foot("FIDE game reports · World Chess")))

# 03 UNDERDOG — ranks and head-to-head
def stat(lab, c, big, sub):
    return f"""<div style="display: flex; flex-direction: column; gap: 12px; padding: 36px 0">
<span style="{MONO}; font-size: 22px; letter-spacing: 0.12em; color: {c}">{lab}</span>
<span style="{GROT}; font-weight: 700; font-size: 120px; line-height: 1; letter-spacing: -0.04em">{big}</span>
<span style="font-size: 30px; line-height: 1.35; color: #B7C0CE">{sub}</span></div>"""
slides.append(page(3, f"""<div style="display: flex; flex-direction: column; gap: 40px">
<div style="display: flex; flex-direction: column; gap: 18px">{kicker('THE UNDERDOG')}
{head('The champion is ranked 22 places below his challenger')}</div>
<div style="display: grid; grid-template-columns: 1fr 1fr; border-top: 1px solid #26344D; border-bottom: 1px solid #26344D">
<div style="border-right: 1px solid #26344D; padding-right: 32px">{stat('GUKESH · CHAMPION', TEAL, '#26', 'in the world, rated 2710')}</div>
<div style="padding-left: 36px">{stat('SINDAROV · CHALLENGER', CORAL, '<span style="color: #F5B642">#4</span>', 'in the world, rated 2782')}</div>
</div>
{card('Before Geneva, Gukesh had never beaten Sindarov in classical chess: 2 losses, 1 draw.')}
</div>""", foot("FIDE Nov list via Chess.com · Al Jazeera")))

# 04 AMBER TWIST — what Gukesh needs
def step(day, what, col):
    return f"""<div style="display: flex; gap: 28px; align-items: center; padding: 28px 0; border-top: 3px solid #0E1726">
<span style="{MONO}; font-size: 24px; letter-spacing: 0.08em; width: 200px; flex-shrink: 0">{day}</span>
<span style="{GROT}; font-weight: 700; font-size: 52px; line-height: 1.08">{what}<br><span style="font-weight: 500; font-size: 32px">{col}</span></span></div>"""
slides.append(page(4, f"""<div style="display: flex; flex-direction: column; gap: 36px">
<div style="display: flex; flex-direction: column; gap: 18px">{kicker('THE MATHS', '#0E1726')}
{head('1 win in 12 games. Now he needs 2 in 2.', 88)}</div>
<div style="display: flex; flex-direction: column">
{step('THU 10 DEC', 'Game 13: must win', 'Gukesh has Black')}
{step('FRI 11 DEC', 'Game 14: must win', 'Gukesh has White')}
{step('SAT 12 DEC', 'At 7–7: tiebreaks', 'rapid, then blitz')}
</div>
<p style="margin: 0; font-size: 34px; line-height: 1.35; font-weight: 600">One draw, and Sindarov is world champion.</p>
</div>""", foot("FIDE match regulations").replace("@thesportsledger_official", "@thesportsledger_official"),
    bg=AMBER, fg="#0E1726", rule="#0E1726", muted="#0E1726"))

# 05 MONEY — $200,000 per win
W = 560
def mbar(name, wins, v, c, valc):
    return f"""<div style="display: flex; flex-direction: column; gap: 12px">
<span style="font-size: 34px; font-weight: 600">{name} <span style="color: #B7C0CE; font-weight: 400">· {wins}</span></span>
<div style="display: flex; align-items: center; gap: 20px"><div style="width: {v/600*W:.0f}px; height: 64px; background: {c}; border-radius: 8px"></div>
<span style="{GROT}; font-weight: 700; font-size: 60px; color: {valc}">${v}K</span></div></div>"""
slides.append(page(5, f"""<div style="display: flex; flex-direction: column; gap: 44px">
<div style="display: flex; flex-direction: column; gap: 18px">{kicker('THE $2.5M PURSE')}
{head('Every win pays $200,000. Sindarov has banked <span style="color: #F5B642">$600,000</span>')}</div>
<div role="img" aria-label="Win bonuses so far: Sindarov 600,000 dollars for 3 wins, Gukesh 200,000 dollars for 1 win." style="display: flex; flex-direction: column; gap: 40px">
{mbar('Sindarov', '3 wins', 600, AMBER, AMBER)}
{mbar('Gukesh', '1 win', 200, GREY, '#F3F0E8')}
</div>
{card('The rest of the fund is split 50:50. If Game 13 is drawn: about <b style="color: #F3F0E8">$1.45M</b> for Sindarov, <b style="color: #F3F0E8">$1.05M</b> for Gukesh.')}
</div>""", foot("FIDE prize rules · split is our maths")))

# 06 CLOSE — question + sources
srcs = ["FIDE: match regulations, prize fund, game reports 8–12", "World Chess: match guide, games 1–10",
        "Chess.com: FIDE rating list, Nov 2026", "Al Jazeera: head-to-head (22 Nov 2026)"]
slides.append(page(6, f"""<div style="display: flex; flex-direction: column; gap: 40px">
<div style="display: flex; flex-direction: column; gap: 18px">{kicker('YOUR CALL')}
{head('Sindarov on Thursday, or a <span style="color: #F5B642">Gukesh comeback</span>?', 84)}</div>
<p style="margin: 0; font-size: 34px; line-height: 1.4; color: #D6DCE5">The youngest title match ever: both players were 20 at the start. Pick your winner in the comments.</p>
<div style="border-top: 1px solid #26344D; padding-top: 30px; display: flex; flex-direction: column; gap: 14px">
{kicker('SOURCES', '#9AA6B8')}
{''.join(f'<span style="font-size: 24px; line-height: 1.35; color: #B7C0CE">{s}</span>' for s in srcs)}
</div></div>""", foot("Score as of 9 Dec 2026, after Game 12")))

for k, s in enumerate(slides, 1):
    (OUT / f"{k:02d}.html").write_text(s)
print("built", len(slides))
