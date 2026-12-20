"""Drawings for episode 5, Wires, cold air and the rest. See art.py for how drawings and SLIDES work."""
import math
from art import pic, lab, dim, arrow, cross, K, SLIDES, MOTION, WHERE, flow

GLASS = 'style="fill:#1C2732"'
GAP = 'stroke:#17202A;stroke-width:5;stroke-dasharray:5 14;stroke-linecap:butt'   # dark gaps marching along a line: something flowing

# ---------- HVAC ----------
def _coil(x, y, w, h, k, upright, name):
    if upright: fins = ''.join(f'<path class="o thin" d="M{xx} {y+14} V{y+h-14}"/>' for xx in range(x+20, x+w-8, 20))
    else: fins = ''.join(f'<path class="o thin" d="M{x+14} {yy} H{x+w-14}"/>' for yy in range(y+22, y+h-8, 22))
    return (f'<g class="k-{k}"><rect class="b" x="{x}" y="{y}" width="{w}" height="{h}" rx="8"/>{fins}'
            f'<rect class="b" style="stroke:none" x="{x+6}" y="{y+h/2-26}" width="{w-12}" height="52"/>{lab(name, x + w/2, y + h/2 + 9, a="middle")}</g>')

def _ac(txv, m=0):   # m: refrigerant goes round the loop
    if txv:
        top = 'M130 220 V110 H215 M275 110 H440 M490 110 H590 V220'
        low = 'M590 440 V480 H400 V510'
        dev = f'''<g class="k-drier"><rect class="b" x="215" y="62" width="60" height="96" rx="14"/><path class="o thin" d="M215 84 H275"/>
        {lab('Receiver-drier', 245, 192, a='middle')}</g>
        <g class="k-txv"><path class="b" d="M440 92 L490 128 V92 L440 128 Z"/><path class="o" d="M465 110 V82"/><path class="b" d="M448 82 A17 14 0 0 1 482 82 Z"/>
        {lab('Expansion valve', 465, 168, a='middle')}</g>'''
        name = ('Expansion', 'valve system')
    else:
        top = 'M130 220 V110 H400 M470 110 H590 V220'
        low = 'M590 440 V480 H500 M440 480 H400 V510'
        dev = f'''<g class="k-orifice"><rect class="b" x="400" y="99" width="70" height="22" rx="4"/><path class="o thin" d="M412 102 L432 110 L412 118 M458 102 L438 110 L458 118"/>
        {lab('Orifice tube', 435, 158, a='middle')}</g>
        <g class="k-accumulator"><rect class="b" x="440" y="440" width="60" height="106" rx="14"/><path class="o thin" d="M440 462 H500"/>
        {lab('Accumulator', 514, 530)}</g>'''
        name = ('Orifice tube', 'system')
    return f'''
    <path class="o k-lines" d="{top} {low} M320 510 V480 H130 V440"/>
    <path class="o" style="{GAP};{flow(m)}" d="{top} {low} M320 510 V480 H130 V440"/>
    {arrow(250, 480, 205, 480, 'lines')}{arrow(310, 110, 355, 110, 'lines')}{arrow(590, 150, 590, 195, 'lines')}
    {_coil(50, 220, 160, 220, 'condenser', False, 'Condenser')}{_coil(510, 220, 160, 220, 'evaporator', True, 'Evaporator')}
    {dev}
    <g class="k-compressor"><rect class="b" x="290" y="510" width="140" height="66" rx="12"/>
    <rect class="b" x="266" y="500" width="24" height="86" rx="4"/><path class="o thin" d="M266 522 H290 M266 543 H290 M266 564 H290"/>
    {lab('Compressor and clutch', 350, 612, a='middle')}</g>
    {lab('High side', 226, 262, cls='sm')}{lab('Low side', 494, 262, cls='sm', a='end')}
    {lab(name[0], 360, 330, a='middle', cls='big')}{lab(name[1], 360, 372, a='middle', cls='big')}
    '''

@pic
def ac_ot(m=0): return _ac(False, m)

@pic
def ac_txv(m=0): return _ac(True, m)

def _cyl(cx, name, k, l1, l2, fit):
    return f'''<g class="k-{k}">
    <g class="k-fittings">{fit}<rect class="b" x="{cx-24}" y="178" width="48" height="30" rx="4"/></g>
    <path class="b" d="M{cx-95} 250 Q{cx-95} 208 {cx-50} 208 H{cx+50} Q{cx+95} 208 {cx+95} 250 V470 Q{cx+95} 500 {cx+65} 500 H{cx-65} Q{cx-95} 500 {cx-95} 470 Z"/>
    {lab(name, cx, 372, a='middle', cls='big')}{lab(l1, cx, 540, a='middle', cls='sm')}{lab(l2, cx, 568, a='middle', cls='sm')}</g>'''

