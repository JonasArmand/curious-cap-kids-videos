# Generates the HyperFrames project index.html for "Day and Night" from timing.json
import json, random, os
D = os.path.join(os.path.dirname(__file__), 'day_and_night')
T = json.load(open(D + '/timing.json'))
S, E, LINES, CP, TOTAL = T['starts'], T['ends'], T['lines'], T['cp'], T['total']
LEAD = S[0]
INK = '#1a1a2e'
tw = []  # gsap statements (absolute time on root timeline)


def g(s):
    tw.append(s)


# ---------- characters (feet at 0,0) ----------
def cap(i, x, y, sc=1.0, flip=1):
    return f'''<g id="{i}" transform="translate({x},{y}) scale({sc*flip},{sc})">
<g id="{i}-b"><line x1="0" y1="-190" x2="-42" y2="0" stroke="{INK}" stroke-width="13" stroke-linecap="round"/><line x1="0" y1="-190" x2="42" y2="0" stroke="{INK}" stroke-width="13" stroke-linecap="round"/>
<line x1="0" y1="-190" x2="0" y2="-320" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>
<line x1="0" y1="-300" x2="-72" y2="-232" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>
<g id="{i}-arm"><line x1="0" y1="-300" x2="74" y2="-232" stroke="{INK}" stroke-width="12" stroke-linecap="round"/></g>
<circle cx="0" cy="-378" r="58" fill="#fff" stroke="{INK}" stroke-width="8"/>
<path d="M-58,-404 A58 58 0 0 1 58,-404 Z" fill="#ffd21f" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>
<path d="M30,-410 L108,-398 L108,-384 L30,-390 Z" fill="#ffd21f" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>
<circle cx="-20" cy="-372" r="9" fill="{INK}"/><circle cx="22" cy="-372" r="9" fill="{INK}"/>
<ellipse id="{i}-m" cx="2" cy="-342" rx="16" ry="9" fill="#c0392b" stroke="{INK}" stroke-width="4"/></g></g>'''


def pip(i, x, y, sc=1.0, flip=1):
    return f'''<g id="{i}" transform="translate({x},{y}) scale({sc*flip},{sc})">
<g id="{i}-b"><line x1="-18" y1="-10" x2="-18" y2="22" stroke="#e67e22" stroke-width="8" stroke-linecap="round"/><line x1="18" y1="-10" x2="18" y2="22" stroke="#e67e22" stroke-width="8" stroke-linecap="round"/>
<path d="M-70,-70 L-130,-100 L-125,-50 Z" fill="#2f7fd1" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
<ellipse cx="0" cy="-65" rx="75" ry="60" fill="#4aa3ff" stroke="{INK}" stroke-width="7"/>
<ellipse cx="0" cy="-45" rx="46" ry="34" fill="#cfe8ff"/>
<g id="{i}-wing"><ellipse cx="-22" cy="-72" rx="40" ry="24" fill="#2f7fd1" stroke="{INK}" stroke-width="6" transform="rotate(-18 -22 -72)"/></g>
<circle cx="48" cy="-122" r="42" fill="#4aa3ff" stroke="{INK}" stroke-width="7"/>
<circle cx="60" cy="-132" r="13" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="63" cy="-132" r="6" fill="{INK}"/>
<g id="{i}-m"><path d="M84,-124 L128,-112 L84,-102 Z" fill="#ff9f1a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/></g></g></g>'''


# ---------- backgrounds ----------
def stars(n, seed, ymax=900):
    r = random.Random(seed); o = ''
    for k in range(n):
        o += f'<circle class="st" cx="{r.randint(20,1900)}" cy="{r.randint(20,ymax)}" r="{r.choice([2,3,3,4])}" fill="#fff" opacity="{r.choice([.5,.8,1])}"/>'
    return o


def bg_garden(p):
    return f'''<defs><linearGradient id="{p}sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a4fa0"/><stop offset=".45" stop-color="#ff8f5e"/><stop offset="1" stop-color="#ffd98a"/></linearGradient></defs>
<rect width="1920" height="1080" fill="url(#{p}sky)"/>
<g id="{p}sun"><circle cx="1400" cy="640" r="230" fill="#fff1b8" opacity=".35"/><circle cx="1400" cy="640" r="150" fill="#ffe066"/></g>
<path d="M0,760 C300,640 520,700 820,720 C1200,740 1500,640 1920,720 L1920,1080 L0,1080 Z" fill="#3d7a4a"/>
<rect y="860" width="1920" height="220" fill="#2f6b3d"/>
<ellipse cx="330" cy="260" rx="190" ry="48" fill="#ffffff" opacity=".35"/><ellipse cx="1560" cy="190" rx="150" ry="40" fill="#ffffff" opacity=".3"/>'''


