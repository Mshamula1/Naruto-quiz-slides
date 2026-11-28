# Spiritomb — Poké Pop v2, 6 hard clues. (scene clipped to disc, hero pops out). Generic objects only.
import random
O = 'stroke="#1d2c5e" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"'
o = 'stroke="#1d2c5e" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
HL = 'fill="#fff" opacity=".55"'

def wisp(x, y, s=1.0, rot=0):
    return f'''<g transform="translate({x} {y}) rotate({rot}) scale({s})">
  <circle r="120" fill="url(#gGlowC)" opacity=".8"/>
  <path d="M0 -110 C30 -60 70 -30 62 20 C56 62 26 84 0 84 C-26 84 -56 62 -62 20 C-68 -20 -30 -40 -18 -78 C-10 -50 0 -40 0 -110Z" fill="#7fe8ff" {o}/>
  <path d="M0 -50 C18 -20 38 0 34 30 C30 54 16 64 0 64 C-16 64 -30 54 -34 30 C-38 6 -14 -6 0 -50Z" fill="#e8fdff"/>
  <ellipse cx="-24" cy="10" rx="9" ry="20" fill="#fff" opacity=".8"/></g>'''

def orb(x, y, r, c):
    g = {'p': ('url(#gGlowP)', '#e0b3ff'), 'c': ('url(#gGlowC)', '#b8f6ff'), 'y': ('url(#gGlowY)', '#fff2a6')}[c]
    return f'<circle cx="{x}" cy="{y}" r="{r*3}" fill="{g[0]}" opacity=".85"/><circle cx="{x}" cy="{y}" r="{r}" fill="{g[1]}" {o}/><circle cx="{x-r*.35}" cy="{y-r*.35}" r="{r*.3}" fill="#fff"/>'

def stars(n, seed, y0=80, y1=520):
    R = random.Random(seed)
    return ''.join(f'<circle cx="{R.randint(90,910)}" cy="{R.randint(y0,y1)}" r="{R.choice([2,3,4])}" fill="#fff" opacity="{R.choice([.6,.8,1])}"/>' for _ in range(n))

def bubble(x, y, c):
    return f'''<g transform="translate({x} {y})"><path d="M-110 -70 H110 C140 -70 150 -55 150 -30 V30 C150 55 140 70 110 70 H-40 L-80 120 L-70 70 H-110 C-140 70 -150 55 -150 30 V-30 C-150 -55 -140 -70 -110 -70Z" fill="#fff" {O}/>
  <circle cx="-60" cy="0" r="20" fill="{c}" {o}/><circle cx="0" cy="0" r="20" fill="{c}" {o}/><circle cx="60" cy="0" r="20" fill="{c}" {o}/></g>'''