@pic
def refrig():
    f12 = '<rect class="w" x="113" y="130" width="24" height="48"/>' + ''.join(f'<path class="o thin" style="stroke:#2E3C4A" d="M113 {y} L137 {y+5}"/>' for y in range(136, 172, 8))
    f134 = '<rect class="w" x="346" y="128" width="28" height="50" rx="5"/><rect class="b" x="338" y="150" width="44" height="10" rx="3"/>'
    fyf = '<path class="w" d="M576 178 V146 L584 126 H606 L614 146 V178 Z"/><path class="o thin" style="stroke:#2E3C4A" d="M576 150 H614"/><rect class="b" x="568" y="162" width="54" height="8" rx="3"/>'
    return (lab('Each uses different fittings', 360, 72, k='fittings', a='middle')
            + _cyl(125, 'R-12', 'r12', 'Obsolete', '', f12)
            + _cyl(360, 'R-134a', 'r134a', "Most of what's", 'on the road', f134)
            + _cyl(595, 'R-1234yf', 'r1234yf', 'Newer vehicles', '', fyf))

def _bottle(cx, name, k, l1, l2):
    return f'''<g class="k-{k}">
    <rect class="b" x="{cx-22}" y="110" width="44" height="34" rx="5"/>
    <path class="b" d="M{cx-22} 144 H{cx+22} V170 Q{cx+80} 185 {cx+80} 240 V470 Q{cx+80} 490 {cx+60} 490 H{cx-60} Q{cx-80} 490 {cx-80} 470 V240 Q{cx-80} 185 {cx-22} 170 Z"/>
    <rect class="d" x="{cx-80}" y="280" width="160" height="110"/>
    {lab(name, cx, 350, a='middle', cls='big')}{lab(l1, cx, 536, a='middle', cls='sm')}{lab(l2, cx, 564, a='middle', cls='sm')}</g>'''

@pic
def acoil():
    return (lab('Compressor oil has to match the system', 360, 68, a='middle')
            + _bottle(125, 'PAG', 'pag', 'Most R-134a', 'systems')
            + _bottle(360, 'Mineral', 'mineral', 'R-12', '')
            + _bottle(595, 'POE', 'poe', 'Hybrid and electric', 'compressors'))

# ---------- electrical ----------
def _blade(cx, base, bw, bh, lw, lh, gap):
    top = base - lh - bh
    return (f'<rect class="b" x="{cx-gap/2-lw/2}" y="{base-lh-4}" width="{lw}" height="{lh+4}"/><rect class="b" x="{cx+gap/2-lw/2}" y="{base-lh-4}" width="{lw}" height="{lh+4}"/>'
            f'<rect class="w" x="{cx-bw/2}" y="{top}" width="{bw}" height="{bh}" rx="6"/>'
            f'<path class="o thin" style="stroke:#2E3C4A" d="M{cx-gap/2} {base-lh} V{top+bh*.5} Q{cx} {top+bh*.12} {cx+gap/2} {top+bh*.5} V{base-lh}"/>')

@pic
def fuses():
    return f'''<g class="k-types">{lab('Fuse types', 40, 62)}
    {_blade(95, 240, 100, 78, 20, 52, 56)}{lab('Maxi', 95, 290, a='middle')}
    {_blade(235, 240, 66, 52, 13, 44, 36)}{lab('ATO or ATC', 235, 290, a='middle')}
    {_blade(360, 240, 44, 36, 9, 30, 26)}{lab('Mini', 360, 290, a='middle')}
    {_blade(470, 240, 44, 30, 9, 8, 26)}{lab('Low-profile', 470, 286, a='middle', cls='sm')}{lab('mini', 470, 312, a='middle', cls='sm')}
    <rect class="b" x="584" y="226" width="14" height="14"/><rect class="b" x="622" y="226" width="14" height="14"/>
    <rect class="w" x="574" y="130" width="72" height="100" rx="6"/><rect class="d" x="586" y="142" width="48" height="30" rx="4"/>
    {lab('Cartridge', 610, 290, a='middle')}</g>
    <g class="k-relay"><rect class="b" x="120" y="390" width="120" height="100" rx="8"/>
    {''.join(f'<rect class="b" x="{x}" y="490" width="10" height="32"/>' for x in (136, 164, 192, 216))}
    {lab('Relay', 180, 572, a='middle')}</g>
    <g class="k-link"><rect class="b" x="372" y="442" width="308" height="16" rx="8"/><rect class="d" x="440" y="432" width="170" height="36" rx="12"/>
    <circle class="b" cx="358" cy="450" r="17"/><circle class="d" cx="358" cy="450" r="6"/>
    {lab('Fusible link', 525, 572, a='middle')}</g>
    '''

def _gnd(x, y, k=''):
    return f'<path class="o {K(k)}" d="M{x} {y} V{y+16} M{x-24} {y+16} H{x+24} M{x-15} {y+28} H{x+15} M{x-6} {y+40} H{x+6}"/>'