def bg_space(p):
    return f'''<rect width="1920" height="1080" fill="#0a0e2e"/>{stars(90,3)}
<defs><radialGradient id="{p}sg"><stop offset="0" stop-color="#fff6c8"/><stop offset=".35" stop-color="#ffd44d"/><stop offset="1" stop-color="#ff9a1a" stop-opacity="0"/></radialGradient></defs>
<circle cx="60" cy="440" r="460" fill="url(#{p}sg)" opacity=".85"/><circle cx="60" cy="440" r="260" fill="#ffd44d"/>'''


def bg_room(p):
    return f'''<rect width="1920" height="1080" fill="#f4e4c4"/><rect y="0" width="1920" height="700" fill="#e9d3a6"/>
<rect x="120" y="140" width="360" height="280" rx="14" fill="#9fd3f5" stroke="#8a6d3b" stroke-width="14"/><line x1="300" y1="140" x2="300" y2="420" stroke="#8a6d3b" stroke-width="10"/><line x1="120" y1="280" x2="480" y2="280" stroke="#8a6d3b" stroke-width="10"/>
<rect y="760" width="1920" height="320" fill="#b07a45"/><rect y="740" width="1920" height="40" fill="#c9915a"/>'''


def bg_night(p):
    return f'''<defs><linearGradient id="{p}sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070b26"/><stop offset="1" stop-color="#2b2f7a"/></linearGradient></defs>
<rect width="1920" height="1080" fill="url(#{p}sky)"/>{stars(110,9,700)}
<g id="{p}moon"><circle cx="1450" cy="260" r="120" fill="#fff6d6"/><circle cx="1500" cy="235" r="105" fill="#14194a"/></g>
<path d="M0,800 C400,720 700,780 1000,760 C1400,740 1700,780 1920,740 L1920,1080 L0,1080 Z" fill="#17214f"/><rect y="880" width="1920" height="200" fill="#101845"/>'''


def bg_quiz(p):
    return f'<rect width="1920" height="1080" fill="#cfe9ff"/><circle cx="260" cy="200" r="260" fill="#ffffff" opacity=".35"/><circle cx="1700" cy="900" r="320" fill="#ffffff" opacity=".3"/>'


# ---------- ball diagram ----------
BX, BY, BR = 1120, 500, 220


def ball(p, extra=''):
    cont = '<path d="M-120,-110 C-60,-190 40,-150 30,-80 C20,-30 -70,-20 -120,-60 Z" fill="#5cc26a" stroke="#2f7a3a" stroke-width="5"/><path d="M60,40 C120,10 190,60 160,130 C130,190 60,170 40,110 Z" fill="#5cc26a" stroke="#2f7a3a" stroke-width="5"/><path d="M-170,60 C-120,40 -80,90 -110,140 C-140,170 -190,120 -170,60 Z" fill="#5cc26a" stroke="#2f7a3a" stroke-width="5"/>'
    return f'''<defs><clipPath id="{p}clip"><circle cx="{BX}" cy="{BY}" r="{BR}"/></clipPath></defs>
<circle cx="{BX}" cy="{BY}" r="{BR}" fill="#3b8be0"/>
<g clip-path="url(#{p}clip)"><g id="{p}rot" transform="translate({BX},{BY})">{cont}
<g id="{p}stk"><circle cx="0" cy="{-BR+30}" r="30" fill="#ff3d6e" stroke="#fff" stroke-width="7"/></g>{extra}</g>
<path d="M{BX},{BY-BR} A{BR} {BR} 0 0 1 {BX},{BY+BR} Z" fill="#050a2e" opacity=".62"/></g>
<circle cx="{BX}" cy="{BY}" r="{BR}" fill="none" stroke="{INK}" stroke-width="9"/>'''


