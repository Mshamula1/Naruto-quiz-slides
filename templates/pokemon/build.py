# "Guess That Pokémon" — "Poké Pop" slide builder (v2, owner asked for Pokémon colors + more pop, 2026-11-28).
# usage: python3 build.py spec.py out.html
#   spec.py defines SLIDES = [(scene_svg, hero_svg, clue_html), ...]  (exactly 8, hardest first)
#   Both SVG layers use a 1000x1000 viewBox. The spotlight disc is centred at (500,500), r=420.
#   scene = background painting, clipped to the disc.  hero = the main object, NOT clipped (it may pop out of the disc).
#   Use the shared gradients/filters from DEFS below (url(#gGold), url(#sh) ...). Outline colour: INK.
#   ART RULE: original drawings of generic objects/places/ideas only. Never a Pokémon, Poké Ball, badge, Pokédex, type icon or logo.
import sys, os, runpy
HERE = os.path.dirname(os.path.abspath(__file__))
F = 'file://' + os.path.join(HERE, 'fonts')
RED, YEL, BLUE, DBLUE, INK, WHITE = '#e3350d', '#ffcb05', '#2a75bb', '#1b4f9c', '#1d2c5e', '#ffffff'
NUMS = ["01 · HARDEST", "02", "03", "04", "05", "06", "07", "08 · EASIEST"]
RANKS = ["CHAMPION", "ELITE FOUR", "GYM LEADER", "ACE TRAINER", "BADGE HUNTER", "ROOKIE", "YOUNGSTER", "NO STARTER YET"]
SWIPE = ["SWIPE →"] * 6 + ["LAST CLUE →", "REVEAL →"]

CSS = '''<style>
@font-face{font-family:Lilita;src:url(%(F)s/lilita-one-latin-400-normal.woff2)}
@font-face{font-family:Rubik;font-weight:500;src:url(%(F)s/rubik-latin-500-normal.woff2)}
@font-face{font-family:Rubik;font-weight:700;src:url(%(F)s/rubik-latin-700-normal.woff2)}
@font-face{font-family:Rubik;font-weight:800;src:url(%(F)s/rubik-latin-800-normal.woff2)}
*{box-sizing:border-box;margin:0;padding:0}
body{background:#000}
.slide{width:1080px;height:1920px;position:relative;overflow:hidden;color:#fff;font-family:Rubik,sans-serif;background:#2a75bb}
.rays{position:absolute;inset:-200px;background:repeating-conic-gradient(from 0deg at 50%% 40%%,#3a8ad6 0deg 7.5deg,#2a75bb 7.5deg 15deg)}
.vig{position:absolute;inset:0;background:radial-gradient(ellipse 80%% 60%% at 50%% 38%%,transparent 45%%,rgba(18,52,110,.75) 100%%)}
.dots{position:absolute;inset:0;background:radial-gradient(circle,rgba(255,255,255,.22) 3px,transparent 3.6px) 0 0/30px 30px;
  -webkit-mask-image:linear-gradient(180deg,#000 0,transparent 22%%,transparent 78%%,#000 100%%)}
.outl{text-shadow:0 5px 0 #1d2c5e,0 -5px 0 #1d2c5e,5px 0 0 #1d2c5e,-5px 0 0 #1d2c5e,4px 4px 0 #1d2c5e,-4px 4px 0 #1d2c5e,4px -4px 0 #1d2c5e,-4px -4px 0 #1d2c5e,0 12px 0 #1d2c5e}
.tag{position:absolute;top:84px;left:56px;background:#e3350d;border:7px solid #1d2c5e;border-radius:999px;padding:6px 30px 10px;font-family:Lilita;font-size:54px;transform:rotate(-4deg);box-shadow:0 10px 0 #1d2c5e}
.tag b{color:#ffcb05;font-weight:400}
.brand{position:absolute;top:92px;right:56px;font-family:Lilita;font-size:34px;line-height:1;text-align:right;color:#fff}
.brand small{display:block;font-size:52px;color:#ffcb05}
.art{position:absolute;left:40px;top:190px;width:1000px;height:1000px}
.card{position:absolute;left:52px;right:52px;top:1190px;height:500px;background:#fff;border:9px solid #1d2c5e;border-radius:44px;box-shadow:0 16px 0 #1d2c5e}
.card .num{position:absolute;top:-38px;left:40px;background:#ffcb05;color:#1d2c5e;border:7px solid #1d2c5e;border-radius:18px;font-family:Lilita;font-size:44px;padding:2px 26px 6px;transform:rotate(-2deg)}
.card .clue{position:absolute;left:52px;right:52px;top:70px;bottom:40px;display:flex;align-items:center;font-family:Rubik;font-weight:800;font-size:66px;line-height:1.15;color:#1d2c5e;text-transform:uppercase}
.card .clue em{font-style:normal;color:#fff;background:#e3350d;padding:0 12px;border-radius:12px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.prog{position:absolute;left:0;right:0;top:1728px;display:flex;justify-content:center;gap:16px}
.prog i{width:34px;height:34px;border-radius:50%%;background:#fff;border:6px solid #1d2c5e}
.prog i.on{background:#ffcb05}.prog i.now{background:#e3350d;transform:scale(1.25)}
.foot{position:absolute;left:56px;right:56px;top:1800px;display:flex;justify-content:space-between;font-family:Lilita;font-size:42px}
.foot span{color:#ffcb05}
</style>''' % {'F': F}