@pic
def short(m=0):   # m: current runs through the fuse to the device, and down the short to ground
    return f'''
    <g class="k-wire"><path class="o" d="M105 250 V150 H250 M330 150 H560 V262"/>{lab('Wiring', 495, 126, a='middle')}</g>
    <path class="o" style="{GAP};{flow(m)}" d="M105 250 V150 H250 M330 150 H560 V262"/>
    <path class="o" d="M105 400 V470 M560 338 V470"/>{_gnd(105, 470)}{_gnd(560, 470)}
    <rect class="b" x="60" y="250" width="90" height="150" rx="8"/>{lab('+', 105, 292, a='middle', cls='big')}{lab('&#8722;', 105, 388, a='middle', cls='big')}
    {lab('Battery', 166, 334)}
    <g class="k-fuse"><rect class="w" x="250" y="128" width="80" height="44" rx="8"/>
    <path class="o thin" style="stroke:#2E3C4A;stroke-width:3" d="M262 150 H280 M300 150 H318 M284 140 L290 150 L284 160 M296 140 L290 150"/>
    {lab('Fuse', 290, 106, a='middle')}</g>
    <circle class="b" cx="560" cy="300" r="38"/><path class="o thin" d="M534 274 L586 326 M586 274 L534 326"/>{lab('Device', 610, 309)}
    <g class="k-short"><path class="o" d="M430 150 V196 L410 232 L450 272 L430 308 V360"/>{_gnd(430, 360)}
    <path class="o" style="{GAP};{flow(m)}" d="M430 158 V196 L410 232 L450 272 L430 308 V360"/>
    <circle class="dot" cx="430" cy="150" r="8"/>{lab('Short to ground', 394, 262, a='end')}</g>
    '''

def _strands(cx, cy, core, sr):
    d = sr * 2; out = ''
    for j in range(-6, 7):
        for i in range(-6, 7):
            x, y = d * (i + j / 2), d * j * math.sqrt(3) / 2
            if math.hypot(x, y) <= core - sr + .6: out += f'<circle class="w thin" cx="{cx+x:.1f}" cy="{cy+y:.1f}" r="{sr-1}"/>'
    return out

@pic
def wire():
    return f'''
    <g class="k-w18"><circle class="d" cx="190" cy="280" r="46"/><circle class="b thin" cx="190" cy="280" r="31"/>{_strands(190, 280, 30, 9.9)}
    {lab('18 gauge', 190, 462, a='middle', cls='big')}</g>
    <g class="k-w10"><circle class="d" cx="490" cy="280" r="104"/><circle class="b thin" cx="490" cy="280" r="77"/>{_strands(490, 280, 76, 9.9)}
    {lab('10 gauge', 490, 462, a='middle', cls='big')}</g>
    {lab('Lower number, bigger wire', 360, 560, a='middle', k='w10')}
    '''

def _fil(cx, y, w):
    n = 6; s = 2 * w / n
    return f'<path class="o thin" d="M{cx-w} {y} ' + ' '.join(f'l{s/2:.1f} {-7 if i % 2 == 0 else 7} l{s/2:.1f} {7 if i % 2 == 0 else -7}' for i in range(n)) + '"/>'

def _bayonet(cx, k, two, name, desc):
    globe = f'<path class="o" {GLASS} d="M{cx-30} 300 C{cx-30} 280 {cx-62} 268 {cx-62} 228 A62 62 0 1 1 {cx+62} 228 C{cx+62} 268 {cx+30} 280 {cx+30} 300 Z"/>'
    if two:
        fil = (f'<path class="o thin" d="M{cx-24} 300 V222 M{cx+24} 300 V222 M{cx-12} 300 V256 M{cx+12} 300 V256"/>' + _fil(cx, 222, 24) + _fil(cx, 256, 12))
        pins = f'<rect class="b" x="{cx-44}" y="336" width="12" height="11"/><rect class="b" x="{cx+32}" y="358" width="12" height="11"/>'
        con = f'<ellipse class="w" cx="{cx-14}" cy="401" rx="9" ry="6"/><ellipse class="w" cx="{cx+14}" cy="401" rx="9" ry="6"/>'
    else:
        fil = f'<path class="o thin" d="M{cx-22} 300 V236 M{cx+22} 300 V236"/>' + _fil(cx, 236, 22)
        pins = f'<rect class="b" x="{cx-44}" y="347" width="12" height="11"/><rect class="b" x="{cx+32}" y="347" width="12" height="11"/>'
        con = f'<ellipse class="w" cx="{cx}" cy="401" rx="11" ry="7"/>'
    return f'''<g class="k-{k}">{globe}{fil}{pins}{con}<rect class="b" x="{cx-34}" y="300" width="68" height="98" rx="5"/>
    {lab(name, cx, 470, a='middle', cls='big')}{lab(desc, cx, 502, a='middle', cls='sm')}</g>'''

@pic
def bulbs():
    w, c = 440, 595
    return f'''{_bayonet(105, '1157', True, '1157', 'Dual filament')}{_bayonet(285, '1156', False, '1156', 'Single filament')}
    <g class="k-194"><path class="o" {GLASS} d="M{w-21} 352 V268 A21 21 0 0 1 {w+21} 268 V352 Z"/>
    <path class="o thin" d="M{w-10} 398 V292 M{w+10} 398 V292"/>{_fil(w, 292, 10)}
    <rect class="o" {GLASS} x="{w-21}" y="352" width="42" height="46" rx="3"/>
    {lab('194', w, 470, a='middle', cls='big')}{lab('Wedge', w, 502, a='middle', cls='sm')}</g>
    <g class="k-capsule"><path class="o" {GLASS} d="M{c-16} 292 V206 A16 16 0 0 1 {c+16} 206 V292 Z"/>
    <path class="o thin" d="M{c-8} 292 V246 M{c+8} 292 V246"/>{_fil(c, 246, 8)}
    <rect class="b" x="{c-44}" y="290" width="88" height="18" rx="4"/><rect class="b" x="{c-28}" y="308" width="56" height="42"/>
    <rect class="b" x="{c-28}" y="350" width="78" height="48" rx="6"/><path class="o thin" d="M{c+50} 366 H{c+28} M{c+50} 382 H{c+28}"/>
    {lab('9006 or H11', c, 470, a='middle', cls='big')}{lab('Halogen capsule', c, 502, a='middle', cls='sm')}</g>
    '''