def torch(p):
    return f'''<g id="{p}torch"><polygon points="170,430 700,260 700,740 170,570" fill="#fff3a0" opacity=".42"/>
<rect x="90" y="440" width="150" height="120" rx="14" fill="#6b7280" stroke="{INK}" stroke-width="7"/><rect x="40" y="425" width="70" height="150" rx="10" fill="#9ca3af" stroke="{INK}" stroke-width="7"/><rect x="215" y="455" width="30" height="90" fill="#ffe066"/></g>'''


def lbl(i, txt, x, y, size=120, col='#fff', stroke=INK):
    return f'<text id="{i}" x="{x}" y="{y}" text-anchor="middle" font-family="Nunito" font-weight="900" font-size="{size}" fill="{col}" stroke="{stroke}" stroke-width="14" paint-order="stroke" stroke-linejoin="round">{txt}</text>'


scenes = []  # (html, t0, t1)


def add(html, t0, t1, cam=(1.03, 1.12), pan=(0, 0)):
    n = len(scenes) + 1
    scenes.append((n, html, t0, t1, cam, pan))
    return n


# scene 0: title card
title = '''<rect width="1920" height="1080" fill="#0c1028"/>''' + stars(70, 5) + \
    lbl('t-label', 'SPACE SCIENCE', 960, 400, 70, '#6ec1ff') + \
    lbl('t-1', 'Day and', 960, 560, 170, '#fff') + lbl('t-2', 'Night', 960, 740, 190, '#ffb347')
add(f'<svg viewBox="0 0 1920 1080" width="1920" height="1080">{title}</svg>', 0, LEAD, (1.0, 1.08))
sid = {}

# lines 0-2 : garden (one scene per two lines so the background persists)
def two(a, b): return (S[a] - .35, S[b] - .35)

# L0 garden
p = 'g0'
h = bg_garden(p) + cap(p + 'cap', 560, 830, .95) + pip(p + 'pip', 820, 830, .95)
add(f'<svg viewBox="0 0 1920 1080">{h}</svg>', LEAD - .35, S[1] - .35)
g(f'tl.fromTo("#{p}sun",{{y:-40}},{{y:230,duration:{S[1]-LEAD+.4:.2f},ease:"power1.inOut"}},{LEAD-.3:.2f});')
# L1-2 garden, Pip speaks, Earth spin hint
p = 'g1'
h = bg_garden(p) + cap(p + 'cap', 560, 830, .95) + pip(p + 'pip', 820, 830, .95) + \
    f'<g id="{p}arr" opacity="0"><path d="M1180,320 C1300,200 1560,200 1680,320" fill="none" stroke="#fff" stroke-width="14" stroke-linecap="round" stroke-dasharray="1 28"/><polygon points="1690,330 1640,290 1700,270" fill="#fff"/></g>' + \
    lbl(p + 'sp', 'SPIN!', 1430, 180, 100, '#fff')
add(f'<svg viewBox="0 0 1920 1080">{h}</svg>', S[1] - .35, S[3] - .35)
g(f'tl.fromTo("#{p}sp",{{opacity:0,scale:.3,transformOrigin:"1430px 150px"}},{{opacity:1,scale:1,duration:.5,ease:"back.out(2)"}},{S[1]+1.2:.2f});')
g(f'tl.fromTo("#{p}arr",{{opacity:0}},{{opacity:1,duration:.4}},{S[1]+1.5:.2f});')

# L3-4 space: Earth spins, 24 hours
p = 's0'
earth = f'''<defs><clipPath id="{p}clip"><circle cx="1260" cy="560" r="260"/></clipPath></defs><circle cx="1260" cy="560" r="260" fill="#3b8be0"/>
<g clip-path="url(#{p}clip)"><g id="{p}rot" transform="translate(1260,560)"><path d="M-170,-120 C-90,-230 60,-190 40,-100 C20,-30 -110,-20 -170,-70 Z" fill="#5cc26a" stroke="#2f7a3a" stroke-width="5"/><path d="M70,50 C150,10 240,80 200,160 C150,230 70,200 50,130 Z" fill="#5cc26a" stroke="#2f7a3a" stroke-width="5"/><path d="M-230,70 C-170,40 -120,110 -150,170 C-190,200 -250,140 -230,70 Z" fill="#5cc26a" stroke="#2f7a3a" stroke-width="5"/></g>
<path d="M1260,300 A260 260 0 0 1 1260,820 Z" fill="#050a2e" opacity=".6"/></g><circle cx="1260" cy="560" r="260" fill="none" stroke="#fff" stroke-width="6" opacity=".8"/>
<path id="{p}ar" d="M1000,230 C1120,110 1400,110 1520,230" fill="none" stroke="#ffd44d" stroke-width="14" stroke-linecap="round"/><polygon points="1530,240 1470,236 1512,190" fill="#ffd44d"/>'''
h = bg_space(p) + earth + lbl(p + 't', '1 spin = 24 hours', 1260, 170, 90, '#fff') + cap(p + 'cap', 760, 880, .55) + pip(p + 'pip', 560, 880, .65)
add(f'<svg viewBox="0 0 1920 1080">{h}</svg>', S[3] - .35, S[5] - .35)
g(f'tl.fromTo("#{p}rot",{{rotation:0,svgOrigin:"1260 560"}},{{rotation:360,svgOrigin:"1260 560",duration:{S[5]-S[3]:.2f},ease:"none"}},{S[3]-.3:.2f});')
g(f'tl.fromTo("#{p}t",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.5,ease:"power3.out"}},{S[4]-.2:.2f});')