DEFS = '''<svg width="0" height="0" style="position:absolute"><defs>
<linearGradient id="gGold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff3a8"/><stop offset=".35" stop-color="#ffcb05"/><stop offset="1" stop-color="#e08a00"/></linearGradient>
<linearGradient id="gGoldS" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#c46d00"/><stop offset=".45" stop-color="#ffd84a"/><stop offset=".6" stop-color="#fff6c2"/><stop offset="1" stop-color="#d98200"/></linearGradient>
<linearGradient id="gRed" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff7a5c"/><stop offset=".4" stop-color="#e3350d"/><stop offset="1" stop-color="#a51c00"/></linearGradient>
<linearGradient id="gBlue" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7cc4ff"/><stop offset=".5" stop-color="#2a75bb"/><stop offset="1" stop-color="#173f85"/></linearGradient>
<linearGradient id="gStone" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c9cfdc"/><stop offset=".5" stop-color="#8d96ab"/><stop offset="1" stop-color="#535c75"/></linearGradient>
<linearGradient id="gStoneD" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7d86a0"/><stop offset="1" stop-color="#3c4460"/></linearGradient>
<linearGradient id="gWood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9935a"/><stop offset="1" stop-color="#8a4b22"/></linearGradient>
<linearGradient id="gSkyDay" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5fc3ff"/><stop offset=".7" stop-color="#b8ecff"/><stop offset="1" stop-color="#fff4c4"/></linearGradient>
<linearGradient id="gSkyDusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b3fa8"/><stop offset=".55" stop-color="#d94f9e"/><stop offset="1" stop-color="#ffb347"/></linearGradient>
<linearGradient id="gSkyNight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14123f"/><stop offset=".6" stop-color="#3a2a8c"/><stop offset="1" stop-color="#7b4fd1"/></linearGradient>
<linearGradient id="gGrass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8ef05c"/><stop offset="1" stop-color="#2fa83a"/></linearGradient>
<linearGradient id="gGrassD" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3fbf55"/><stop offset="1" stop-color="#1c7a3a"/></linearGradient>
<linearGradient id="gSand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe2a3"/><stop offset="1" stop-color="#e3a65a"/></linearGradient>
<linearGradient id="gGlass" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffffff" stop-opacity=".95"/><stop offset=".3" stop-color="#d9f3ff" stop-opacity=".6"/><stop offset="1" stop-color="#9fd8ff" stop-opacity=".75"/></linearGradient>
<radialGradient id="gGlowW"><stop offset="0" stop-color="#fff"/><stop offset=".35" stop-color="#fff" stop-opacity=".8"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<radialGradient id="gGlowY"><stop offset="0" stop-color="#fffbd6"/><stop offset=".4" stop-color="#ffcb05" stop-opacity=".85"/><stop offset="1" stop-color="#ffcb05" stop-opacity="0"/></radialGradient>
<radialGradient id="gGlowC"><stop offset="0" stop-color="#ffffff"/><stop offset=".3" stop-color="#9ff4ff" stop-opacity=".9"/><stop offset="1" stop-color="#3fd0ff" stop-opacity="0"/></radialGradient>
<radialGradient id="gGlowP"><stop offset="0" stop-color="#ffe9ff"/><stop offset=".35" stop-color="#c77dff" stop-opacity=".9"/><stop offset="1" stop-color="#7b2cbf" stop-opacity="0"/></radialGradient>
<radialGradient id="gDisc" cx=".5" cy=".42" r=".6"><stop offset="0" stop-color="#ffffff"/><stop offset=".75" stop-color="#fff6cf"/><stop offset="1" stop-color="#ffe27a"/></radialGradient>
<filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="14" stdDeviation="0" flood-color="#1d2c5e" flood-opacity=".9"/></filter>
<filter id="soft" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="18" stdDeviation="14" flood-color="#0b1a40" flood-opacity=".45"/></filter>
<filter id="blur"><feGaussianBlur stdDeviation="12"/></filter>
<clipPath id="disc"><circle cx="500" cy="500" r="420"/></clipPath>
</defs></svg>'''