# ---------- battery, charging, starting ----------
def _battery(agm):
    badge = f'<g class="k-agm"><rect class="b" x="456" y="232" width="100" height="42" rx="8"/>{lab("AGM", 506, 267, a="middle", cls="big")}</g>' if agm else ''
    return f'''
    <rect class="b" x="80" y="500" width="610" height="14" rx="3"/>
    <g class="k-holddown"><path class="b" d="M610 448 L672 476 V500 H610 Z"/><path class="o" d="M654 462 V512"/><rect class="w" x="641" y="446" width="26" height="13" rx="3"/>
    {lab('Hold-down', 628, 594, 652, 492, a='middle')}</g>
    <g class="k-posts"><rect class="w" x="172" y="138" width="40" height="36" rx="5"/><rect class="w" x="508" y="138" width="40" height="36" rx="5"/>
    {lab('+', 192, 124, a='middle', cls='big')}{lab('&#8722;', 528, 124, a='middle', cls='big')}
    <path class="lead" d="M300 108 L218 150 M420 108 L502 150"/>{lab('Posts', 360, 118, a='middle')}</g>
    <g class="k-case"><rect class="b" x="110" y="205" width="500" height="295" rx="6"/><rect class="b" x="100" y="172" width="520" height="35" rx="6"/>
    {dim(110, 546, 610, 546)}{dim(60, 172, 60, 500)}{lab('Case dimensions', 300, 594, a='middle')}</g>
    <rect class="d" x="150" y="224" width="420" height="258" rx="8"/><path class="o thin" style="stroke:#3D4B59" d="M170 312 H550 M170 396 H550"/>
    <g class="k-cca">{lab('CCA', 172, 270, cls='big')}{lab('0&#176;F, 30 seconds, at least 7.2 volts', 172, 299, cls='sm')}</g>
    <g class="k-ca">{lab('CA or MCA', 172, 354, cls='big')}{lab('Same test at 32&#176;F', 172, 383, cls='sm')}</g>
    <g class="k-rc">{lab('Reserve capacity', 172, 438, cls='big')}{lab('25 amp load down to 10.5 volts', 172, 467, cls='sm')}</g>
    {badge}'''

@pic
def battery(): return _battery(False)

@pic
def battery_agm(): return _battery(True)

@pic
def soc():
    rows = ''
    for i, (v, p, k) in enumerate((('12.6', 100, 'v126'), ('12.4', 75, 'v124'), ('12.2', 50, 'v122'), ('12.0', 25, 'v120'))):
        y = 96 + 70 * i; e = 235 + p * 2.8
        rows += (f'<g class="k-{k}">{lab(v + " volts", 40, y + 36, cls="big")}<rect class="b" x="235" y="{y}" width="{p*2.8:.0f}" height="46" rx="5"/>'
                 + lab('Fully charged' if p == 100 else f'{p}%', e + 13, y + 33) + '</g>')
    return f'''{lab('Open circuit voltage', 40, 62)}{rows}
    <path class="o thin" style="stroke:#3D4B59" d="M40 394 H680"/>
    <g class="k-sg">{lab('Specific gravity at full charge', 40, 442)}{lab('about 1.265', 680, 444, a='end', cls='big')}</g>
    <g class="k-load">{lab('Load test', 40, 512, cls='big')}{lab('Half the CCA rating for 15 seconds', 40, 546, cls='sm')}
    {lab('Must stay above 9.6 volts at 70&#176;F', 40, 576, cls='sm')}{lab('Charge the battery first', 40, 606, cls='sm')}</g>
    '''

