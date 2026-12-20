"""Drawings for episode 4, Rolling parts. See art.py for how drawings and SLIDES work."""
import math
from art import pic, lab, dim, arrow, cross, K, SLIDES, MOTION, WHERE, flow

def lead(x1, y1, x2, y2, k=''):
    """A leader line on its own, for labels whose part is not on the usual side."""
    return f'<path class="lead {K(k)}" d="M{x1} {y1} L{x2} {y2}"/><circle class="dot {K(k)}" cx="{x2}" cy="{y2}" r="4.5"/>'

def _pt(cx, cy, r, a):
    a = math.radians(a)
    return cx + r*math.cos(a), cy - r*math.sin(a)

def _band(cx, cy, r1, r2, a1, a2):
    """Closed arc band between radius r1 and r2, from angle a1 to a2 (degrees, counterclockwise)."""
    p = [_pt(cx, cy, r1, a1), _pt(cx, cy, r1, a2), _pt(cx, cy, r2, a2), _pt(cx, cy, r2, a1)]
    return (f'M{p[0][0]:.1f} {p[0][1]:.1f} A{r1} {r1} 0 0 0 {p[1][0]:.1f} {p[1][1]:.1f} L{p[2][0]:.1f} {p[2][1]:.1f} '
            f'A{r2} {r2} 0 0 1 {p[3][0]:.1f} {p[3][1]:.1f} Z')

def _zig(x1, y1, x2, y2, n, amp):
    """Zigzag path between two points: a coil spring seen from the side."""
    dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); px, py = -dy/L*amp, dx/L*amp
    pts = [(x1, y1)] + [(x1 + dx*(i + .5)/n + px*(1 if i % 2 else -1), y1 + dy*(i + .5)/n + py*(1 if i % 2 else -1)) for i in range(n)] + [(x2, y2)]
    return 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)

def _boot(x1, x2, h1, h2, cy, n=5):
    """Rubber bellows boot from x1 (height h1) to x2 (height h2)."""
    top = []
    for i in range(2*n + 1):
        x = x1 + (x2 - x1)*i/(2*n); h = h1 + (h2 - h1)*i/(2*n)
        top.append((x, h/2 + (7 if i % 2 else -3)))
    d = 'M' + ' L'.join(f'{x:.1f} {cy - h:.1f}' for x, h in top) + ' L' + ' L'.join(f'{x:.1f} {cy + h:.1f}' for x, h in reversed(top)) + ' Z'
    return d

def _bottle(cx, top, w, h, k, lines, tag='', cap=''):
    """A fluid bottle with a paper label. lines = [(text, font size)], tag = caption under it."""
    x, n, b = cx - w/2, w*0.17, top + h
    ly, lh = top + h*0.40, h*0.44
    yy = ly + lh/2 - sum(s for _, s in lines)*0.6
    t = ''
    for s, size in lines:
        t += f'<text style="fill:#17202A;font-size:{size}px;font-variation-settings:&quot;wght&quot; 650,&quot;wdth&quot; 84" x="{cx}" y="{yy + size*0.92:.0f}" text-anchor="middle">{s}</text>'
        yy += size*1.2
    return (f'<g class="k-{k}"><rect class="d {K(cap)}" x="{cx-n-5}" y="{top}" width="{2*n+10}" height="22" rx="4"/>'
            f'<path class="b" d="M{cx-n} {top+22} V{top+44} C{cx-n} {top+66} {x} {top+60} {x} {top+96} V{b-14} Q{x} {b} {x+14} {b} H{x+w-14} '
            f'Q{x+w} {b} {x+w} {b-14} V{top+96} C{x+w} {top+60} {cx+n} {top+66} {cx+n} {top+44} V{top+22} Z"/>'
            f'<rect class="w thin" x="{x+9}" y="{ly}" width="{w-18}" height="{lh}" rx="4"/>{t}'
            + (lab(tag, cx, b + 42, a='middle') if tag else '') + '</g>')

GAP = 'stroke:#17202A;stroke-width:5;stroke-dasharray:5 14;stroke-linecap:butt'   # dark gaps marching along a thin line: fluid moving
def _spin(x, y, w, h, m, n=3, across=False):
    """Thin lines drifting over a shaft so it reads as turning. across=True for a shaft that runs up and down."""
    d = ''
    for k in range(n):
        o = ((k + m) / n) % 1
        d += f'M{x + w*o:.1f} {y} V{y+h} ' if across else f'M{x} {y + h*o:.1f} H{x+w} '
    return f'<path class="o thin" style="stroke:#6F7D8B" d="{d}"/>'

# ---------- manual transmission ----------
@pic
def clutch(m=0):   # m: the slave cylinder pushes the fork, the fork slides the release bearing toward the pressure plate
    spl = ''.join(f'<path class="o thin k-shaft" d="M{x} 290 V310"/>' for x in range(478, 520, 8))
    return f'''
    <path class="o thin dash" style="stroke:#6F7D8B" d="M24 300 H700"/>
    <rect class="b" x="24" y="262" width="50" height="76" rx="4"/>
    <rect class="b k-flywheel" x="74" y="130" width="28" height="340" rx="4"/>
    <rect class="b k-pilot" x="118" y="282" width="22" height="36" rx="4"/>
    <g class="k-disc"><rect class="d" x="182" y="160" width="16" height="280" rx="3"/><rect class="b" x="172" y="276" width="36" height="48" rx="4"/></g>
    <g class="k-plate"><path class="b" d="M262 150 H282 L336 196 V404 L282 450 H262 Z"/><path class="o thin" d="M284 182 L330 288 M284 418 L330 312"/></g>
    <g class="k-release" transform="translate({-20*m:.1f} 0)"><rect class="b" x="392" y="262" width="36" height="76" rx="8"/><rect class="b" x="428" y="280" width="16" height="40" rx="3"/></g>
    <rect class="b k-shaft" x="470" y="288" width="172" height="24"/>{spl}
    <rect class="b" x="642" y="190" width="58" height="220" rx="6"/>
    <path class="o k-fork" style="stroke-width:12" d="M457 396 L{457-55*m:.1f} 118"/><circle class="b k-fork" cx="457" cy="404" r="9"/>
    <g class="k-slave"><rect class="b" x="540" y="98" width="104" height="40" rx="6"/><path class="o" d="M540 118 H{466-55*m:.1f}"/></g>
    {lab('Flywheel', 88, 100, 88, 130, 'flywheel', 'middle')}
    {lab('Clutch disc', 215, 500, 192, 440, 'disc', 'middle')}
    {lab('Pressure plate', 310, 545, 300, 436, 'plate', 'middle')}
    {lab('Pilot bearing', 129, 590, 129, 318, 'pilot', 'middle')}
    {lab('Release bearing', 410, 590, 410, 338, 'release', 'middle')}
    {lab('Fork', 457, 80, 457, 112, 'fork', 'middle')}
    {lab('Slave cylinder', 610, 70, 592, 98, 'slave', 'middle')}
    {lab('Input shaft', 555, 362, 555, 312, 'shaft', 'middle')}
    {lab('Transmission', 696, 450, a='end', cls='sm')}{lab('Crankshaft', 70, 520, 46, 338, cls='sm', a='middle')}
    '''

