# Spiritomb — generic-object art only. Palette: NAVY RED YEL MINT2 WHITE (injected by build.py)
SLIDES = [
# 1 balance scale
(f'''<rect x="0" y="690" width="900" height="130" fill="{MINT2}"/>
 <g fill="{NAVY}"><rect x="430" y="200" width="40" height="470" rx="12"/><rect x="330" y="650" width="240" height="50" rx="20"/>
 <rect x="170" y="230" width="560" height="30" rx="14" transform="rotate(-8 450 245)"/><circle cx="450" cy="215" r="34"/></g>
 <g stroke="{NAVY}" stroke-width="7"><path d="M200 290 L130 470 M200 290 L270 470"/><path d="M700 220 L630 400 M700 220 L770 400"/></g>
 <path d="M110 470 H290 C280 530 120 530 110 470Z" fill="{NAVY}"/><path d="M610 400 H790 C780 460 620 460 610 400Z" fill="{NAVY}"/>
 <rect x="140" y="380" width="120" height="90" rx="16" fill="{RED}"/><text x="200" y="445" text-anchor="middle" font-family="Lilita" font-size="56" fill="#fff">108</text>
 <text x="700" y="380" text-anchor="middle" font-family="Lilita" font-size="70" fill="{NAVY}">kg</text>
 {SPARK(780,150,.6,YEL)}''',
 'In my home region\'s dex I\'m <em>number 108</em>, and I weigh about 108 kg.'),
# 2 wisps over hills at night
(f'''<rect width="900" height="820" fill="{NAVY}" opacity=".12"/>
 <path d="M0 640 C150 560 300 600 450 560 C620 520 760 580 900 540 V820 H0Z" fill="{NAVY}"/>
 <path d="M0 720 C200 680 400 720 600 690 C750 670 820 700 900 690 V820 H0Z" fill="#22305e"/>
 <circle cx="720" cy="170" r="70" fill="{YEL}"/><circle cx="745" cy="150" r="62" fill="#dff3c4"/>
 {''.join(f'<path transform="translate({x} {y})" d="M0 -46 C26 -10 30 10 18 26 C8 38 -8 38 -18 26 C-30 10 -26 -10 0 -46Z" fill="{c}"/><circle cx="{x}" cy="{y+12}" r="9" fill="#fff"/>' for x,y,c in [(170,330,RED),(330,250,YEL),(470,380,RED),(600,300,YEL),(260,470,YEL),(760,420,RED)])}''',
 'Long ago in an old region, trainers tracked <em>wandering wisps</em> across the land to reach me.'),
# 3 underground tunnel + speech bubbles
(f'''<rect x="0" y="0" width="900" height="250" fill="{MINT2}"/>
 <path d="M0 250 H900 V820 H0Z" fill="#c8a978" opacity=".55"/>
 <path d="M60 760 V560 C60 420 840 420 840 560 V760Z" fill="{NAVY}"/>
 <g fill="#fff">{''.join(f'<rect x="{x}" y="{y}" width="150" height="90" rx="26"/><path d="M{x+30} {y+86} l-10 40 l46 -40z"/>' for x,y in [(110,300),(380,240),(640,310)])}</g>
 <g fill="{NAVY}">{''.join(f'<circle cx="{x+45+k*30}" cy="{y+45}" r="9"/>' for x,y in [(110,300),(380,240),(640,310)] for k in range(3))}</g>
 <rect x="330" y="600" width="240" height="110" rx="24" fill="{YEL}"/><text x="450" y="682" text-anchor="middle" font-family="Lilita" font-size="80" fill="{NAVY}">×32</text>''',
 'To make me appear, you had to chat with players <em>32 times underground</em>.'),
# 4 small stone tower on a path with sign
(f'''<rect x="0" y="560" width="900" height="260" fill="{MINT2}"/>
 <path d="M380 820 C420 700 470 640 470 560 L560 560 C560 660 620 720 700 820Z" fill="#c8a978"/>
 <g fill="{NAVY}"><rect x="360" y="380" width="180" height="200" rx="10"/><path d="M320 390 L450 280 L580 390Z"/><rect x="420" y="220" width="60" height="70" rx="8"/><path d="M400 230 L450 180 L500 230Z"/></g>
 <rect x="420" y="460" width="60" height="120" rx="30" fill="{YEL}"/>
 <g fill="{NAVY}"><rect x="130" y="470" width="18" height="160"/><rect x="70" y="420" width="140" height="80" rx="10"/></g>
 <text x="140" y="478" text-anchor="middle" font-family="Lilita" font-size="44" fill="#fff">209</text>
 <g fill="{NAVY}"><path d="M700 560 C700 470 760 430 800 470 C840 430 900 480 880 560Z"/><rect x="780" y="540" width="20" height="60"/></g>
 {SPARK(620,190,.7,RED)}''',
 'My keystone gets placed in a <em>little tower on Route 209</em>.'),
# 5 hourglass with 500
(f'''<rect x="0" y="680" width="900" height="140" fill="{MINT2}"/>
 <g fill="{NAVY}"><rect x="260" y="130" width="380" height="50" rx="18"/><rect x="260" y="640" width="380" height="50" rx="18"/>
 <rect x="290" y="170" width="24" height="480"/><rect x="586" y="170" width="24" height="480"/></g>
 <path d="M330 190 H570 C570 320 470 360 450 410 C430 360 330 320 330 190Z" fill="#fff" stroke="{NAVY}" stroke-width="10"/>
 <path d="M330 630 H570 C570 500 470 460 450 410 C430 460 330 500 330 630Z" fill="#fff" stroke="{NAVY}" stroke-width="10"/>
 <path d="M370 250 H530 C510 320 470 340 450 400 C430 340 390 320 370 250Z" fill="{YEL}"/><path d="M360 625 C390 560 510 560 540 625Z" fill="{YEL}"/>
 <rect x="640" y="300" width="200" height="110" rx="24" fill="{RED}"/><text x="740" y="382" text-anchor="middle" font-family="Lilita" font-size="80" fill="#fff">500</text>''',
 'I was sealed away as <em>punishment for misdeeds</em> 500 years ago.'),
# 6 padlock with chains
(f'''<rect x="0" y="680" width="900" height="140" fill="{MINT2}"/>
 <g fill="none" stroke="{NAVY}" stroke-width="22">{''.join(f'<rect x="{x}" y="{y}" width="90" height="54" rx="27" transform="rotate({r} {x+45} {y+27})"/>' for x,y,r in [(40,260,20),(130,300,20),(220,340,20),(600,340,-20),(690,300,-20),(780,260,-20)])}</g>
 <path d="M370 360 V280 C370 180 530 180 530 280 V360" fill="none" stroke="{NAVY}" stroke-width="44"/>
 <rect x="310" y="350" width="280" height="250" rx="40" fill="{RED}"/><circle cx="450" cy="450" r="34" fill="{NAVY}"/><rect x="436" y="460" width="28" height="80" rx="10" fill="{NAVY}"/>''',
 'My official category? <em>The Forbidden Pokémon.</em>'),
# 7 cracked stone
(f'''<rect x="0" y="640" width="900" height="180" fill="{MINT2}"/>
 <path d="M220 660 L260 260 C270 200 330 170 400 180 L560 190 C630 196 670 240 670 300 L700 660Z" fill="{NAVY}"/>
 <path d="M440 190 L470 300 L420 380 L490 470 L450 560 L480 660" fill="none" stroke="{YEL}" stroke-width="22" stroke-linejoin="round"/>
 {SPARK(150,220,.8,YEL)}{SPARK(770,300,1.0,RED)}{SPARK(720,140,.5,YEL)}''',
 'I\'m <em>bound to a fissure</em> in an odd keystone.'),
# 8 night graveyard of tiny lights
(f'''<rect width="900" height="820" fill="{NAVY}" opacity=".9"/>
 <circle cx="700" cy="170" r="80" fill="{YEL}"/><circle cx="735" cy="145" r="72" fill="#1d2a52"/>
 <g fill="#3a4a7a"><path d="M120 700 V560 C120 500 220 500 220 560 V700Z"/><path d="M640 700 V590 C640 540 720 540 720 590 V700Z"/><path d="M360 700 V600 C360 560 420 560 420 600 V700Z"/></g>
 <rect x="0" y="690" width="900" height="130" fill="#22305e"/>
 {''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{YEL if k%4 else RED}"/>' for k,(x,y,r) in enumerate(__import__('random').Random(7).choices([(a,b,c) for a in range(40,880,23) for b in range(140,600,19) for c in (5,8,11)],k=40)))}''',
 'A Ghost/Dark Pokémon <em>formed from 108 spirits</em>.'),
]