@pic
def charging(m=0):   # m: the starter throws its pinion gear out
    vents = ''.join(f'<path class="o thin" d="M{x} 160 V250"/>' for x in (150, 168, 186, 204, 238, 256, 274, 292))
    teeth = ''.join(f'<path class="o thin" style="stroke:#2E3C4A" d="M290 {y} H330"/>' for y in range(528, 576, 8))
    return f'''
    <g class="k-alt">{lab('Alternator', 40, 72, cls='big')}
    <rect class="b" x="240" y="84" width="44" height="30" rx="8"/><rect class="b" x="240" y="296" width="44" height="30" rx="8"/>
    <circle class="d thin" cx="262" cy="98" r="7"/><circle class="d thin" cx="262" cy="312" r="7"/>
    <rect class="w" x="94" y="150" width="38" height="12"/><rect class="b" x="106" y="143" width="12" height="26" rx="2"/>
    <rect class="b" x="130" y="115" width="92" height="180" rx="26"/><rect class="b" x="214" y="108" width="92" height="194" rx="26"/>{vents}
    <rect class="b" x="306" y="196" width="18" height="18"/>
    <g class="k-pulley"><rect class="b" x="322" y="160" width="32" height="90" rx="4"/>{''.join(f'<path class="o thin" d="M322 {y} H354"/>' for y in range(172, 244, 11))}
    {lab('Pulley', 404, 214, 356, 205)}</g>
    <g class="k-regulator"><rect class="b" x="102" y="226" width="30" height="58" rx="4"/>{lab('Voltage regulator', 132, 374, 117, 288, a='middle')}</g></g>
    <g class="k-starter">{lab('Starter', 680, 428, a='end', cls='big')}
    <rect class="b" x="330" y="486" width="74" height="112" rx="10"/>
    <rect class="b" x="400" y="500" width="220" height="90" rx="14"/><path class="o thin" d="M596 502 V588"/>
    <rect class="w" x="588" y="456" width="24" height="9"/><rect class="w" x="588" y="478" width="24" height="9"/>
    <rect class="b" x="430" y="446" width="160" height="52" rx="10"/>{lab('Solenoid', 410, 452, 432, 468, a='end')}
    <rect class="b k-pinion" x="{308 - 44*m:.1f}" y="538" width="{22 + 44*m:.1f}" height="20"/>
    <g class="k-pinion"><g transform="translate({-44*m:.1f} 0)"><rect class="w" x="290" y="520" width="40" height="56" rx="3"/>{teeth}</g>{lab('Pinion gear', 236, 556, a='end')}</g></g>
    '''

@pic
def hv():
    return f'''{lab('High-voltage cable is orange', 360, 96, a='middle', cls='big')}
    <rect class="w" x="34" y="405" width="40" height="30" rx="4"/>
    <path class="o" style="stroke:#F28C28;stroke-width:36" d="M80 420 C230 420 220 230 370 230 S520 310 600 310"/>
    <path class="o thin" style="stroke:#FFC27A;stroke-width:3" d="M80 410 C222 410 212 220 370 220 S520 300 600 300"/>
    <rect class="b" x="588" y="268" width="92" height="84" rx="10"/><path class="o thin" d="M612 268 V352"/>
    <path class="b" d="M360 440 L420 544 H300 Z"/><path class="w thin" d="M366 462 L344 506 H360 L352 532 L378 492 H362 Z"/>
    {lab('Not a DIY item', 360, 596, a='middle')}'''

# ---------- miscellaneous ----------
def _hex(cx, cy, r, n=0, text=''):
    pts = ' '.join(f'{cx + r*math.cos(math.radians(a)):.1f},{cy + r*math.sin(math.radians(a)):.1f}' for a in range(0, 360, 60))
    marks = ''.join(f'<path class="o" style="stroke-width:6" d="M{cx + r*.36*math.cos(t):.1f} {cy + r*.36*math.sin(t):.1f} L{cx + r*.7*math.cos(t):.1f} {cy + r*.7*math.sin(t):.1f}"/>'
                    for t in (math.radians(-90 + i * 360 / n) for i in range(n)))
    return (f'<polygon class="b" points="{pts}"/><circle class="o thin" cx="{cx}" cy="{cy}" r="{r*.83:.1f}"/>{marks}'
            + (lab(text, cx, cy + 14, a='middle', cls='big') if text else ''))

@pic
def grades():
    sae = ''.join(f'<g class="k-{k}">{_hex(cx, 150, 64, n)}{lab(g, cx, 262, a="middle", cls="big")}{lab(m, cx, 292, a="middle", cls="sm")}</g>'
                  for cx, n, k, g, m in ((125, 0, 'g2', 'Grade 2', 'No marks'), (360, 3, 'g5', 'Grade 5', 'Three lines'), (595, 6, 'g8', 'Grade 8', 'Six lines')))
    met = ''.join(_hex(cx, 452, 60, 0, t) for cx, t in ((125, '8.8'), (360, '10.9'), (595, '12.9')))
    return f'''{lab('SAE grades: radial lines on the head', 360, 56, a='middle')}{sae}
    <g class="k-metric">{lab('Metric bolts: stamped with a number', 360, 368, a='middle')}{met}{lab('Higher is stronger', 360, 566, a='middle')}</g>'''

def _bolt(x, cy, hw, hh, L, D, n):
    s = x + hw; p = L / n
    th = ''.join(f'<path class="o thin k-pitch" d="M{s + p*i + 2:.1f} {cy - D/2} L{s + p*i + p*.6:.1f} {cy + D/2}"/>' for i in range(n))
    return (f'<rect class="b" x="{x}" y="{cy - hh/2}" width="{hw}" height="{hh}" rx="5"/><path class="o thin" d="M{x} {cy - hh/4} H{s} M{x} {cy + hh/4} H{s}"/>'
            f'<path class="b" d="M{s} {cy - D/2} H{s + L - 8} L{s + L} {cy - D/2 + 8} V{cy + D/2 - 8} L{s + L - 8} {cy + D/2} H{s} Z"/>{th}')