STAR = lambda x, y, s, c='#fff': f'<path transform="translate({x} {y}) scale({s})" d="M0 -50 C7 -10 10 -7 50 0 C10 7 7 10 0 50 C-7 10 -10 7 -50 0 C-10 -7 -7 -10 0 -50Z" fill="{c}" stroke="#1d2c5e" stroke-width="{6/s:.1f}"/>'
BURST = '<path d="' + 'M' + ' L'.join(
    f'{500 + (470 if k % 2 == 0 else 430) * __import__("math").cos(k * 3.14159 / 16):.0f} {500 + (470 if k % 2 == 0 else 430) * __import__("math").sin(k * 3.14159 / 16):.0f}'
    for k in range(32)) + 'Z" fill="#ffcb05" stroke="#1d2c5e" stroke-width="9" stroke-linejoin="round"/>'

def spot(scene, hero):
    return f'''<svg class="art" viewBox="0 0 1000 1000">
  {BURST}
  <circle cx="500" cy="500" r="420" fill="url(#gDisc)" stroke="#1d2c5e" stroke-width="12"/>
  <g clip-path="url(#disc)">{scene}</g>
  <circle cx="500" cy="500" r="420" fill="none" stroke="#1d2c5e" stroke-width="12"/>
  <path d="M190 330 A340 340 0 0 1 380 150" fill="none" stroke="#fff" stroke-width="18" stroke-linecap="round" opacity=".7"/>
  <g filter="url(#soft)">{hero}</g>
</svg>'''

def base(inner):
    return f'<section class="slide"><div class="rays"></div><div class="vig"></div><div class="dots"></div>{inner}</section>\n'

def clue_slide(i, scene, hero, clue):
    prog = ''.join('<i class="%s"></i>' % ('now' if k == i else 'on' if k < i else '') for k in range(8))
    return base(f'''
  <div class="tag outl">CLUE <b>{i+1}</b>/8</div>
  <div class="brand outl">GUESS THAT<small>POKÉMON</small></div>
  {spot(scene, hero)}
  <div class="card"><div class="num">{NUMS[i]}</div><div class="clue"><div>{clue}</div></div></div>
  <div class="prog">{prog}</div>
  <div class="foot outl"><div>{SWIPE[i]}</div><div>GOT IT HERE? <span>{RANKS[i]}</span></div></div>''')

QMARK = '''<g filter="url(#sh)"><text x="500" y="690" text-anchor="middle" font-family="Lilita" font-size="560" fill="url(#gRed)" stroke="#1d2c5e" stroke-width="16" paint-order="stroke">?</text></g>'''

def cover():
    scene = '''<rect width="1000" height="1000" fill="url(#gSkyDay)"/>
   <circle cx="500" cy="470" r="260" fill="url(#gGlowY)"/>
   <g fill="#fff" stroke="#1d2c5e" stroke-width="7"><path d="M150 300 C150 260 210 250 230 275 C250 230 330 240 330 290 C370 290 380 340 340 345 L160 345 C120 345 120 300 150 300Z"/><path d="M660 230 C660 200 710 190 725 210 C745 175 810 185 805 225 C840 225 845 265 812 268 L668 268 C635 268 636 232 660 230Z"/></g>
   <path d="M60 760 C200 690 360 720 500 700 C660 680 800 720 960 690 L960 1000 L60 1000Z" fill="url(#gGrass)" stroke="#1d2c5e" stroke-width="8"/>
   <g fill="url(#gGrassD)" stroke="#1d2c5e" stroke-width="6">''' + ''.join(f'<path d="M{x} 1000 L{x+18} {y} L{x+36} 1000Z"/>' for x, y in [(90,780),(140,820),(780,800),(830,770),(880,830),(200,850),(720,850)]) + '''</g>'''
    hero = QMARK + STAR(230, 470, 1.1, '#ffcb05') + STAR(800, 420, .8, '#fff') + STAR(760, 640, .55, '#ffcb05') + STAR(270, 250, .5, '#fff')
    return base(f'''
  <div style="position:absolute;top:70px;left:0;right:0;text-align:center"><span style="display:inline-block;background:#fff;color:#1d2c5e;border:7px solid #1d2c5e;font-family:Lilita;font-size:40px;padding:4px 30px 8px;border-radius:999px;box-shadow:0 8px 0 #1d2c5e">TRAINER QUIZ</span></div>
  <div style="position:absolute;top:165px;left:0;right:0;text-align:center;font-family:Lilita;line-height:1">
    <div class="outl" style="font-size:150px;color:#fff">GUESS THAT</div>
    <div style="font-size:210px;color:#ffcb05;text-shadow:0 8px 0 #1d2c5e,0 -8px 0 #1d2c5e,8px 0 0 #1d2c5e,-8px 0 0 #1d2c5e,6px 6px 0 #1d2c5e,-6px 6px 0 #1d2c5e,6px -6px 0 #1d2c5e,-6px -6px 0 #1d2c5e,0 20px 0 #e3350d,0 26px 0 #1d2c5e">POKÉMON</div></div>
  <svg class="art" style="top:560px;left:90px;width:900px;height:900px" viewBox="0 0 1000 1000">{BURST}<circle cx="500" cy="500" r="420" fill="url(#gDisc)" stroke="#1d2c5e" stroke-width="12"/><g clip-path="url(#disc)">{scene}</g><circle cx="500" cy="500" r="420" fill="none" stroke="#1d2c5e" stroke-width="12"/><path d="M190 330 A340 340 0 0 1 380 150" fill="none" stroke="#fff" stroke-width="18" stroke-linecap="round" opacity=".7"/><g filter="url(#soft)">{hero}</g></svg>
  <div style="position:absolute;top:1495px;left:0;right:0;text-align:center"><span style="display:inline-block;background:#e3350d;color:#fff;border:8px solid #1d2c5e;font-family:Lilita;font-size:64px;padding:6px 44px 12px;border-radius:999px;transform:rotate(-3deg);box-shadow:0 12px 0 #1d2c5e">8 clues · hardest first</span></div>
  <div class="outl" style="position:absolute;top:1660px;left:0;right:0;text-align:center;font-family:Lilita;font-size:64px;color:#fff">only REAL trainers get it on <span style="color:#ffcb05">clue 1</span></div>
  <div class="outl" style="position:absolute;top:1790px;left:0;right:0;text-align:center;font-family:Lilita;font-size:48px;color:#ffcb05">swipe →</div>''')