@pic
def gearoil():
    cx, cy = 560, 300
    teeth = ''.join(f'<path class="o thin" style="stroke:#7A5F1E" d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}"/>'
                    for a in range(0, 360, 12) for (x1, y1), (x2, y2) in [(_pt(cx, cy, 82, a), _pt(cx, cy, 98, a))])
    return (_bottle(125, 130, 150, 330, 'gl4', [('API', 22), ('GL-4', 40)], 'Gear oil')
            + _bottle(320, 130, 150, 330, 'gl5', [('API', 22), ('GL-5', 40)], 'Gear oil')
            + f'''<g class="k-synchro"><circle class="b" style="fill:#B08A2E" cx="{cx}" cy="{cy}" r="98"/>{teeth}
            <circle class="b" style="fill:#C9A548" cx="{cx}" cy="{cy}" r="80"/><circle class="d" style="fill:#17202A" cx="{cx}" cy="{cy}" r="58"/>
            {lab('Brass synchronizer', cx, 462, a='middle')}</g>''')

# ---------- automatic transmission ----------
@pic
def autotrans(m=0):   # m: fluid goes out to the cooler and back
    packs = ''.join(f'<path class="o thin" d="M{x} 244 V282 M{x} 318 V356"/>' for x0 in (296, 452) for x in range(x0, x0 + 48, 10))
    fins = ''.join(f'<path class="o thin k-cooler" d="M{x} 44 V96"/>' for x in range(46, 150, 13))
    return f'''
    <path class="o" d="M72 162 H185 L228 208 H600 L610 262 H690 V338 H610 L600 392 H545 M255 392 H228 L185 438 H72"/>
    <rect class="b" x="228" y="294" width="462" height="12"/>
    {packs}<rect class="o thin" x="366" y="236" width="46" height="128" rx="8"/>
    <rect class="b k-flexplate" x="50" y="170" width="13" height="260" rx="3"/>
    <g class="k-converter"><rect class="b" x="78" y="180" width="114" height="240" rx="52"/><path class="o thin" d="M135 182 V418"/><ellipse class="o thin" cx="135" cy="300" rx="20" ry="52"/></g>
    <rect class="b k-pump" x="202" y="212" width="22" height="176" rx="3"/>
    <path class="o" d="M260 400 V470 Q260 480 270 480 H530 Q540 480 540 470 V400"/>
    <path class="o k-gasket" style="stroke-width:7" d="M252 396 H548"/>
    <rect class="b k-valvebody" x="290" y="403" width="220" height="24" rx="3"/>
    <g class="k-filter"><rect class="w" x="330" y="440" width="140" height="16" rx="5"/><rect class="w" x="392" y="427" width="16" height="13"/></g>
    <g class="k-cooler"><rect class="b" x="34" y="40" width="120" height="60" rx="5"/><path class="o" d="M154 60 H320 V208 M154 82 H346 V208"/></g>{fins}
    <path class="o" style="{GAP};{flow(m)}" d="M320 208 V60 H154 M154 82 H346 V208"/>
    {lab('Cooler', 94, 132, a='middle', k='cooler')}{lab('Cooler lines', 420, 80, 346, 110, 'cooler')}
    {lab('Pump', 252, 150, 214, 212, 'pump', 'middle')}
    {lab('Bands and clutches', 500, 178, 470, 250, a='middle')}
    {lab('Flexplate', 24, 500, k='flexplate')}{lead(56, 474, 56, 432, 'flexplate')}
    {lab('Torque converter', 150, 545, 135, 420, 'converter', 'middle')}
    {lab('Pan gasket', 576, 432, 548, 397, 'gasket')}
    {lab('Valve body', 576, 478, 510, 416, 'valvebody')}
    {lab('Filter', 576, 524, 470, 449, 'filter')}
    {lab('Pan', 400, 530, 400, 480, a='middle')}
    '''

@pic
def atfilter():
    holes = ''.join(f'<ellipse class="d k-holes" cx="{x}" cy="{y}" rx="17" ry="8"/>' for x, y in ((190, 372), (500, 395), (330, 420)))
    return f'''
    <g class="k-body"><path class="d" d="M118 330 L430 268 Q470 262 520 280 L596 316 Q632 336 600 366 L530 432 Q510 448 470 452 L220 486 Q180 490 150 468 L100 410 Q84 380 104 348 Z"/>
    <path class="b" d="M118 300 L430 238 Q470 232 520 250 L596 286 Q632 306 600 336 L530 402 Q510 418 470 422 L220 456 Q180 460 150 438 L100 380 Q84 350 104 318 Z"/></g>
    {holes}
    <g class="k-tube"><path class="b" d="M344 318 V232 A44 18 0 0 1 432 232 V318 A44 18 0 0 1 344 318 Z"/><ellipse class="d" cx="388" cy="232" rx="44" ry="18"/></g>
    {lab('Transmission filter', 360, 84, a='middle', cls='big')}
    {lab('Pickup tube', 500, 168, 428, 222, 'tube')}
    {lab('Holes', 600, 480, 512, 402, 'holes')}
    {lab('Flat, pan shaped', 150, 560, 230, 440, 'body')}
    '''