@pic
def bolt():
    return f'''
    <g class="k-sae">{_bolt(36, 170, 54, 130, 229, 86, 16)}{dim(338, 127, 338, 213)}{dim(90, 262, 319, 262)}
    {lab('SAE', 371, 62, cls='sm')}{lab('3/8-16 &#215; 1', 371, 104, cls='big')}{lab('3/8 inch diameter', 371, 146)}
    {lab('16 threads per inch', 371, 182, k='pitch')}{lab('1 inch long', 371, 218)}</g>
    <path class="o thin" style="stroke:#3D4B59" d="M40 322 H680"/>
    <g class="k-metric">{_bolt(36, 474, 58, 150, 270, 90, 20)}{dim(382, 429, 382, 519)}{dim(94, 580, 364, 580)}{dim(202, 412, 215.5, 412, 'pitch')}
    {lab('Metric', 402, 372, cls='sm')}{lab('M10-1.5 &#215; 30', 402, 414, cls='big')}{lab('10 mm diameter', 402, 456)}
    {lab('1.5 mm between threads', 402, 492, k='pitch')}{lab('30 mm long', 402, 528)}</g>
    '''

def _ticks(x1, x2, y1, y2, step=12):
    return ''.join(f'<path class="o thin" d="M{x} {y1} L{x+5} {y2}"/>' for x in range(x1 + 5, x2 - 4, step))

@pic
def fittings():
    npt = ''.join(f'<path class="o thin" d="M{x} {86 + (x-100)*14/150:.1f} L{x+6} {174 - (x-100)*14/150:.1f}"/>' for x in range(108, 246, 13))
    def nut(x1, x2, lip, cy):   # tube nut seen in section: a wall above and below the tube with an inward lip at the back
        return (f'<rect class="b" x="{x1}" y="{cy-54}" width="{x2-x1}" height="18"/><rect class="b" x="{x1}" y="{cy+36}" width="{x2-x1}" height="18"/>'
                f'<rect class="b" x="{x1}" y="{cy-36}" width="{lip}" height="20"/><rect class="b" x="{x1}" y="{cy+16}" width="{lip}" height="20"/>')
    return f'''
    <g class="k-npt"><rect class="b" x="50" y="72" width="50" height="116" rx="4"/><path class="o thin" d="M50 101 H100 M50 159 H100"/>
    <path class="b" d="M100 86 L250 100 V160 L100 174 Z"/>{npt}<path class="o thin dash" d="M100 84 H290 M100 176 H290"/>
    {lab('NPT', 180, 240, a='middle', cls='big')}{lab('Tapered. Seals on the threads', 180, 270, a='middle', cls='sm')}</g>
    <g class="k-inverted"><path class="b" d="M500 62 H690 V198 H500 V170 H640 V90 H500 Z"/><path class="b" d="M640 104 L612 121 V139 L640 156 Z"/>
    <rect class="b" x="440" y="76" width="60" height="37" rx="3"/><rect class="b" x="440" y="147" width="60" height="37" rx="3"/>
    <rect class="b" x="500" y="93" width="96" height="20"/><rect class="b" x="500" y="147" width="96" height="20"/>{_ticks(500, 596, 93, 113)}{_ticks(500, 596, 147, 167)}
    <path class="o" d="M385 118 H603 L631 101 M385 142 H603 L631 159"/>
    {lab('Inverted flare', 540, 240, a='middle', cls='big')}{lab('Seals on the flare', 540, 270, a='middle', cls='sm')}</g>
    <g class="k-an"><rect class="b" x="262" y="392" width="68" height="96" rx="4"/><path class="o thin" d="M262 416 H330 M262 464 H330"/>
    <rect class="b" x="212" y="410" width="50" height="60"/>{_ticks(212, 262, 410, 470)}<path class="b" d="M212 410 L188 428 V452 L212 470 Z"/>
    {nut(120, 258, 20, 440)}<rect class="w" x="142" y="408" width="36" height="16"/><rect class="w" x="142" y="456" width="36" height="16"/>
    <path class="o" d="M40 428 H180 L205 409 M40 452 H180 L205 471"/>
    {lab('AN or JIC', 180, 550, a='middle', cls='big')}{lab('37 degree flare', 180, 580, a='middle', cls='sm')}</g>
    <g class="k-compression"><rect class="b" x="610" y="392" width="80" height="96" rx="4"/><path class="o thin" d="M610 416 H690 M610 464 H690"/>
    <rect class="b" x="556" y="408" width="54" height="64"/>{_ticks(556, 610, 408, 472)}
    {nut(470, 604, 26, 440)}<path class="w" d="M514 426 L523 410 H545 L554 426 Z"/><path class="w" d="M514 454 L523 470 H545 L554 454 Z"/>
    <path class="o" d="M385 428 H556 M385 452 H556"/>
    {lab('Compression', 540, 550, a='middle', cls='big')}{lab('Low pressure only', 540, 580, a='middle', cls='sm')}</g>
    '''