SLIDES = [
# 1 ---- golden balance scale -------------------------------------------------
('''<rect width="1000" height="1000" fill="#fff1c9"/>
 <g fill="#ffe39a">''' + ''.join(f'<rect x="{x}" y="80" width="70" height="560" rx="10" opacity=".55"/>' for x in range(110, 900, 140)) + '''</g>
 <rect y="660" width="1000" height="340" fill="#7cc4ff"/>
 <g fill="#ffffff" opacity=".85">''' + ''.join(f'<path d="M{x} 660 L{x+80} 660 L{x+40+ (x-500)*.25} 1000 L{x-40+(x-500)*.25} 1000Z"/>' for x in range(20, 1000, 160)) + '''</g>
 <path d="M0 660 H1000" stroke="#1d2c5e" stroke-width="8"/>''',
 f'''<ellipse cx="500" cy="840" rx="230" ry="34" fill="#1d2c5e" opacity=".25"/>
 <path d="M330 830 C330 790 380 770 500 770 C620 770 670 790 670 830 Z" fill="url(#gGold)" {O}/>
 <rect x="470" y="300" width="60" height="480" rx="20" fill="url(#gGoldS)" {O}/>
 <g transform="rotate(-9 500 300)"><rect x="170" y="282" width="660" height="40" rx="20" fill="url(#gGoldS)" {O}/>
  <path d="M220 320 L140 560 M220 320 L300 560" stroke="#1d2c5e" stroke-width="6"/><path d="M780 320 L700 560 M780 320 L860 560" stroke="#1d2c5e" stroke-width="6"/></g>
 <circle cx="500" cy="290" r="46" fill="url(#gGold)" {O}/><circle cx="486" cy="276" r="14" {HL}/>
 <path d="M110 600 H330 C320 670 120 670 110 600Z" fill="url(#gGold)" {O}/>
 <path d="M640 512 H860 C850 582 650 582 640 512Z" fill="url(#gGold)" {O}/>
 <g><path d="M145 600 L160 470 H290 L305 600Z" fill="url(#gRed)" {O}/><rect x="190" y="448" width="70" height="30" rx="10" fill="url(#gRed)" {O}/>
  <text x="225" y="572" text-anchor="middle" font-family="Lilita" font-size="70" fill="#fff" stroke="#1d2c5e" stroke-width="6" paint-order="stroke">108</text>
  <path d="M168 490 L178 590" stroke="#fff" stroke-width="10" opacity=".5" stroke-linecap="round"/></g>
 <g><path d="M680 512 C680 440 820 440 820 512Z" fill="url(#gStone)" {O}/><text x="750" y="500" text-anchor="middle" font-family="Lilita" font-size="56" fill="#fff" stroke="#1d2c5e" stroke-width="6" paint-order="stroke">kg</text></g>
 {STAR(860, 260, .9, YEL)}{STAR(150, 300, .6)}{STAR(620, 180, .5, YEL)}''',
 'In my home region\'s dex I\'m <em>number 108</em> — and I weigh about 108&nbsp;kg.'),

# 2 ---- glowing wisps over a night forest ---------------------------------------
('''<rect width="1000" height="1000" fill="url(#gSkyNight)"/>''' + stars(60, 3) + '''
 <circle cx="760" cy="230" r="120" fill="url(#gGlowW)" opacity=".6"/><circle cx="760" cy="230" r="62" fill="#fff8d6" stroke="#1d2c5e" stroke-width="6"/><circle cx="740" cy="215" r="12" fill="#f1e2a8"/><circle cx="780" cy="250" r="8" fill="#f1e2a8"/>
 <g fill="#2a1f6e" stroke="#1d2c5e" stroke-width="6">''' + ''.join(f'<path d="M{x} 760 L{x+50} {h} L{x+100} 760Z"/>' for x, h in [(40, 520), (130, 470), (230, 560), (650, 540), (740, 470), (840, 520)]) + '''</g>
 <path d="M0 720 C200 680 350 740 500 710 C680 680 820 730 1000 700 V1000 H0Z" fill="#1c1450" stroke="#1d2c5e" stroke-width="6"/>
 <ellipse cx="500" cy="760" rx="480" ry="60" fill="#b9a6ff" opacity=".25" filter="url(#blur)"/>''',
 wisp(330, 470, 1.1, -8) + wisp(560, 360, .85, 6) + wisp(720, 560, .7, 10) + wisp(470, 650, .6) + wisp(210, 680, .5, -10) + STAR(860, 380, .5) + STAR(150, 360, .4, YEL),
 'Long ago, trainers chased <em>wandering wisps</em> across an old region to reach me.'),

# 3 ---- underground cross-section with chat bubbles -------------------------------
('''<rect width="1000" height="1000" fill="url(#gSand)"/>
 <rect width="1000" height="250" fill="url(#gSkyDay)"/>
 <path d="M0 240 C200 220 400 260 600 235 C780 215 900 245 1000 235 V300 H0Z" fill="url(#gGrass)" stroke="#1d2c5e" stroke-width="7"/>
 <path d="M0 520 C250 490 500 540 1000 500" stroke="#c98a45" stroke-width="16" fill="none" opacity=".6"/>
 <g fill="url(#gStone)" stroke="#1d2c5e" stroke-width="5">''' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.7}"/>' for x, y, r in [(150, 380, 30), (820, 420, 38), (260, 900, 34), (900, 860, 26), (120, 640, 22)]) + '''</g>
 <path d="M120 1000 V720 C120 560 880 560 880 720 V1000Z" fill="#5a3a24" stroke="#1d2c5e" stroke-width="8"/>
 <path d="M190 1000 V740 C190 620 810 620 810 740 V1000Z" fill="#3a2414"/>
 <circle cx="300" cy="760" r="90" fill="url(#gGlowY)"/><circle cx="700" cy="760" r="90" fill="url(#gGlowY)"/>
 <g stroke="#1d2c5e" stroke-width="5"><rect x="285" y="735" width="30" height="46" rx="8" fill="#ffd84a"/><rect x="685" y="735" width="30" height="46" rx="8" fill="#ffd84a"/></g>''',
 bubble(250, 400, RED) + bubble(520, 300, BLUE) + bubble(770, 420, '#3fbf55') +
 f'''<g transform="translate(500 820) rotate(-6)"><path d="M-170 -80 H170 C195 -80 205 -65 205 -40 V40 C205 65 195 80 170 80 H-170 C-195 80 -205 65 -205 40 V-40 C-205 -65 -195 -80 -170 -80Z" fill="url(#gGold)" {O}/>
 <text x="0" y="40" text-anchor="middle" font-family="Lilita" font-size="130" fill="#e3350d" stroke="#1d2c5e" stroke-width="8" paint-order="stroke">×32</text></g>{STAR(880, 250, .6)}''',
 'To make me show up, you had to chat with players <em>32 times underground</em>.'),

# 4 ---- little stone tower on a route ---------------------------------------
('''<rect width="1000" height="1000" fill="url(#gSkyDay)"/>
 <g fill="#fff" stroke="#1d2c5e" stroke-width="6"><path d="M130 260 C130 220 190 210 210 235 C230 190 310 200 310 250 C350 250 360 300 320 305 L140 305 C100 305 100 262 130 260Z"/><path d="M680 190 C680 160 730 150 745 170 C765 135 830 145 825 185 C860 185 865 225 832 228 L688 228 C655 228 656 192 680 190Z"/></g>
 <path d="M0 640 C150 560 300 600 420 570 C600 530 760 600 1000 560 V1000 H0Z" fill="url(#gGrass)" stroke="#1d2c5e" stroke-width="7"/>
 <path d="M0 760 C250 720 400 790 600 750 C800 715 900 760 1000 740 V1000 H0Z" fill="url(#gGrassD)" stroke="#1d2c5e" stroke-width="7"/>
 <path d="M420 1000 C460 860 520 760 500 660 L580 660 C610 760 640 880 760 1000Z" fill="url(#gSand)" stroke="#1d2c5e" stroke-width="7"/>''',
 f'''<ellipse cx="540" cy="690" rx="190" ry="26" fill="#1d2c5e" opacity=".25"/>
 <rect x="410" y="420" width="260" height="270" rx="16" fill="url(#gStone)" {O}/>
 <g stroke="#535c75" stroke-width="5"><path d="M410 500 H670 M410 580 H670 M500 420 V500 M580 500 V580 M480 580 V690 M610 580 V690"/></g>
 <path d="M360 440 L540 300 L720 440Z" fill="url(#gRed)" {O}/><path d="M400 430 L540 322" stroke="#fff" stroke-width="10" opacity=".45" stroke-linecap="round"/>
 <rect x="500" y="230" width="80" height="90" rx="12" fill="url(#gStone)" {O}/><path d="M480 245 L540 190 L600 245Z" fill="url(#gRed)" {O}/>
 <circle cx="540" cy="610" r="110" fill="url(#gGlowP)" opacity=".8"/>
 <path d="M495 690 V600 C495 545 585 545 585 600 V690Z" fill="#7b2cbf" {O}/><path d="M515 690 V610 C515 580 565 580 565 610 V690Z" fill="#d9a7ff"/>
 <g><rect x="196" y="560" width="22" height="200" fill="url(#gWood)" {o}/><rect x="110" y="490" width="200" height="100" rx="16" fill="url(#gWood)" {O}/>
  <text x="210" y="565" text-anchor="middle" font-family="Lilita" font-size="66" fill="#fff" stroke="#1d2c5e" stroke-width="6" paint-order="stroke">209</text></g>
 {STAR(780, 330, .8, YEL)}{STAR(840, 520, .45)}''',
 'My keystone goes inside a <em>little tower on Route 209</em>.'),

# 5 ---- golden hourglass -------------------------------------------------
('''<rect width="1000" height="1000" fill="url(#gSkyDusk)"/>
 <circle cx="500" cy="700" r="230" fill="#ffd84a" stroke="#1d2c5e" stroke-width="7"/><circle cx="500" cy="700" r="320" fill="url(#gGlowY)" opacity=".7"/>
 <path d="M0 760 C200 730 350 780 500 760 C700 735 850 775 1000 755 V1000 H0Z" fill="#6b2f8f" stroke="#1d2c5e" stroke-width="7"/>
 <path d="M0 850 C300 820 600 870 1000 840 V1000 H0Z" fill="#4a1f6e"/>''',
 f'''<ellipse cx="460" cy="850" rx="210" ry="28" fill="#1d2c5e" opacity=".3"/>
 <path d="M330 300 H590 C590 430 500 460 460 540 C420 460 330 430 330 300Z" fill="url(#gGlass)" {O}/>
 <path d="M330 790 H590 C590 660 500 620 460 540 C420 620 330 660 330 790Z" fill="url(#gGlass)" {O}/>
 <path d="M370 360 H550 C540 430 490 455 460 520 C430 455 380 430 370 360Z" fill="url(#gSand)" stroke="#1d2c5e" stroke-width="4"/>
 <path d="M455 525 L455 760 L465 760 L465 525Z" fill="#f4b94e"/>
 <path d="M350 785 C370 700 550 700 570 785Z" fill="url(#gSand)" stroke="#1d2c5e" stroke-width="4"/>
 <rect x="270" y="250" width="380" height="60" rx="22" fill="url(#gGold)" {O}/><rect x="270" y="780" width="380" height="60" rx="22" fill="url(#gGold)" {O}/>
 <rect x="296" y="300" width="26" height="490" rx="10" fill="url(#gGoldS)" {o}/><rect x="598" y="300" width="26" height="490" rx="10" fill="url(#gGoldS)" {o}/>
 <path d="M355 330 C360 400 390 430 420 470" stroke="#fff" stroke-width="12" fill="none" opacity=".75" stroke-linecap="round"/>
 <g transform="translate(760 430) rotate(8)"><path d="M-130 -70 H130 L100 0 L130 70 H-130 L-100 0Z" fill="url(#gRed)" {O}/>
 <text x="0" y="28" text-anchor="middle" font-family="Lilita" font-size="86" fill="#fff" stroke="#1d2c5e" stroke-width="7" paint-order="stroke">500</text></g>
 {STAR(200, 300, .8, YEL)}{STAR(760, 640, .55)}''',
 'I was sealed away as <em>punishment for misdeeds</em> 500 years ago.'),

# 6 ---- golden padlock and chains ------------------------------------------
('''<rect width="1000" height="1000" fill="#4a2a8a"/>
 <g fill="#5b37a3" stroke="#1d2c5e" stroke-width="6">''' + ''.join(f'<rect x="{x + (60 if r % 2 else 0)}" y="{80 + r*110}" width="112" height="96" rx="12"/>' for r in range(9) for x in range(-60, 1000, 124)) + '''</g>
 <circle cx="500" cy="520" r="360" fill="url(#gGlowP)" opacity=".7"/>''',
 ''.join(f'<rect x="{x}" y="{y}" width="120" height="64" rx="32" transform="rotate({r} {x+60} {y+32})" fill="none" stroke="#1d2c5e" stroke-width="30"/><rect x="{x}" y="{y}" width="120" height="64" rx="32" transform="rotate({r} {x+60} {y+32})" fill="none" stroke="url(#gStone)" stroke-width="16"/>'
         for x, y, r in [(40, 330, 22), (150, 380, 22), (260, 430, 22), (620, 430, -22), (730, 380, -22), (840, 330, -22)]) +
 f'''<path d="M400 470 V360 C400 220 600 220 600 360 V470" fill="none" stroke="#1d2c5e" stroke-width="72" stroke-linecap="round"/>
 <path d="M400 470 V360 C400 220 600 220 600 360 V470" fill="none" stroke="url(#gStone)" stroke-width="50" stroke-linecap="round"/>
 <path d="M412 360 C412 270 470 240 500 240" fill="none" stroke="#fff" stroke-width="10" opacity=".6" stroke-linecap="round"/>
 <rect x="300" y="450" width="400" height="360" rx="60" fill="url(#gGold)" {O}/>
 <rect x="330" y="480" width="40" height="300" rx="20" fill="#fff" opacity=".45"/>
 <circle cx="500" cy="590" r="50" fill="#1d2c5e"/><path d="M478 610 L470 720 H530 L522 610Z" fill="#1d2c5e"/>
 {STAR(250, 250, .8, YEL)}{STAR(770, 230, .6)}{STAR(760, 760, .7, YEL)}''',
 'My official category? <em>"The Forbidden Pokémon."</em>'),

# 7 ---- cracked keystone glowing ------------------------------------------
('''<rect width="1000" height="1000" fill="#2b1d5c"/>
 <path d="M0 0 H1000 V260 C850 200 700 300 520 230 C340 160 200 280 0 220Z" fill="#1c1240" stroke="#1d2c5e" stroke-width="6"/>
 <g fill="#3d2a7a" stroke="#1d2c5e" stroke-width="6"><path d="M0 1000 V640 L120 560 L220 660 L300 600 L300 1000Z"/><path d="M1000 1000 V620 L880 540 L780 640 L700 600 L700 1000Z"/></g>
 <path d="M0 800 C300 770 700 810 1000 790 V1000 H0Z" fill="#46307f" stroke="#1d2c5e" stroke-width="7"/>
 <circle cx="500" cy="520" r="380" fill="url(#gGlowP)" opacity=".75"/>''',
 f'''<ellipse cx="500" cy="840" rx="250" ry="32" fill="#120a30" opacity=".5"/>
 <path d="M300 830 L330 330 C335 270 380 240 440 240 L570 240 C630 240 670 275 675 335 L710 830Z" fill="url(#gStone)" {O}/>
 <path d="M345 340 C350 300 380 275 430 275" stroke="#fff" stroke-width="14" fill="none" opacity=".55" stroke-linecap="round"/>
 <g fill="#6d7690" opacity=".6"><ellipse cx="400" cy="660" rx="30" ry="18"/><ellipse cx="620" cy="440" rx="24" ry="14"/><ellipse cx="610" cy="720" rx="20" ry="12"/></g>
 <path d="M505 240 L540 380 L470 480 L560 590 L500 700 L530 830" fill="none" stroke="#c77dff" stroke-width="44" stroke-linejoin="round" opacity=".6" filter="url(#blur)"/>
 <path d="M505 240 L540 380 L470 480 L560 590 L500 700 L530 830" fill="none" stroke="#1d2c5e" stroke-width="26" stroke-linejoin="round"/>
 <path d="M505 240 L540 380 L470 480 L560 590 L500 700 L530 830" fill="none" stroke="#f3dcff" stroke-width="12" stroke-linejoin="round"/>
 <g fill="url(#gStoneD)" {o}><path d="M230 840 L260 800 L300 830 L280 860Z"/><path d="M740 850 L770 815 L800 845 L770 870Z"/></g>
 {STAR(240, 330, .7, YEL)}{STAR(780, 420, .9, "#e9c8ff")}{STAR(760, 250, .45)}''',
 'I\'m <em>bound to a fissure</em> in an odd keystone.'),

# 8 ---- 108 spirit lights rising -------------------------------------------
('''<rect width="1000" height="1000" fill="url(#gSkyNight)"/>''' + stars(50, 9, 80, 600) + '''
 <path d="M720 170 A90 90 0 1 0 820 300 A70 70 0 1 1 720 170Z" fill="#fff3b0" stroke="#1d2c5e" stroke-width="6"/>
 <g fill="#2a1f6e" stroke="#1d2c5e" stroke-width="6"><path d="M150 820 V700 C150 640 250 640 250 700 V820Z"/><path d="M740 820 V720 C740 670 820 670 820 720 V820Z"/></g>
 <path d="M0 800 C300 770 700 820 1000 790 V1000 H0Z" fill="#1c1450" stroke="#1d2c5e" stroke-width="7"/>''',
 ''.join(orb(x, y, r, c) for x, y, r, c in
         [(500, 760, 30, 'p'), (430, 660, 22, 'c'), (570, 640, 26, 'p'), (360, 540, 18, 'y'), (520, 540, 20, 'c'), (650, 520, 16, 'p'),
          (300, 430, 14, 'c'), (440, 430, 24, 'p'), (600, 400, 18, 'y'), (720, 420, 14, 'c'), (250, 320, 12, 'p'), (380, 300, 16, 'y'),
          (520, 290, 14, 'c'), (660, 280, 20, 'p'), (780, 320, 10, 'y'), (450, 190, 10, 'p'), (590, 180, 12, 'c'), (320, 200, 9, 'c')]) +
 f'''<path d="M420 860 L440 790 H560 L580 860Z" fill="url(#gStone)" {O}/><path d="M500 790 L510 820 L495 860" stroke="#e0b3ff" stroke-width="6" fill="none"/>''',
 'A Ghost/Dark Pokémon <em>formed from 108 spirits</em>.'),
]

SLIDES = SLIDES[:6]  # 6 hard clues; the easy ones (fissure, 108 spirits) dropped