# L5-6 demo table setup
p = 'd0'
h = bg_room(p) + torch(p) + ball(p) + cap(p + 'cap', 1560, 860, .75, -1) + pip(p + 'pip', 1720, 860, .8, -1) + \
    lbl(p + 'a', 'SUN', 270, 400, 70, '#ffe066') + lbl(p + 'b', 'EARTH', BX, BY + BR + 80, 60, '#fff')
add(f'<svg viewBox="0 0 1920 1080">{h}</svg>', S[5] - .35, S[7] - .35)
g(f'tl.fromTo("#{p}rot",{{rotation:-200,svgOrigin:"{BX} {BY}"}},{{rotation:-110,svgOrigin:"{BX} {BY}",duration:{S[7]-S[5]:.2f},ease:"power1.inOut"}},{S[5]-.3:.2f});')
g(f'tl.fromTo("#{p}a",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.4}},{S[5]+1.8:.2f});tl.fromTo("#{p}b",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.4}},{S[5]+3.3:.2f});')

# L7 day
p = 'd1'
h = bg_room(p) + torch(p) + ball(p) + cap(p + 'cap', 1560, 860, .75, -1) + pip(p + 'pip', 1720, 860, .8, -1) + lbl(p + 'day', 'DAY', BX, 190, 140, '#ffe066')
add(f'<svg viewBox="0 0 1920 1080">{h}</svg>', S[7] - .35, S[8] - .35)
g(f'tl.fromTo("#{p}rot",{{rotation:-110,svgOrigin:"{BX} {BY}"}},{{rotation:-70,svgOrigin:"{BX} {BY}",duration:{S[8]-S[7]:.2f},ease:"none"}},{S[7]-.3:.2f});')
g(f'tl.fromTo("#{p}day",{{opacity:0,scale:.4,transformOrigin:"1120px 150px"}},{{opacity:1,scale:1,duration:.5,ease:"back.out(2)"}},{S[7]+1.6:.2f});')

# L8 night
p = 'd2'
h = bg_room(p) + torch(p) + ball(p) + cap(p + 'cap', 1560, 860, .75, -1) + pip(p + 'pip', 1720, 860, .8, -1) + lbl(p + 'ni', 'NIGHT', BX, 190, 140, '#9db4ff')
add(f'<svg viewBox="0 0 1920 1080">{h}</svg>', S[8] - .35, S[9] - .35)
g(f'tl.fromTo("#{p}rot",{{rotation:-70,svgOrigin:"{BX} {BY}"}},{{rotation:80,svgOrigin:"{BX} {BY}",duration:{S[9]-S[8]-.4:.2f},ease:"power1.inOut"}},{S[8]-.3:.2f});')
g(f'tl.fromTo("#{p}ni",{{opacity:0,scale:.4,transformOrigin:"1120px 150px"}},{{opacity:1,scale:1,duration:.5,ease:"back.out(2)"}},{S[8]+3.4:.2f});')

# L9-10 far side
p = 'f0'
second = f'<g id="{p}s2" transform="rotate(180)"><circle cx="0" cy="{-BR+30}" r="30" fill="#ffd21f" stroke="#fff" stroke-width="7"/></g>'
h = bg_room(p) + torch(p) + ball(p, second) + cap(p + 'cap', 1560, 860, .75, -1) + pip(p + 'pip', 1720, 860, .8, -1) + \
    lbl(p + 'n', 'NIGHT here', 1380, 250, 70, '#9db4ff') + lbl(p + 'd', 'DAY there!', 850, 250, 70, '#ffe066')