@pic
def atf():
    xs = (88, 269, 450, 631)
    ne = ''.join(lab('&#8800;', (a + b)/2, 330, a='middle', cls='big') for a, b in zip(xs, xs[1:]))
    return (_bottle(xs[0], 150, 128, 310, 'dexron', [('Dexron', 25), ('Mercon', 25)])
            + _bottle(xs[1], 150, 128, 310, 'typef', [('Ford', 22), ('Type F', 30)])
            + _bottle(xs[2], 150, 128, 310, 'atf4', [('Chrysler', 22), ('ATF+4', 30)])
            + _bottle(xs[3], 150, 128, 310, 'cvt', [('CVT', 32), ('fluid', 25)]) + ne
            + lab('Transmission fluid', 360, 84, a='middle', cls='big') + lab('Chemically different', 360, 540, a='middle'))

# ---------- drive train ----------
def _uj(x, y=310):
    return f'<g class="k-ujoints"><circle class="d" cx="{x}" cy="{y}" r="10"/><path class="o thin" d="M{x-10} {y} H{x+10} M{x} {y-10} V{y+10}"/></g>'

@pic
def driveline(m=0):   # m: the shafts turn
    return f'''
    <path class="b k-trans" d="M20 262 H96 L110 276 V344 L96 358 H20 Z"/>
    <g class="k-tcase"><rect class="b" x="110" y="258" width="56" height="128" rx="8"/><rect class="b" x="74" y="364" width="36" height="12"/><path class="o thin dash" d="M30 370 H74"/></g>
    <rect class="b k-yoke" x="166" y="298" width="24" height="24" rx="3"/>
    <g class="k-shaft"><rect class="b" x="208" y="299" width="82" height="22"/><rect class="b" x="336" y="299" width="72" height="22"/></g>
    {_spin(208, 299, 82, 22, m)}{_spin(336, 299, 72, 22, m)}
    <g class="k-center"><rect class="b" x="290" y="270" width="28" height="80" rx="6"/><rect class="d" x="296" y="296" width="16" height="28" rx="3"/></g>
    {_uj(198)}{_uj(327)}{_uj(418)}
    <g class="k-axles"><rect class="b" x="468" y="96" width="24" height="170"/><rect class="b" x="468" y="354" width="24" height="170"/></g>
    {_spin(468, 96, 24, 170, m, 2, True)}{_spin(468, 354, 24, 170, m, 2, True)}
    <rect class="d" x="435" y="50" width="90" height="50" rx="12"/><rect class="d" x="435" y="520" width="90" height="50" rx="12"/>
    <g class="k-diff"><circle class="b" cx="480" cy="310" r="50"/><rect class="b" x="427" y="296" width="14" height="28"/>
    <path class="w" d="M441 300 L466 292 V328 L441 320 Z"/><rect class="w" x="468" y="272" width="13" height="76" rx="3"/></g>
    {lab('Transmission', 20, 228)}{lead(60, 238, 60, 262)}
    {lab('Slip yoke', 216, 178, 182, 298, 'yoke', 'middle')}
    {lab('Center support bearing', 300, 120, 304, 270, 'center', 'middle')}
    {lab('Driveshaft', 372, 215, 372, 299, 'shaft', 'middle')}
    {lab('Transfer case', 137, 446, 137, 386, 'tcase', 'middle')}
    {lab('U-joints', 310, 478, 327, 322, 'ujoints', 'middle')}{lead(300, 450, 200, 322, 'ujoints')}{lead(320, 450, 416, 322, 'ujoints')}
    {lab('Axle shaft', 704, 150, k='axles', a='end')}{lead(578, 141, 492, 150, 'axles')}
    {lab('Ring and pinion', 704, 246, k='diff', a='end')}{lead(600, 252, 478, 296, 'diff')}
    {lab('Differential', 704, 420, k='diff', a='end')}{lead(566, 411, 520, 340, 'diff')}
    '''

@pic
def cvaxle(m=0):   # m: the axle turns
    cy = 300
    spl = ''.join(f'<path class="o thin" d="M{x} 286 V314"/>' for x in list(range(48, 90, 8)) + list(range(622, 676, 8)))
    return f'''
    <rect class="b" x="40" y="284" width="52" height="32"/><rect class="b" x="612" y="282" width="66" height="36"/><rect class="b" x="678" y="290" width="22" height="20"/>{spl}
    <rect class="b" x="262" y="288" width="196" height="24"/>{_spin(262, 288, 196, 24, m)}
    <rect class="b k-inner" x="92" y="244" width="88" height="112" rx="18"/>
    <path class="b k-outer" d="M540 232 H576 Q612 240 612 282 V318 Q612 360 576 368 H540 Z"/>
    <g class="k-boots"><path class="d" d="{_boot(180, 268, 104, 34, cy)}"/><path class="d" d="{_boot(452, 540, 34, 124, cy)}"/></g>
    {lab('Inner joint', 136, 190, 136, 244, 'inner', 'middle')}
    {lab('Outer joint', 578, 176, 578, 234, 'outer', 'middle')}
    {lab('Axle shaft', 360, 236, 360, 288, a='middle')}
    {lab('Boot', 226, 440, 226, 346, 'boots', 'middle')}{lab('Boot', 494, 448, 494, 352, 'boots', 'middle')}
    {lab('Transaxle side', 40, 540, cls='sm')}{lab('Wheel side', 700, 540, a='end', cls='sm')}
    {lab('CV axle', 360, 84, a='middle', cls='big')}
    '''