@pic
def hosesize():
    return f'''
    <circle class="d" cx="200" cy="300" r="165"/><circle class="o thin dash" cx="200" cy="300" r="138"/>
    <circle class="o" style="fill:#17202A" cx="200" cy="300" r="110"/>
    <g class="k-id">{dim(90, 300, 310, 300)}{lab('1/2 inch inside', 200, 282, a='middle')}
    {lab('Sized by', 395, 170, cls='big')}{lab('inside diameter', 395, 212, cls='big')}</g>
    <g class="k-wall">{dim(310, 300, 365, 300)}{lab('1/8 inch wall', 385, 309)}</g>
    <g class="k-od"><path class="o thin dash" d="M35 300 V524 M365 300 V524"/>{dim(35, 514, 365, 514)}{lab('3/4 inch outside', 200, 556, a='middle')}</g>
    '''

def _ribs(x0, n, pitch, y, tip, a, b, rev=False):
    """points along the rib side of a belt: flat at y between ribs, each rib down to tip"""
    pts = []
    for i in range(n):
        xs = x0 + pitch * i
        pts += [(xs + a, y), (xs + b, tip), (xs + pitch - b, tip), (xs + pitch - a, y)]
    if rev: pts = pts[::-1]
    return ' '.join(f'L{x} {yy}' for x, yy in pts)

@pic
def belts():
    return f'''
    <path class="b" d="M60 130 H120 L150 250 H190 L220 130 H280 V290 H60 Z"/>
    <g class="k-v"><path class="d" d="M117 118 H223 L196.5 224 H143.5 Z"/>
    {lab('V-belt', 170, 345, a='middle', cls='big')}{lab('Rides on the side walls', 170, 375, a='middle', cls='sm')}</g>
    <path class="b" d="M380 152 {_ribs(400, 6, 40, 152, 190, 3, 13)} L660 152 V280 H380 Z"/>
    <g class="k-serp"><path class="d" d="M400 112 H640 V144 {_ribs(400, 6, 40, 144, 182, 6, 15, True)} L400 144 Z"/>
    {lab('Serpentine belt', 520, 345, a='middle', cls='big')}{lab('6K885: 6 ribs, 88.5 inches', 520, 375, a='middle', cls='sm')}</g>
    <g class="k-wear"><path class="d" d="M110 440 H290 V464 {_ribs(110, 3, 60, 464, 512, 8, 20, True)} L110 464 Z"/>
    <path class="d" d="M430 440 H610 V464 {_ribs(430, 3, 60, 464, 500, 17, 27, True)} L430 464 Z"/>
    <path class="o thin dash" d="M610 464 {_ribs(430, 3, 60, 464, 512, 8, 20, True)} L430 464"/>
    {lab('New ribs', 200, 560, a='middle')}{lab('Worn ribs', 520, 560, a='middle')}{lab('Wear is rib material loss, not cracks', 360, 604, a='middle', cls='sm')}</g>
    '''

def _beltpath(P):
    """Belt around pulleys P = [(x, y, r, side)] in travel order. side 1 = ribbed side (pulley inside the loop), -1 = back side."""
    n = len(P); T = []
    for i in range(n):
        x1, y1, r1, s1 = P[i]; x2, y2, r2, s2 = P[(i + 1) % n]
        R1, R2 = r1 * s1, r2 * s2; dx, dy = x2 - x1, y2 - y1; phi = math.atan2(dy, dx)
        for sg in (1, -1):
            th = phi + sg * math.acos((R1 - R2) / math.hypot(dx, dy))
            if -math.sin(th) * dx + math.cos(th) * dy > 0: break
        T.append(((x1 + R1 * math.cos(th), y1 + R1 * math.sin(th)), (x2 + R2 * math.cos(th), y2 + R2 * math.sin(th)), th))
    d = f'M{T[0][0][0]:.1f} {T[0][0][1]:.1f}'
    for i in range(n):
        j = (i + 1) % n; r, s = P[j][2], P[j][3]
        turn = ((T[j][2] - T[i][2]) * s) % (2 * math.pi)
        d += f' L{T[i][1][0]:.1f} {T[i][1][1]:.1f} A{r} {r} 0 {int(turn > math.pi)} {int(s > 0)} {T[j][0][0]:.1f} {T[j][0][1]:.1f}'
    return d

@pic
def beltdrive(m=0):   # m: the belt runs round the pulleys
    crank, tens, alt, idler, ps, ac = (330, 500, 64, 1), (188, 335, 32, -1), (150, 150, 38, 1), (345, 225, 34, -1), (540, 140, 46, 1), (575, 410, 52, 1)
    def pulley(p, k=''):
        return f'<g class="{K(k)}"><circle class="b" cx="{p[0]}" cy="{p[1]}" r="{p[2]}"/><circle class="d thin" cx="{p[0]}" cy="{p[1]}" r="{max(7, p[2]*.22):.0f}"/></g>'
    return f'''
    <g class="k-tensioner"><path class="o" style="stroke-width:16" d="M188 335 L112 408"/><circle class="b" cx="112" cy="408" r="15"/></g>
    {pulley(crank, 'crank')}{pulley(alt, 'acc')}{pulley(ps, 'acc')}{pulley(ac, 'acc')}{pulley(tens, 'tensioner')}{pulley(idler, 'idler')}
    <path class="o k-belt" style="stroke-width:9" d="{_beltpath([crank, tens, alt, idler, ps, ac])}"/>
    <path class="o" style="stroke:#17202A;stroke-width:10;stroke-dasharray:4 15;stroke-linecap:butt;{flow(m)}" d="{_beltpath([crank, tens, alt, idler, ps, ac])}"/>
    {lab('Crank', 330, 600, a='middle', k='crank')}{lab('Alternator', 150, 86, a='middle', k='acc')}{lab('Power steering', 540, 68, a='middle', k='acc')}
    {lab('A/C', 646, 420, k='acc')}{lab('Tensioner', 138, 296, 162, 316, 'tensioner', a='end')}{lab('Idler pulley', 345, 160, a='middle', k='idler')}
    '''