add(f'<svg viewBox="0 0 1920 1080">{h}</svg>', S[9] - .35, S[11] - .35)
g(f'tl.fromTo("#{p}rot",{{rotation:60,svgOrigin:"{BX} {BY}"}},{{rotation:80,svgOrigin:"{BX} {BY}",duration:{S[11]-S[9]:.2f},ease:"none"}},{S[9]-.3:.2f});')
g(f'tl.fromTo("#{p}n",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.4}},{S[9]+2.2:.2f});tl.fromTo("#{p}d",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.4}},{S[9]+3.4:.2f});')

# L11 sunrise
p = 'r0'
h = bg_room(p) + torch(p) + ball(p) + cap(p + 'cap', 1560, 860, .75, -1) + pip(p + 'pip', 1720, 860, .8, -1) + lbl(p + 'sr', 'SUNRISE!', BX, 190, 140, '#ffffff')
add(f'<svg viewBox="0 0 1920 1080">{h}</svg>', S[11] - .35, S[12] - .35)
g(f'tl.fromTo("#{p}rot",{{rotation:120,svgOrigin:"{BX} {BY}"}},{{rotation:235,svgOrigin:"{BX} {BY}",duration:{S[12]-S[11]-.3:.2f},ease:"power1.inOut"}},{S[11]-.3:.2f});')
g(f'tl.fromTo("#{p}sr",{{opacity:0,scale:.4,transformOrigin:"1120px 150px"}},{{opacity:1,scale:1,duration:.5,ease:"back.out(2)"}},{S[11]+2.6:.2f});')

# L12-13 quiz
p = 'q0'
def card(i, x, title, sub, col):
    return f'<g id="{i}"><rect x="{x-330}" y="260" width="660" height="520" rx="40" fill="#fff" stroke="{INK}" stroke-width="10"/>{title}{lbl(i+"t",sub,x,700,64,col)}</g>'
sunic = '<circle cx="560" cy="470" r="100" fill="#ffd44d" stroke="#1a1a2e" stroke-width="8"/>' + ''.join(f'<line x1="{560+135*__import__("math").cos(a*.7854):.0f}" y1="{470+135*__import__("math").sin(a*.7854):.0f}" x2="{560+175*__import__("math").cos(a*.7854):.0f}" y2="{470+175*__import__("math").sin(a*.7854):.0f}" stroke="#ff9a1a" stroke-width="14" stroke-linecap="round"/>' for a in range(8))
earthic = '<circle cx="1360" cy="470" r="110" fill="#3b8be0" stroke="#1a1a2e" stroke-width="8"/><path d="M1290,420 C1330,380 1390,400 1380,450 C1370,490 1310,490 1290,460 Z" fill="#5cc26a"/><path d="M1370,500 C1420,490 1450,530 1420,560 C1390,580 1360,550 1370,500 Z" fill="#5cc26a"/>'
h = bg_quiz(p) + lbl(p + 'q', 'Which one?', 960, 190, 110, '#fff') + card(p + 'A', 560, sunic, 'SUN GOES ROUND', '#d97706') + card(p + 'B', 1360, earthic, 'EARTH SPINS', '#1d6fd1') + \
    f'<g id="{p}ok" opacity="0"><circle cx="1620" cy="300" r="70" fill="#22c55e" stroke="{INK}" stroke-width="8"/><path d="M1590,300 L1612,325 L1655,275" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/></g>' + \
    cap(p + 'cap', 110, 900, .55) + pip(p + 'pip', 1740, 880, .7, -1)
add(f'<svg viewBox="0 0 1920 1080">{h}</svg>', S[12] - .35, S[14] - .35)
g(f'tl.fromTo("#{p}A",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"back.out(1.6)"}},{S[12]+2.0:.2f});tl.fromTo("#{p}B",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"back.out(1.6)"}},{S[12]+2.8:.2f});')
g(f'tl.to("#{p}A",{{opacity:.35,duration:.4}},{S[13]+.2:.2f});tl.fromTo("#{p}B",{{scale:1,transformOrigin:"1360px 520px"}},{{scale:1.1,duration:.5,ease:"back.out(2)"}},{S[13]+.2:.2f});tl.fromTo("#{p}ok",{{opacity:0,scale:.2,transformOrigin:"1620px 300px"}},{{opacity:1,scale:1,duration:.5,ease:"back.out(2.4)"}},{S[13]+.3:.2f});')