@pic
def ujoint():
    cx, cy = 270, 340
    caps = ''
    for a in (0, 90, 180, 270):
        caps += (f'<g transform="rotate({a} {cx} {cy})"><rect class="b" x="{cx-24}" y="{cy-128}" width="48" height="100"/>'
                 f'<rect class="b k-cap" x="{cx-40}" y="{cy-186}" width="80" height="62" rx="8"/></g>')
    return f'''{caps}
    <rect class="b k-cross" x="{cx-44}" y="{cy-44}" width="88" height="88" rx="14"/><circle class="d" cx="{cx}" cy="{cy}" r="9"/>
    {dim(cx-40, cy-212, cx+40, cy-212, 'capdia')}{lab('Cap diameter', cx+60, cy-203, k='capdia')}
    <path class="o k-snap" style="stroke-width:8" d="M590 312 A40 40 0 1 0 590 368"/><circle class="d k-snap" cx="592" cy="306" r="6"/><circle class="d k-snap" cx="592" cy="374" r="6"/>
    {lab('Snap ring', 560, 440, 560, 382, 'snap', 'middle')}
    {lab('Bearing cap', 150, 598, 236, 512, 'cap', 'middle')}
    {lab('Cross', 420, 590, 300, 372, 'cross')}
    '''

# ---------- brakes ----------
@pic
def brakesys(m=0):   # m: fluid pushes down the lines, the tone ring turns past the wheel speed sensor
    teeth = ''.join(f'<path class="o thin k-wss" d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}"/>'
                    for a in range(0, 360, 20) for (x1, y1), (x2, y2) in [(_pt(150, 480, 26, a), _pt(150, 480, 36, a))])
    return f'''
    <path class="o" d="M52 112 L40 250 M28 252 H60 M47 170 H82"/>
    <circle class="b k-booster" cx="140" cy="170" r="58"/><circle class="o thin k-booster" cx="140" cy="170" r="40"/>
    <g class="k-master"><rect class="b" x="198" y="150" width="104" height="40" rx="5"/><rect class="w" x="216" y="112" width="70" height="38" rx="5"/></g>
    <g class="k-lines"><path class="o" d="M250 190 V232 M280 248 H360 M385 295 V335 H232 V372 M455 295 V320 H430 V372"/>
    <path class="o" style="stroke-width:9;stroke:#5E6B78" d="M232 372 V420 M430 372 V404"/></g>
    <path class="o" style="{GAP};{flow(m)}" d="M250 190 V232 M280 248 H360 M385 295 V335 H232 V372 M455 295 V320 H430 V372"/>
    <rect class="b k-valve" x="228" y="232" width="52" height="34" rx="4"/>
    <g class="k-abs"><rect class="b" x="360" y="225" width="120" height="70" rx="6"/><rect class="b" x="392" y="200" width="56" height="25" rx="5"/>
    <text class="t" x="420" y="270" text-anchor="middle">ABS</text></g>
    <circle class="b k-rotor" cx="150" cy="480" r="80"/><circle class="o thin k-rotor" cx="150" cy="480" r="46"/><g transform="rotate({20*m:.1f} 150 480)">{teeth}</g>
    <g class="k-caliper"><rect class="b" x="208" y="420" width="46" height="120" rx="12"/></g>
    <g class="k-wss"><rect class="w" x="142" y="418" width="16" height="26" rx="3"/><path class="o thin" d="M150 418 C150 396 120 404 104 388"/></g>
    <circle class="b k-drum" cx="430" cy="480" r="80"/><circle class="d" cx="430" cy="480" r="66"/>
    <path class="b k-shoes" d="{_band(430, 480, 62, 48, 110, 250)}"/><path class="b k-shoes" d="{_band(430, 480, 62, 48, -70, 70)}"/>
    <rect class="b k-wheelcyl" x="410" y="406" width="40" height="18" rx="5"/>
    {lab('Booster', 140, 84, 140, 112, 'booster', 'middle')}
    {lab('Master cylinder', 322, 140, 302, 160, 'master')}
    {lab('ABS module', 502, 262, 480, 256, 'abs')}
    {lab('Combination valve', 20, 318, k='valve')}{lead(150, 292, 228, 254, 'valve')}
    {lab('Lines and hoses', 502, 348, 456, 318, 'lines')}
    {lab('Wheel speed sensor', 20, 372, k='wss', cls='sm')}{lead(120, 380, 146, 418, 'wss')}
    {lab('Wheel cylinder', 536, 414, 450, 414, 'wheelcyl')}
    {lab('Shoes', 536, 478, 492, 474, 'shoes')}
    {lab('Drum', 536, 542, 500, 520, 'drum')}
    {lab('Caliper', 272, 590, 248, 536, 'caliper')}
    {lab('Rotor', 150, 600, 150, 560, 'rotor', 'middle')}
    '''

def _pad(x, y, w, h, k=''):
    """Brake pad face: steel backing plate with ears, friction block with a centre slot."""
    e = h*0.28
    return (f'<g class="{K(k)}"><path class="b k-backing" d="M{x} {y+e} H{x+w*.06} V{y} H{x+w*.94} V{y+e} H{x+w} V{y+2*e} H{x+w*.94} V{y+h} H{x+w*.06} V{y+2*e} H{x} Z"/>'
            f'<path class="d k-friction" style="fill:#4A4037" d="M{x+w*.12} {y+h*.12} H{x+w*.88} L{x+w*.84} {y+h*.88} H{x+w*.16} Z"/>'
            f'<path class="o thin k-friction" d="M{x+w/2} {y+h*.12} V{y+h*.88}"/></g>')

@pic
def pads():
    small = ''.join(_pad(x, y, 104, 62) for x in (468, 590) for y in (250, 334))
    return f'''
    {_pad(40, 150, 350, 170)}
    <rect class="b k-backing" x="60" y="400" width="310" height="13"/><rect class="d k-friction" style="fill:#4A4037" x="72" y="413" width="286" height="40"/>
    {lab('Friction material', 215, 540, 215, 453, 'friction', 'middle')}
    {lab('Backing plate', 300, 104, 330, 152, 'backing', 'middle')}
    {lab('Side view', 60, 388, cls='sm')}
    <g class="k-set"><rect class="o thin dash" x="450" y="170" width="260" height="250" rx="12"/>{small}
    {lab('Left', 520, 222, a='middle', cls='sm')}{lab('Right', 642, 222, a='middle', cls='sm')}
    {lab('Axle set', 580, 470, a='middle', cls='big')}{lab('Both sides', 580, 508, a='middle')}</g>
    '''