@pic
def refinish():
    hatch = ''.join(f'<path class="o thin" style="stroke:#55636F" d="M{x} 520 l22 -34"/>' for x in range(56, 450, 34))
    return f'''
    <path class="b" d="M40 300 H140 Q255 420 370 300 H460 V520 H40 Z"/>{hatch}{lab('Metal', 500, 470, 460, 460)}
    <g class="k-filler"><path class="w" d="M140 300 Q255 420 370 300 Z"/>{lab('Body filler', 500, 400, 310, 334)}</g>
    <g class="k-primer"><rect class="b" x="40" y="250" width="420" height="50"/>{lab('Primer', 500, 286, 460, 276)}</g>
    <g class="k-sealer"><rect class="d" x="40" y="210" width="420" height="40"/>{lab('Sealer', 500, 240, 460, 231)}</g>
    <g class="k-base"><rect class="w" x="40" y="160" width="420" height="50"/>{lab('Base coat', 500, 194, 460, 185)}</g>
    <g class="k-clear"><rect class="o" style="fill:rgba(255,255,255,.07)" x="40" y="110" width="420" height="50"/>{lab('Clear coat', 500, 144, 460, 135)}</g>
    '''

MOTION.update({'ac-ot': ('loop', 8), 'ac-txv': ('loop', 8), 'short': ('loop', 8), 'beltdrive': ('loop', 8), 'charging': ('cycle', 7)})
WHERE.update({'ac-ot': 'ac', 'ac-txv': 'ac', 'bulbs': 'bulbs', 'battery': 'battery', 'battery-agm': 'battery', 'charging': 'charging',
              'belts': 'belt', 'beltdrive': 'belt'})

SLIDES.update({
 (5, 'HVAC: two system designs'): ['ac-ot', 'ac-ot:accumulator+orifice', 'ac-txv:drier+txv', None],
 (5, 'Refrigerants'): ['refrig:r12', 'refrig:r134a', 'refrig:r1234yf', 'refrig:fittings', 'refrig'],
 (5, 'Compressor oil'): ['acoil:pag', 'acoil:mineral', 'acoil:poe', None],
 (5, 'Related sales on a compressor'): ['ac-ot:accumulator', 'ac-ot:orifice', 'ac-ot:lines', 'ac-ot:accumulator', 'ac-ot:compressor'],
 (5, 'Electrical: fuses'): ['fuses', 'fuses:types', 'short:fuse+wire', 'short:short', None],
 (5, 'Wire gauge'): ['wire', 'wire:w10', 'wire:w10+w18', 'wire:w10'],
 (5, 'Bulbs'): ['bulbs:1157', 'bulbs:1156', 'bulbs:194', 'bulbs:capsule', None],
 (5, 'The point-of-sale rule'): 'module:pcm',
 (5, 'Battery ratings'): ['battery:cca', 'battery:ca', 'battery:rc'],
 (5, 'Group size'): ['battery:case+posts', 'battery:posts', 'battery:cca'],
 (5, 'Voltage numbers'): ['soc:v126', 'soc:v124+v122+v120', 'soc:sg', 'soc:load', None],
 (5, 'AGM batteries'): 'battery-agm:agm',
 (5, 'Two Specialist A and B questions'): ['battery:holddown', 'charging:regulator', 'battery:holddown', 'battery'],
 (5, 'Charging and starting'): ['charging:alt', 'charging:pulley', 'charging:starter+pinion', 'charging:alt+starter', 'battery:posts+holddown', 'hv'],
 (5, 'Fastener grades'): ['grades:g2', 'grades:g5', 'grades:g8', 'grades:metric', 'grades'],
 (5, 'Fastener callouts'): ['bolt:sae', None, 'bolt:metric', None, 'bolt:pitch', 'bolt:sae+metric'],
 (5, 'Fittings'): ['fittings:npt', 'fittings:inverted', 'fittings:an', 'fittings:compression'],
 (5, 'Hose'): ['hosesize:id', 'hosesize:od+wall+id', 'hosesize', None, None],
 (5, 'Belts'): ['belts:v', 'belts:serp', None, 'belts:wear', 'beltdrive:tensioner+idler'],
 (5, 'Body and refinish'): ['refinish:primer+sealer+base+clear', 'refinish:filler', 'refinish', None],
})
