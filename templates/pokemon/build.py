# "Guess That Pokémon" — "Field Scanner" slide builder.
# usage: python3 build.py spec.py out.html
#   spec.py defines SLIDES = [(art_svg_inner, clue_html), ...]  (exactly 8, hardest first)
#   art is drawn in a 960x820 viewBox, palette below only. No Pokémon, no official designs.
import sys, os, runpy
HERE = os.path.dirname(os.path.abspath(__file__))
F = 'file://' + os.path.join(HERE, 'fonts')
NAVY, RED, YEL, MINT, MINT2, WHITE = '#101a3a', '#ef3e36', '#ffcb05', '#dff3c4', '#a9d18e', '#ffffff'
NUMS = ["01 · HARDEST", "02", "03", "04", "05", "06", "07", "08 · EASIEST"]
RANKS = ["CHAMPION", "ELITE FOUR", "GYM LEADER", "ACE TRAINER", "BADGE HUNTER", "ROOKIE", "YOUNGSTER", "NO STARTER YET"]
SWIPE = ["KEEP SWIPING →"] * 6 + ["LAST CLUE NEXT →", "THE REVEAL →"]

CSS = '''<style>
@font-face{font-family:Lilita;src:url(%(F)s/lilita-one-latin-400-normal.woff2)}
@font-face{font-family:Rubik;font-weight:500;src:url(%(F)s/rubik-latin-500-normal.woff2)}
@font-face{font-family:Rubik;font-weight:700;src:url(%(F)s/rubik-latin-700-normal.woff2)}
@font-face{font-family:Rubik;font-weight:800;src:url(%(F)s/rubik-latin-800-normal.woff2)}
*{box-sizing:border-box;margin:0;padding:0}
body{background:#000}
.slide{width:1080px;height:1920px;position:relative;overflow:hidden;background:#101a3a;color:#fff;font-family:Rubik,sans-serif}
.grid{position:absolute;inset:0;background-image:linear-gradient(#1b2a55 2px,transparent 2px),linear-gradient(90deg,#1b2a55 2px,transparent 2px);background-size:60px 60px;opacity:.55}
.glow{position:absolute;inset:0;background:radial-gradient(ellipse 70%% 40%% at 50%% 34%%,rgba(255,203,5,.16),transparent 70%%)}
.pill{position:absolute;top:96px;left:60px;background:#ffcb05;color:#101a3a;font-family:Lilita;font-size:52px;padding:10px 34px 14px;border-radius:999px;transform:rotate(-3deg);box-shadow:0 8px 0 #c79c00}
.brand{position:absolute;top:118px;right:60px;font-family:Lilita;font-size:38px;letter-spacing:1px;color:#fff;opacity:.92}
.brand b{color:#ffcb05;font-weight:400}
.screen{position:absolute;left:60px;top:230px;width:960px;height:880px;border-radius:44px;background:#22305e;padding:30px;box-shadow:0 14px 0 #0a1128}
.screen .in{position:relative;width:100%%;height:100%%;border-radius:26px;background:#dff3c4;overflow:hidden}
.screen .in:after{content:"";position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(16,26,58,.05) 0 3px,transparent 3px 7px);pointer-events:none}
.screen svg{position:absolute;inset:0;width:100%%;height:100%%}
.led{position:absolute;top:10px;left:34px;width:12px;height:12px;border-radius:50%%;background:#ef3e36;box-shadow:22px 0 0 #ffcb05,44px 0 0 #a9d18e}
.prog{position:absolute;left:60px;right:60px;top:1150px;display:flex;gap:14px}
.prog i{flex:1;height:16px;border-radius:8px;background:#22305e}
.prog i.on{background:#ffcb05}.prog i.now{background:#ef3e36}
.num{position:absolute;left:70px;top:1206px;font-family:Lilita;font-size:44px;letter-spacing:2px;color:#ffcb05}
.clue{position:absolute;left:70px;right:70px;top:1276px;font-family:Rubik;font-weight:800;font-size:68px;line-height:1.16;text-transform:uppercase;letter-spacing:.2px}
.clue em{font-style:normal;color:#101a3a;background:#ffcb05;padding:0 12px;border-radius:12px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.foot{position:absolute;left:70px;right:70px;top:1748px;display:flex;justify-content:space-between;font-family:Lilita;font-size:38px;letter-spacing:1px}
.foot .sw{opacity:.75}.foot span{color:#ffcb05}
</style>''' % {'F': F}

def frame(inner, top=''):
    return f'<section class="slide"><div class="grid"></div><div class="glow"></div>{top}{inner}</section>\n'

def clue_slide(i, art, clue):
    prog = ''.join('<i class="%s"></i>' % ('now' if k == i else 'on' if k < i else '') for k in range(8))
    return frame(f'''
  <div class="pill">CLUE {i+1}/8</div><div class="brand">GUESS THAT <b>POKÉMON</b></div>
  <div class="screen"><div class="led"></div><div class="in"><svg viewBox="0 0 900 820">{art}</svg></div></div>
  <div class="prog">{prog}</div>
  <div class="num">{NUMS[i]}</div>
  <div class="clue">{clue}</div>
  <div class="foot"><div class="sw">{SWIPE[i]}</div><div>GOT IT HERE? <span>{RANKS[i]}</span></div></div>''')