@pic
def brakefluid():
    xs = (88, 269, 450, 631)
    b = lambda i, k, n, tag: _bottle(xs[i], 150, 128, 310, k, [('DOT', 24), (n, 42)], tag, cap='cap')
    return (b(0, 'dot3', '3', 'Glycol') + b(1, 'dot4', '4', 'Glycol') + b(2, 'dot5', '5', 'Silicone') + b(3, 'dot51', '5.1', 'Glycol')
            + lab('Brake fluid', 360, 84, a='middle', cls='big') + lab('Sealed cap', 180, 126, 110, 160, 'cap'))

@pic
def flares():
    def tube(cy, shape):
        half = f'<path class="o" style="stroke-width:9" d="{shape}"/>'
        return (f'<g transform="translate(0 {cy})">{half}<g transform="scale(1 -1)">{half}</g>'
                f'<path class="o thin dash" style="stroke:#6F7D8B" d="M50 0 H330"/></g>')
    double = tube(120, 'M60 -24 H232 L270 -62 L278 -54 L252 -28')
    bubble = tube(320, 'M60 -24 H222 C236 -24 238 -52 254 -52 C270 -52 276 -36 280 -26')
    comp = (f'<g transform="translate(0 520)"><path class="o" style="stroke-width:9" d="M60 -24 H330 M60 24 H330"/>'
            f'<path class="b" d="M196 -30 L214 -46 L232 -30 Z M196 30 L214 46 L232 30 Z"/>'
            f'<path class="o" d="M120 -34 V-58 H250 V-34 M120 34 V58 H250 V34 M250 -58 H300 V-34 M250 58 H300 V34"/>'
            f'<path class="o thin dash" style="stroke:#6F7D8B" d="M50 0 H340"/></g>')
    return f'''
    <g class="k-double">{double}{lab('Double flare', 380, 116)}{lab('SAE', 380, 150, cls='sm')}</g>
    <g class="k-bubble">{bubble}{lab('ISO bubble flare', 380, 328)}</g>
    <g class="k-compression">{comp}{lab('Compression fitting', 380, 510)}{lab('Never on a brake line', 380, 544, cls='sm')}</g>
    {cross(214, 520, 46)}
    <path class="o thin" style="stroke:#3A4856" d="M40 220 H680 M40 420 H680"/>
    '''

@pic
def caliper(m=0):   # m: the piston pushes the inner pad in, and the body slides on its pins to pull the outer pad in
    g = 18 * (1 - m)   # how far the pads sit off the rotor
    fixed = lambda arm_y, tab_y, bolt_y: (
        f'<rect class="b k-bracket" x="300" y="{arm_y}" width="190" height="50" rx="6"/>'
        f'<rect class="w thin k-hardware" x="336" y="{arm_y + (50 if arm_y < 300 else -10)}" width="118" height="10"/>'
        f'<rect class="b k-bracket" x="330" y="{tab_y}" width="52" height="36" rx="5"/>'
        f'<rect class="b k-bolts" x="306" y="{bolt_y}" width="24" height="26" rx="3"/>')
    ear = lambda y, ear_y: (
        f'<rect class="b k-caliper" x="215" y="{ear_y}" width="50" height="76" rx="8"/>'
        f'<g class="k-pins"><rect class="b" x="192" y="{y-13}" width="23" height="26" rx="3"/><path class="o thin dash" d="M300 {y-7} H384 M300 {y+7} H384"/></g>')
    boot = lambda y: f'<g class="k-pins"><path class="d" d="{_boot(265 + g, 300, 30, 30, y, 2)}"/></g>'
    return f'''
    <rect class="b k-rotor" x="380" y="50" width="30" height="540" rx="4"/><path class="o thin k-rotor" d="M395 54 V586"/>
    {fixed(130, 94, 99)}{fixed(460, 510, 515)}{boot(160)}{boot(480)}
    <g transform="translate({g:.2f} 0)">{ear(160, 140)}{ear(480, 424)}
      <g class="k-pads"><rect class="d" style="fill:#4A4037" x="410" y="190" width="30" height="260"/><rect class="b" x="440" y="190" width="10" height="260"/></g>
      <path class="b k-caliper" style="fill-rule:evenodd" d="M214 215 H456 Q470 215 470 229 V411 Q470 425 456 425 H214 Q200 425 200 411 V229 Q200 215 214 215 Z M340 248 H450 V392 H340 Z"/></g>
    <g transform="translate({-g:.2f} 0)">
      <g class="k-pads"><rect class="d" style="fill:#4A4037" x="350" y="190" width="30" height="260"/><rect class="b" x="340" y="190" width="10" height="260"/></g>
      <rect class="w k-caliper" x="296" y="276" width="44" height="88" rx="4"/></g>
    {lab('Rotor', 520, 78, 410, 70, 'rotor')}
    {lab('Bracket', 520, 150, 490, 150, 'bracket')}
    {lab('Hardware clip', 520, 214, 454, 186, 'hardware')}
    {lab('Pads', 520, 330, 450, 322, 'pads')}
    {lab('Bracket bolt', 520, 560, 330, 530, 'bolts')}
    {lab('Slide pin', 168, 128, 196, 150, 'pins', 'end')}
    {lab('Pin boot', 168, 548, 280, 496, 'pins', 'end')}
    {lab('Caliper', 168, 330, 200, 322, 'caliper', 'end')}
    {lab('Piston', 168, 400, 300, 350, 'caliper', 'end')}
    '''