def final():
    scene = '<rect width="1000" height="1000" fill="url(#gSkyDusk)"/><circle cx="500" cy="500" r="330" fill="url(#gGlowY)"/>'
    hero = QMARK + STAR(220, 300, 1.0, '#ffcb05') + STAR(790, 330, .7, '#fff') + STAR(780, 700, 1.0, '#ffcb05') + STAR(230, 720, .6, '#fff')
    return base(f'''
  <div class="outl" style="position:absolute;top:90px;left:0;right:0;text-align:center;font-family:Lilita;font-size:56px;letter-spacing:3px;color:#ffcb05">THE REVEAL</div>
  <svg class="art" style="top:180px" viewBox="0 0 1000 1000">{BURST}<circle cx="500" cy="500" r="420" fill="url(#gDisc)" stroke="#1d2c5e" stroke-width="12"/><g clip-path="url(#disc)">{scene}</g><circle cx="500" cy="500" r="420" fill="none" stroke="#1d2c5e" stroke-width="12"/><g filter="url(#soft)">{hero}</g></svg>
  <div style="position:absolute;top:1190px;left:0;right:0;text-align:center;font-family:Lilita;font-size:140px;line-height:.92">
    <div class="outl" style="color:#fff">WHO'S THAT</div>
    <div style="color:#ffcb05;text-shadow:0 7px 0 #1d2c5e,0 -7px 0 #1d2c5e,7px 0 0 #1d2c5e,-7px 0 0 #1d2c5e,5px 5px 0 #1d2c5e,-5px 5px 0 #1d2c5e,5px -5px 0 #1d2c5e,-5px -5px 0 #1d2c5e,0 16px 0 #e3350d,0 22px 0 #1d2c5e">POKÉMON?</div></div>
  <div style="position:absolute;top:1520px;left:0;right:0;text-align:center">
    <div style="display:inline-block;background:#fff;color:#1d2c5e;border:8px solid #1d2c5e;font-family:Rubik;font-weight:800;font-size:54px;padding:12px 40px;border-radius:24px;text-transform:uppercase;box-shadow:0 12px 0 #1d2c5e">Drop your guess below</div>
    <div class="outl" style="margin-top:36px;font-family:Lilita;font-size:46px">and tell us which clue gave it away</div></div>
  <div class="outl" style="position:absolute;top:1800px;left:0;right:0;text-align:center;font-family:Lilita;font-size:44px;letter-spacing:2px;color:#ffcb05">ANSWER PINNED LATER</div>''')

if __name__ == '__main__':
    spec = runpy.run_path(sys.argv[1], init_globals=dict(RED=RED, YEL=YEL, BLUE=BLUE, DBLUE=DBLUE, INK=INK, WHITE=WHITE, STAR=STAR))
    slides = spec['SLIDES']; assert len(slides) == 8, 'need exactly 8 clues'
    body = cover() + ''.join(clue_slide(i, s, h, c) for i, (s, h, c) in enumerate(slides)) + final()
    open(sys.argv[2], 'w').write('<!DOCTYPE html><html><head><meta charset="utf-8">' + CSS + '</head><body>' + DEFS + body + '</body></html>')