# L14 vocab
p = 'v0'
words = [('ROTATE', 'to spin around', '#3b8be0'), ('SUNRISE', 'the sun comes up', '#f59e0b'), ('SUNSET', 'the sun goes down', '#e0568b')]
cards = ''
for k, (w, d, c) in enumerate(words):
    y = 300 + k * 230
    cards += f'<g id="{p}c{k}"><rect x="360" y="{y-110}" width="1200" height="200" rx="40" fill="#fff" stroke="{INK}" stroke-width="10"/><rect x="360" y="{y-110}" width="40" height="200" rx="20" fill="{c}"/>' + \
        f'<text x="460" y="{y-5}" font-family="Nunito" font-weight="900" font-size="100" fill="{c}" stroke="{INK}" stroke-width="10" paint-order="stroke">{w}</text><text x="470" y="{y+60}" font-family="Nunito" font-weight="800" font-size="50" fill="#374151">{d}</text></g>'
h = bg_quiz(p) + lbl(p + 'h', '3 words to learn', 960, 120, 90, '#fff') + cards
add(f'<svg viewBox="0 0 1920 1080">{h}</svg>', S[14] - .35, S[15] - .35)
for k in range(3):
    g(f'tl.fromTo("#{p}c{k}",{{x:-300,opacity:0}},{{x:0,opacity:1,duration:.5,ease:"back.out(1.5)"}},{S[14]+1.2+k*1.5:.2f});')

# L15 bye
p = 'n0'
h = bg_night(p) + cap(p + 'cap', 620, 850, 1.0) + pip(p + 'pip', 920, 850, 1.0) + lbl(p + 'b', 'Bye!', 1400, 760, 130, '#fff')
add(f'<svg viewBox="0 0 1920 1080">{h}</svg>', S[15] - .35, TOTAL, (1.04, 1.14))
g(f'tl.fromTo("#{p}b",{{opacity:0,scale:.3,transformOrigin:"1400px 720px"}},{{opacity:1,scale:1,duration:.5,ease:"back.out(2)"}},{E[15]-1.6:.2f});')
g(f'tl.fromTo("#{p}moon",{{y:30,opacity:0}},{{y:0,opacity:1,duration:1.2}},{S[15]:.2f});')

# ---------- talking + idle + camera ----------
# map line -> scene prefix + speaker ids
spk = {0: ('g0', 'cap'), 1: ('g1', 'pip'), 2: ('g1', 'cap'), 3: ('s0', 'pip'), 4: ('s0', 'cap'), 5: ('d0', 'pip'), 6: ('d0', 'cap'), 7: ('d1', 'pip'), 8: ('d2', 'cap'),
       9: ('f0', 'pip'), 10: ('f0', 'cap'), 11: ('r0', 'pip'), 12: ('q0', 'cap'), 13: ('q0', 'pip'), 14: ('v0', None), 15: ('n0', 'pip')}
for li, (pre, who) in spk.items():
    if not who: continue
    t = S[li]; d = E[li] - S[li]; i = pre + who
    if who == 'cap':
        n = int(d / .2)
        for k in range(n):
            g(f'tl.fromTo("#{i}-m",{{attr:{{ry:{3 if k%2 else 11}}}}},{{attr:{{ry:{11 if k%2 else 3}}},duration:.1}},{t+k*.2:.2f});')
        g(f'tl.fromTo("#{i}-arm",{{rotation:0,svgOrigin:"0 -300"}},{{rotation:-35,svgOrigin:"0 -300",duration:.3,yoyo:true,repeat:{max(1,int(d/.6)|1)},ease:"sine.inOut"}},{t:.2f});')
    else:
        n = int(d / .22)
        for k in range(n):
            g(f'tl.fromTo("#{i}-m",{{rotation:{0 if k%2 else 9},svgOrigin:"84 -112"}},{{rotation:{9 if k%2 else 0},svgOrigin:"84 -112",duration:.11}},{t+k*.22:.2f});')
        g(f'tl.fromTo("#{i}-wing",{{rotation:0,svgOrigin:"-22 -72"}},{{rotation:-22,svgOrigin:"-22 -72",duration:.3,yoyo:true,repeat:{max(1,int(d/.6)|1)},ease:"sine.inOut"}},{t:.2f});')