@pic
def drum(m=0):   # m: the wheel cylinder spreads the tops of the shoes out against the drum
    cx, cy = 250, 290
    star = ''.join(f'<path class="o thin k-star" d="M{x} 442 V482"/>' for x in (236, 241, 246))
    return f'''
    <circle class="d" cx="{cx}" cy="{cy}" r="215"/><circle class="o thin" cx="{cx}" cy="{cy}" r="46"/>
    <g class="k-shoes"><g transform="rotate({-2.5*m:.2f} {cx} 462)"><path class="b" d="{_band(cx, cy, 196, 164, 112, 248)}"/><path class="o thin" d="{_band(cx, cy, 164, 140, 116, 244)}"/></g>
    <g transform="rotate({2.5*m:.2f} {cx} 462)"><path class="b" d="{_band(cx, cy, 196, 164, -68, 68)}"/><path class="o thin" d="{_band(cx, cy, 164, 140, -64, 64)}"/></g></g>
    <circle class="b" cx="{cx}" cy="104" r="11"/>
    <path class="o thin" d="{_zig(cx-8, 110, 152, 196, 15, 5)}"/><path class="o thin" d="{_zig(cx+8, 110, 348, 196, 15, 5)}"/>
    <rect class="b k-wheelcyl" x="204" y="134" width="92" height="30" rx="9"/><path class="o k-wheelcyl" d="M204 149 H{184-12*m:.1f} M296 149 H{316+12*m:.1f}"/>
    <rect class="b" x="168" y="204" width="158" height="11" rx="3"/>
    <circle class="b" cx="98" cy="{cy}" r="8"/><circle class="b" cx="402" cy="{cy}" r="8"/>
    <rect class="b k-star" x="176" y="452" width="148" height="20" rx="4"/><rect class="b k-star" x="230" y="440" width="22" height="44" rx="3"/>{star}
    <path class="o thin" d="{_zig(168, 500, 332, 500, 13, 5)}"/>
    <g class="k-adjlever"><path class="b" d="M112 366 L138 362 L150 392 L236 432 L244 448 L226 452 L132 408 Z"/><circle class="d" cx="131" cy="380" r="6"/></g>
    <g class="k-pblever"><path class="o" style="stroke-width:13" d="M338 176 C318 240 306 320 318 396"/><circle class="d" cx="338" cy="176" r="6"/></g>
    <path class="b k-guide" d="M338 440 A26 26 0 0 1 390 440 L364 440 Z"/>
    <path class="o thin k-cable" style="stroke-width:3" d="M318 398 C320 426 336 414 364 414 C392 414 396 440 420 470 L470 524"/>
    {lab('Wheel cylinder', 484, 118, 296, 142, 'wheelcyl')}
    {lab('Parking brake', 484, 216, 328, 240, 'pblever')}{lab('lever', 484, 248, k='pblever')}
    {lab('Shoe', 484, 312, 446, 300, 'shoes')}
    {lab('Cable guide', 484, 378, 388, 432, 'guide')}
    {lab('Adjuster lever', 24, 548, k='adjlever')}{lead(108, 522, 172, 410, 'adjlever')}
    {lab('Star wheel', 250, 596, 241, 486, 'star', 'middle')}
    <g class="k-equalizer"><rect class="o thin" x="446" y="446" width="262" height="182" rx="12"/>
    <path class="o thin" style="stroke-width:3" d="M470 524 L500 548 H566 M584 522 L696 498 M584 574 L696 598"/>
    <rect class="b" x="566" y="512" width="18" height="72" rx="4"/>
    {lab('Equalizer', 577, 484, a='middle')}</g>
    '''

# ---------- suspension, steering, wheels ----------
@pic
def susp(m=0):   # m: the wheel rides up over a bump, the arm swings on its bushing and the spring squeezes
    u = 20 * m; up = f'transform="translate(0 {-u:.1f})"'; swing = math.degrees(math.atan2(u, 350))
    return f'''
    <g {up}><rect class="d" x="596" y="178" width="100" height="344" rx="26"/><path class="o thin dash" d="M646 206 V494"/></g>
    <rect class="o" x="40" y="404" width="110" height="86" rx="6"/>{lab('Frame', 95, 456, a='middle', cls='sm')}
    <path class="o k-swaybar" style="stroke-width:10" d="M44 345 H300 L360 {345-u/2:.1f}"/>
    <g class="k-link" transform="translate(0 {-u/2:.1f})"><path class="o" d="M360 345 V430"/><circle class="b" cx="360" cy="345" r="8"/><circle class="b" cx="360" cy="430" r="8"/></g>
    <g class="k-tierod"><path class="o" style="stroke-width:8" d="M266 300 L500 {300-u:.1f}"/><g {up}><rect class="b" x="440" y="290" width="46" height="20" rx="4"/><circle class="b" cx="506" cy="300" r="11"/></g></g>
    <path class="b k-arm" transform="rotate({-swing:.2f} 185 446)" d="M185 424 L520 434 V460 L185 468 Z"/>
    <g class="k-bushing"><circle class="d" cx="185" cy="446" r="24"/><circle class="b" cx="185" cy="446" r="9"/></g>
    <g {up}><path class="b k-knuckle" d="M514 250 H548 L556 318 V382 L550 440 H520 L514 382 Z"/>
    <rect class="b k-hub" x="556" y="318" width="40" height="64" rx="5"/>
    <circle class="b k-balljoint" cx="535" cy="448" r="14"/></g>
    <g transform="rotate(-10 530 262)">
      <rect class="b k-strut" x="525" y="56" width="10" height="90"/>
      <path class="o k-spring" style="stroke-width:7" d="{_zig(530, 64, 530, 140 - u, 9, 44)}"/>
      <g {up}><rect class="b k-strut" x="484" y="138" width="92" height="11" rx="4"/>
      <path class="b k-strut" d="M514 149 H546 V246 L552 262 H508 L514 246 Z"/></g>
      <rect class="b k-mount" x="478" y="34" width="104" height="24" rx="9"/>
    </g>
    {lab('Strut mount', 400, 62, 441, 54, 'mount', 'end')}
    {lab('Coil spring', 400, 126, 448, 112, 'spring', 'end')}
    {lab('Strut', 430, 216, 500, 204, 'strut', 'end')}
    {lab('Outer tie rod end', 250, 290, 438, 300, 'tierod', 'end')}
    {lab('Sway bar', 160, 386, k='swaybar')}
    {lab('End link', 380, 418, 362, 400, 'link')}
    {lab('Knuckle', 480, 372, 516, 364, 'knuckle', 'end')}
    {lab('Lower control arm', 340, 520, 340, 464, 'arm', 'middle')}
    {lab('Bushing', 150, 560, 178, 470, 'bushing', 'middle')}
    {lab('Ball joint', 478, 596, 528, 460, 'balljoint', 'end')}
    {lab('Hub and bearing', 704, 590, k='hub', a='end')}{lead(580, 562, 574, 384, 'hub')}
    '''