RADAR = f'''<g fill="none" stroke="{MINT2}" stroke-width="6"><circle cx="450" cy="410" r="120"/><circle cx="450" cy="410" r="230"/><circle cx="450" cy="410" r="340"/></g>
  <path d="M450 410 L450 40 A370 370 0 0 1 770 225 Z" fill="{MINT2}" opacity=".45"/>
  <g stroke="{MINT2}" stroke-width="4"><path d="M450 0 V820 M0 410 H900"/></g>'''
SPARK = lambda x, y, s, c: f'<path transform="translate({x} {y}) scale({s})" d="M0 -40 C6 -8 8 -6 40 0 C8 6 6 8 0 40 C-6 8 -8 6 -40 0 C-8 -6 -6 -8 0 -40Z" fill="{c}"/>'

def cover():
    q = f'''{RADAR}
  <text x="450" y="560" text-anchor="middle" font-family="Lilita" font-size="440" fill="{NAVY}">?</text>
  {SPARK(200,200,1.2,YEL)}{SPARK(720,170,.8,RED)}{SPARK(730,600,1.0,YEL)}{SPARK(170,640,.6,RED)}
  <g fill="{NAVY}"><path d="M0 820 L0 760 L30 700 L50 760 L80 680 L110 760 L140 720 L160 770 L900 770 L900 820Z"/><path d="M900 820 L900 750 L870 690 L850 760 L820 700 L790 770Z"/></g>'''
    return frame(f'''
  <div style="position:absolute;top:92px;left:0;right:0;text-align:center"><span style="display:inline-block;background:#fff;color:{NAVY};font-family:Lilita;font-size:36px;padding:8px 30px 12px;border-radius:999px">TRAINER QUIZ</span></div>
  <div style="position:absolute;top:180px;left:0;right:0;text-align:center;font-family:Lilita;line-height:.9">
    <div style="font-size:150px;color:#fff">GUESS THAT</div>
    <div style="font-size:200px;color:{YEL};text-shadow:0 12px 0 {RED},0 22px 30px rgba(0,0,0,.4)">POKÉMON</div></div>
  <div class="screen" style="top:620px;height:820px;left:90px;width:900px"><div class="led"></div><div class="in"><svg viewBox="0 0 840 760" preserveAspectRatio="xMidYMid slice">{q}</svg></div></div>
  <div style="position:absolute;top:1490px;left:0;right:0;text-align:center"><span style="display:inline-block;background:{RED};color:#fff;font-family:Lilita;font-size:58px;padding:12px 44px 16px;border-radius:999px;transform:rotate(-2deg);box-shadow:0 8px 0 #a8221c">8 clues · hardest first</span></div>
  <div style="position:absolute;top:1640px;left:0;right:0;text-align:center;font-family:Rubik;font-weight:800;font-size:52px">only REAL trainers get it on clue 1</div>
  <div style="position:absolute;top:1760px;left:0;right:0;text-align:center;font-family:Lilita;font-size:40px;color:{YEL}">swipe →</div>''')

def final():
    art = f'''{RADAR}<circle cx="450" cy="410" r="250" fill="{NAVY}"/>
  <text x="450" y="560" text-anchor="middle" font-family="Lilita" font-size="420" fill="{RED}">?</text>
  {SPARK(160,160,1.1,RED)}{SPARK(760,660,1.0,NAVY)}{SPARK(780,150,.7,NAVY)}'''
    return frame(f'''
  <div style="position:absolute;top:100px;left:0;right:0;text-align:center;font-family:Lilita;font-size:44px;letter-spacing:4px;color:{YEL}">THE REVEAL</div>
  <div class="screen" style="top:200px;height:860px"><div class="led"></div><div class="in"><svg viewBox="0 0 900 800">{art}</svg></div></div>
  <div style="position:absolute;top:1130px;left:0;right:0;text-align:center;font-family:Lilita;font-size:128px;line-height:.95">WHO'S THAT<br><span style="color:{YEL}">POKÉMON?</span></div>
  <div style="position:absolute;top:1420px;left:0;right:0;text-align:center">
    <div style="display:inline-block;background:#fff;color:{NAVY};font-family:Rubik;font-weight:800;font-size:52px;padding:16px 40px;border-radius:20px;text-transform:uppercase">Drop your guess below</div>
    <div style="margin-top:34px;font-family:Rubik;font-weight:500;font-size:42px">and tell us which clue gave it away</div></div>
  <div style="position:absolute;top:1740px;left:0;right:0;text-align:center;font-family:Lilita;font-size:40px;letter-spacing:3px;color:{RED}">ANSWER PINNED LATER</div>''')

if __name__ == '__main__':
    spec = runpy.run_path(sys.argv[1], init_globals=dict(NAVY=NAVY, RED=RED, YEL=YEL, MINT=MINT, MINT2=MINT2, WHITE=WHITE, SPARK=SPARK))
    slides = spec['SLIDES']; assert len(slides) == 8, 'need exactly 8 clues'
    body = cover() + ''.join(clue_slide(i, a, c) for i, (a, c) in enumerate(slides)) + final()
    open(sys.argv[2], 'w').write('<!DOCTYPE html><html><head><meta charset="utf-8">' + CSS + '</head><body>' + body + '</body></html>')