# Idle bob on every character (finite)
for n, html, t0, t1, cam, pan in scenes:
    pass

# ---------- assemble ----------
parts = []
for n, html, t0, t1, cam, pan in scenes:
    dur = t1 - t0
    parts.append(f'<div id="sc{n}" class="clip scene" data-start="{t0:.2f}" data-duration="{dur:.2f}" data-track-index="1"><div id="zm{n}" class="zoom">{html}</div></div>')
    g(f'tl.fromTo("#zm{n}",{{scale:{cam[0]},x:{pan[0]},transformOrigin:"50% 55%"}},{{scale:{cam[1]},x:{pan[0]-30 if n%2 else pan[0]+30},duration:{dur:.2f},ease:"none"}},{t0:.2f});')
    g(f'tl.fromTo("#sc{n}",{{opacity:0}},{{opacity:1,duration:.3}},{t0:.2f});')

# title card text pop
g(f'tl.fromTo("#t-1",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.6,ease:"back.out(1.6)"}},.5);tl.fromTo("#t-2",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.6,ease:"back.out(1.6)"}},1.1);tl.fromTo("#t-label",{{opacity:0}},{{opacity:1,duration:.5}},.1);')

# captions: group words
caps = ''
groups = {}
for (a, b, words, hi) in CP:
    key = (round(a, 3) if hi == 0 else None)
caps_html = []
cur = []
for (a, b, words, hi) in CP:
    if hi == 0:
        cur = [{'t0': a, 'words': words, 'ts': []}]
        caps_html.append(cur[0])
    cur[0]['ts'].append((a, b))
for k, gr in enumerate(caps_html):
    t0 = gr['ts'][0][0]; t1 = gr['ts'][-1][1] + (.12 if k + 1 < len(caps_html) and caps_html[k + 1]['t0'] - gr['ts'][-1][1] < .4 else .25)
    if k + 1 < len(caps_html): t1 = min(t1, caps_html[k + 1]['t0'])
    spans = ''.join(f'<span id="cw{k}-{j}">{w}</span> ' for j, w in enumerate(gr['words']))
    caps += f'<div id="cp{k}" class="clip cap" data-start="{t0:.2f}" data-duration="{t1-t0:.2f}" data-track-index="2">{spans}</div>'
    for j, (a, b) in enumerate(gr['ts']):
        g(f'tl.fromTo("#cw{k}-{j}",{{color:"#ffffff"}},{{color:"#ffd21f",duration:.05}},{a:.2f});')
        g(f'tl.fromTo("#cw{k}-{j}",{{scale:1}},{{scale:1.12,duration:.08,yoyo:true,repeat:1,transformOrigin:"50% 80%"}},{a:.2f});')

html = f'''<!doctype html>
<html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1920, height=1080"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{margin:0;width:1920px;height:1080px;overflow:hidden;background:#000}}
#root{{position:relative;width:1920px;height:1080px;overflow:hidden;font-family:"Nunito",sans-serif}}
.scene{{position:absolute;inset:0;overflow:hidden}}
.zoom{{position:absolute;inset:0}}
.zoom svg{{position:absolute;inset:0;width:100%;height:100%}}
.vig{{position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,0) 55%,rgba(0,0,20,.45) 100%);z-index:5}}
.cap{{position:absolute;left:0;right:0;bottom:70px;text-align:center;font-weight:900;font-size:92px;color:#fff;letter-spacing:2px;-webkit-text-stroke:14px #1a1a2e;paint-order:stroke fill;z-index:10}}
.cap span{{display:inline-block}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL:.2f}" data-width="1920" data-height="1080">
{''.join(parts)}
<div class="vig"></div>
{caps}
<audio id="mix" src="assets/mix.wav" data-start="0" data-duration="{TOTAL:.2f}" data-track-index="3"></audio>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(tw)}
window.__timelines["main"] = tl;
tl.seek(0);
</script></body></html>'''
open(D + '/index.html', 'w').write(html)
print('scenes', len(scenes), 'captions', len(caps_html), 'tweens', len(tw), 'bytes', len(html))