@pic
def steering(m=0):   # m: the rack slides and takes both tie rods with it
    cy = 330; sh = 14 * m   # the boots stay on the housing and stretch
    def side(s):   # s = -1 left, 1 right
        X = lambda d: 360 + s*d
        return (f'<path class="d k-boot" d="{_boot(X(150), X(215) + sh, 64, 30, cy, 3)}"/><g transform="translate({sh:.1f} 0)">'
                f'<g class="k-inner"><circle class="o thin dash" cx="{X(168)}" cy="{cy}" r="13"/><path class="o" d="M{X(181)} {cy} H{X(262)}"/></g>'
                f'<g class="k-outer"><rect class="b" x="{min(X(262), X(316))}" y="{cy-12}" width="54" height="24" rx="5"/>'
                f'<circle class="b" cx="{X(322)}" cy="{cy}" r="16"/><circle class="d" cx="{X(322)}" cy="{cy}" r="5"/></g></g>')
    return f'''
    <rect class="b k-rack" x="210" y="{cy-20}" width="300" height="40" rx="8"/>
    <g class="k-rack"><path class="b" d="M262 {cy-20} L246 232 L282 226 L300 {cy-20} Z"/><path class="o" style="stroke-width:9" d="M262 228 L250 168"/></g>
    {side(-1)}{side(1)}
    <g class="k-pump"><rect class="b" x="560" y="92" width="96" height="76" rx="8"/><rect class="w" x="584" y="58" width="48" height="34" rx="5"/>
    <circle class="b" cx="536" cy="130" r="46"/><circle class="o thin" cx="536" cy="130" r="30"/><circle class="d" cx="536" cy="130" r="7"/>
    <path class="o" d="M600 168 C600 250 380 200 296 262 M624 168 C624 282 400 226 300 290"/></g>
    {lab('Power steering pump', 704, 40, k='pump', a='end')}
    {lab('Rack and pinion', 360, 420, 360, 350, 'rack', 'middle')}
    {lab('Inner tie rod end', 150, 500, 192, 344, 'inner', 'middle')}
    {lab('Outer tie rod end', 580, 500, 682, 346, 'outer', 'middle')}
    {lab('Steering shaft', 24, 160, k='rack')}{lead(190, 152, 248, 176, 'rack')}
    {lab('Boot', 528, 262, 528, 304, 'boot', 'middle')}
    '''

@pic
def align():
    cam = f'''<g class="k-camber">{lab('Camber', 125, 80, a='middle', cls='big')}
    <path class="o thin dash" d="M125 150 V452"/><path class="o" d="M40 452 H210"/>
    <rect class="d" x="88" y="196" width="74" height="250" rx="18" transform="rotate(9 125 446)"/>
    {lab('Seen from', 125, 520, a='middle', cls='sm')}{lab('the front', 125, 548, a='middle', cls='sm')}</g>'''
    cas = f'''<g class="k-caster">{lab('Caster', 360, 80, a='middle', cls='big')}
    <circle class="d" cx="360" cy="340" r="108"/><circle class="o thin" cx="360" cy="340" r="62"/>
    <path class="o thin dash" d="M360 150 V452"/><path class="o" d="M262 452 H458"/>
    <path class="o" style="stroke-width:7" d="M388 478 L326 172"/>
    {lab('Steering axis', 360, 584, a='middle', cls='sm')}
    {lab('Seen from', 360, 520, a='middle', cls='sm')}{lab('the side', 360, 548, a='middle', cls='sm')}</g>'''
    toe = f'''<g class="k-toe">{lab('Toe', 595, 80, a='middle', cls='big')}
    <rect class="d" x="518" y="240" width="48" height="160" rx="14" transform="rotate(9 542 320)"/>
    <rect class="d" x="624" y="240" width="48" height="160" rx="14" transform="rotate(-9 648 320)"/>
    <path class="o thin dash" d="M542 196 V444 M648 196 V444"/>
    {arrow(595, 200, 595, 140)}{lab('Front', 608, 176, cls='sm')}
    {lab('Seen from', 595, 520, a='middle', cls='sm')}{lab('above', 595, 548, a='middle', cls='sm')}</g>'''
    return cam + cas + toe + '<path class="o thin" style="stroke:#3A4856" d="M242 120 V580 M478 120 V580"/>'

@pic
def wheelface():
    cx, cy = 262, 330
    lugs = ''.join(f'<circle class="d k-lugs" cx="{x:.1f}" cy="{y:.1f}" r="17"/>' for a in range(90, 450, 72) for x, y in [_pt(cx, cy, 96, a)])
    win = ''.join(f'<path class="d" d="{_band(cx, cy, 186, 132, a - 22, a + 22)}"/>' for a in range(126, 486, 72))
    return f'''
    <circle class="b" cx="{cx}" cy="{cy}" r="222"/><circle class="o thin" cx="{cx}" cy="{cy}" r="202"/>{win}
    <circle class="o thin dash k-pcd" cx="{cx}" cy="{cy}" r="96"/>{lugs}
    <circle class="d k-bore" cx="{cx}" cy="{cy}" r="44"/>
    {lab('Lug holes', 510, 250, 368, 296, 'lugs')}
    {lab('Bolt circle', 510, 340, 357, 344, 'pcd')}
    {lab('Center bore', 510, 430, 296, 358, 'bore')}
    '''

@pic
def offset():
    rim = 'M200 96 V128 H226 L252 150 H428 L454 128 H480 V96'
    return f'''
    <path class="o thin dash" d="M200 100 C140 6 540 6 480 100 M200 540 C140 634 540 634 480 540"/>
    <path class="o" style="stroke-width:10" d="{rim}"/><g transform="translate(0 640) scale(1 -1)"><path class="o" style="stroke-width:10" d="{rim}"/></g>
    <path class="b k-face" d="M400 150 C400 220 386 230 386 262 V300 H416 V262 C416 230 430 220 430 150 Z"/>
    <path class="b k-face" d="M400 490 C400 420 386 410 386 378 V340 H416 V378 C416 410 430 420 430 490 Z"/>
    <path class="o thin dash k-center" d="M340 56 V560"/>
    <g class="k-offset">{dim(340, 320, 386, 320)}{lab('Offset', 324, 329, a='end')}</g>
    <g class="k-tpms"><rect class="b" x="352" y="122" width="56" height="26" rx="6"/><path class="o" style="stroke-width:7" d="M408 140 L452 176"/><circle class="b" cx="456" cy="180" r="7"/></g>
    {lab('TPMS sensor', 520, 70, 404, 126, 'tpms')}
    {lab('Centerline', 300, 236, 340, 228, 'center', 'end')}
    {lab('Mounting face', 300, 440, 386, 372, 'face+offset', 'end')}
    {lab('Inboard', 30, 328, cls='sm')}{lab('Outboard', 700, 328, a='end', cls='sm')}
    '''

@pic
def lugseats():
    def nut(cx, seat, k, name):
        hexl = f'<path class="o thin" d="M{cx-22} 190 V300 M{cx+22} 190 V300"/>'
        return (f'<g class="k-{k}"><rect class="b" x="{cx-52}" y="190" width="104" height="110" rx="6"/>{hexl}{seat}'
                f'{lab(name, cx, 470, a="middle")}</g>')
    con = lambda cx: f'<path class="b" d="M{cx-52} 300 H{cx+52} L{cx+26} 350 H{cx-26} Z"/>'
    ball = lambda cx: f'<path class="b" d="M{cx-52} 300 H{cx+52} Q{cx+50} 342 {cx+24} 350 H{cx-24} Q{cx-50} 342 {cx-52} 300 Z"/>'
    flat = lambda cx: f'<rect class="b" x="{cx-30}" y="314" width="60" height="70"/><rect class="w" x="{cx-70}" y="300" width="140" height="15" rx="3"/>'
    return (lab('Lug nut seats', 360, 100, a='middle', cls='big') + nut(125, con(125), 'conical', 'Conical')
            + nut(360, ball(360), 'ball', 'Ball') + nut(595, flat(595), 'flat', 'Flat with washer')
            + lab('Washer', 595, 430, a='middle', cls='sm'))

MOTION.update({'clutch': ('cycle', 7), 'caliper': ('cycle', 7), 'drum': ('cycle', 7), 'susp': ('cycle', 7), 'steering': ('cycle', 7),
               'autotrans': ('loop', 8), 'driveline': ('loop', 8), 'cvaxle': ('loop', 8), 'brakesys': ('loop', 8)})
WHERE.update({'clutch': 'clutch', 'autotrans': 'trans', 'atfilter': 'trans', 'driveline': 'driveline', 'ujoint': 'driveline',
              'brakesys': 'brakes', 'pads': 'fbrake', 'caliper': 'fbrake', 'drum': 'rbrake', 'susp': 'susp', 'align': 'susp',
              'wheelface': 'wheel', 'offset': 'wheel', 'lugseats': 'wheel'})

SLIDES.update({
 (4, 'Manual transmission and the clutch'): ['clutch:disc+plate+release+pilot+flywheel+fork', 'clutch:slave', 'clutch:disc+plate+release', 'clutch:pilot+flywheel'],
 (4, 'Which bearing contacts the pressure plate?'): ['clutch:release', 'clutch:release+fork', 'clutch:pilot', None],
 (4, 'Gear oil'): ['gearoil:gl4+gl5', 'gearoil:gl5+synchro', 'gearoil:gl4', None],
 (4, 'Automatic transmission'): ['autotrans:converter+flexplate+valvebody+pump', 'autotrans:filter+gasket+cooler', 'atfilter', 'atfilter:body+tube+holes'],
 (4, 'Transmission fluid'): ['atf', 'atf:dexron+typef+atf4+cvt', 'atf:cvt', None, 'autotrans:filter+gasket'],
 (4, 'Drive train'): ['driveline:shaft+ujoints+center+yoke', 'cvaxle:inner+outer+boots', 'driveline:diff+axles', 'driveline:tcase'],
 (4, 'The center support bearing question'): ['driveline:center', 'driveline:center+shaft', 'driveline:ujoints', None],
 (4, 'CV axles and differentials'): ['cvaxle:boots', None, 'driveline:diff', 'ujoint:cap+capdia+snap', 'driveline:diff'],
 (4, 'Brakes: the parts'): ['brakesys:master+booster+lines', 'brakesys:valve+caliper+wheelcyl', 'brakesys:shoes+rotor+drum', 'brakesys:abs+wss'],
 (4, 'Friction material'): ['pads:friction', None, None, 'pads:set'],
 (4, 'Brake fluid: DOT 3 and DOT 4'): ['brakefluid:dot3+dot4', None, 'brakefluid:cap', 'brakefluid:dot4', 'brakefluid:dot3+dot4'],
 (4, 'DOT 5 and DOT 5.1'): ['brakefluid:dot5', None, 'brakefluid:dot51', 'brakefluid:dot5'],
 (4, 'Lines and fittings'): ['flares:double+bubble', 'flares:compression'],
 (4, 'Caliper lubricant'): ['caliper:pins+hardware', None, None, 'caliper:pins'],
 (4, 'Drum brake parts'): ['drum:adjlever+star', 'drum:pblever', 'drum:equalizer', 'drum:guide+cable', 'drum:adjlever+star'],
 (4, 'Related sales on a brake job'): ['caliper:hardware+pins+bolts', 'caliper:rotor', 'pads:set'],
 (4, 'Suspension and steering parts'): ['susp:strut+spring', 'susp:spring', 'susp:arm+balljoint+bushing+swaybar+link', 'steering:inner+outer', 'steering:rack+pump', 'susp:hub'],
 (4, 'Illustration: the lower control arm bushing'): ['susp', 'susp:arm', 'susp:bushing', 'susp:mount+link+balljoint'],
 (4, 'The alignment rule'): ['susp:strut', 'susp:mount', 'align:camber', 'align:caster', 'align:toe', None],
 (4, 'Wheels'): ['wheelface', 'wheelface:lugs+pcd', 'offset:offset', 'lugseats:conical+ball+flat', 'offset:tpms'],
})
