"""Drawings for episode 3, Under the hood. See art.py for how drawings and SLIDES work."""
import math
from art import pic, lab, dim, arrow, cross, K, SLIDES, MOTION, WHERE, flow

# Motion marks. GAS = light dashes inside a thick hose or pipe, GAP = dark gaps marching along a thin line.
GAS = 'stroke-width:3;stroke:#D5DCE3;stroke-dasharray:10 9'
GAP = 'stroke:#17202A;stroke-width:5;stroke-dasharray:5 14;stroke-linecap:butt'
def _spark(x, y):
    return f'<path d="M{x-5} {y} l6 6 l-6 5 l6 6" fill="none" stroke="#F1D48A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'

@pic
def sparkplug(m=0):
    x = 230
    threads = ''.join(f'<path class="o thin k-threads" d="M196 {y} L264 {y+8}"/>' for y in range(342, 492, 14))
    ribs = ''.join(f'<path class="o thin" style="stroke:#8793A0" d="M204 {y} H256"/>' for y in range(100, 226, 25))
    return f'''
    <rect class="b k-terminal" x="214" y="36" width="32" height="36" rx="6"/>
    <path class="w k-insulator" d="M206 72 H254 L256 236 L262 262 H198 L204 236 Z"/>{ribs}
    <path class="b k-shell" d="M176 262 H284 L292 274 V306 L284 318 H176 L168 306 V274 Z"/>
    <path class="o thin k-shell" d="M202 262 V318 M258 262 V318"/>
    <rect class="b k-shell" x="178" y="318" width="104" height="14" rx="3"/>
    <rect class="b k-threads" x="196" y="332" width="68" height="168"/>{threads}
    <path class="w k-insulator" d="M214 500 L222 530 H238 L246 500 Z"/>
    <rect class="b k-electrode k-center" x="225" y="528" width="10" height="20"/>
    <path class="o k-electrode k-ground" style="stroke-width:10" d="M259 502 V568 H222"/>
    {dim(300, 332, 300, 500, 'threads')}{lab('Reach', 320, 425, k='threads')}
    {dim(196, 606, 264, 606, 'threads')}{lab('Thread diameter', 282, 615, k='threads')}
    {lab('Terminal', 330, 62, 246, 54, 'terminal')}
    {lab('Insulator', 330, 160, 256, 151, 'insulator')}
    {lab('Hex', 330, 299, 292, 290, 'shell')}
    {lab('Center electrode', 330, 520, 236, 538, 'electrode+center')}
    {lab('Ground electrode', 330, 566, 264, 556, 'electrode+ground')}
    {_spark(229, 548) if m < 0.25 else ''}
    {dim(190, 549, 190, 562, 'gap')}{lab('Gap', 168, 565, k='gap', a='end')}
    '''

def _tip(cx, seat, k, name, l1, l2):
    return f'''<g class="k-{k}">
    <path class="w" d="M{cx-60} 130 V{seat} L{cx-17} 440 H{cx+17} L{cx+60} {seat} V130 Z"/>
    <rect class="b" x="{cx-92}" y="130" width="32" height="340"/><rect class="b" x="{cx+60}" y="130" width="32" height="340"/>
    <rect class="b" x="{cx-7}" y="130" width="14" height="328"/>
    <path class="o" style="stroke-width:10" d="M{cx+76} 472 V494 H{cx-12}"/>
    {lab(name, cx, 84, a='middle', cls='big')}{lab(l1, cx, 556, a='middle')}{lab(l2, cx, 592, a='middle')}</g>'''

@pic
def heatrange():
    return _tip(190, 215, 'hot', 'Hot plug', 'Runs hotter', 'Resists fouling') + _tip(530, 355, 'cold', 'Cold plug', 'Sheds heat faster', 'Resists pre-ignition')

def g(k, s, tf=''):
    """group that lights up as part k; tf is an optional transform"""
    return f'<g class="{K(k)}"' + (f' transform="{tf}"' if tf else '') + f'>{s}</g>'

@pic
def engine(m=0):
    t = m; a = 2 * math.pi * t + math.pi / 4          # crank angle, drawn at 45 degrees when still
    jx, jy = 250 + 36.8 * math.sin(a), 462 - 36.8 * math.cos(a)   # rod journal
    py = jy - math.sqrt(84.1**2 - (jx - 250)**2)      # piston pin
    def valve(sx):   # sx = 1 right valve, -1 left valve, mirrored about x=250
        m = lambda x: 250 + sx * (x - 250)
        return (f'<path class="o k-valves" d="M{m(272)} 230 L{m(295)} 165"/>'
                f'<path class="o k-valves" style="stroke-width:8" d="M{m(259.7)} 225.7 L{m(284.3)} 234.3"/>'
                f'<ellipse class="b k-cam" cx="{m(300)}" cy="143" rx="13" ry="19" transform="rotate({sx*20 + 180*t:.1f} {m(300)} 143)"/>'
                f'<circle class="o thin dash k-timing" style="{flow(3*t)}" cx="{m(300)}" cy="143" r="30"/>')
    eng = f'''
    <path class="b k-pan" d="M150 500 H350 V545 Q350 590 305 590 H195 Q150 590 150 545 Z"/>
    <rect class="b k-block" x="150" y="250" width="200" height="250"/>
    <rect class="d k-block" x="205" y="250" width="90" height="170"/>
    <circle class="d k-block" cx="250" cy="462" r="76"/>
    <path class="b k-head" d="M150 250 V170 H350 V250 Z"/>
    <path class="d k-head" d="M205 250 L212 236 L246 222 H254 L288 236 L295 250 Z"/>
    <path class="o" d="M160 170 V128 Q160 100 190 100 H310 Q340 100 340 128 V170"/>
    {valve(1)}{valve(-1)}
    <path class="o thin dash k-timing" style="{flow(3*t)}" d="M172 150 L220 455 M280 455 L328 150 M295 114 H205"/>
    <circle class="o thin dash k-timing" style="{flow(3*t)}" cx="250" cy="462" r="32"/>
    <rect class="b k-piston" x="208" y="{py-38:.1f}" width="84" height="56" rx="5"/>
    <path class="o thin k-piston" d="M208 {py-27:.1f} H292 M208 {py-18:.1f} H292 M208 {py-9:.1f} H292"/>
    <path class="o k-rod" style="stroke-width:13" d="M250 {py:.1f} L{jx:.1f} {jy:.1f}"/>
    <circle class="b k-rod" cx="250" cy="{py:.1f}" r="8"/>
    <path class="o k-crank" style="stroke-width:18" d="M250 462 L{jx:.1f} {jy:.1f}"/>
    <circle class="b k-crank" cx="250" cy="462" r="20"/><circle class="b k-crank" cx="{jx:.1f}" cy="{jy:.1f}" r="11"/>
    <path class="o k-oilpump" d="M178 500 V566 H215"/>
    <rect class="b k-oilpump" x="212" y="556" width="62" height="18" rx="4"/>
    <circle class="b k-oilpump" cx="178" cy="496" r="15"/>'''
    return g('', eng, 'translate(-20,14)') + f'''
    {lab('Timing set', 440, 92, 285, 128, 'timing')}
    {lab('Camshaft', 440, 148, 294, 157, 'cam')}
    {lab('Valves', 440, 204, 266, 212, 'valves')}
    {lab('Cylinder head', 440, 252, 328, 240, 'head')}
    {lab('Block', 440, 308, 328, 300, 'block')}
    {lab('Piston and rings', 440, 364, 272, 356, 'piston')}
    {lab('Connecting rod', 440, 420, 246, 410, 'rod')}
    {lab('Crankshaft', 440, 480, 250, 476, 'crank')}
    {lab('Oil pump', 440, 560, 254, 579, 'oilpump')}
    '''

def _timing(chain, m=0):
    path = 'M266 524 A34 34 0 0 0 334 524 L440 365 L438 225 L361 146 A62 62 0 1 0 239 146 L246 330 Z' if not chain else \
           'M266 524 A34 34 0 0 0 334 524 L361 146 A62 62 0 1 0 239 146 Z'
    k = 'chain' if chain else 'belt'
    s = f'<path class="o k-{k}" style="stroke-width:13;' + (f'stroke-dasharray:7 8;stroke-linecap:butt;{flow(m, 15)}' if chain else 'stroke:#7C8894') + f'" d="{path}"/>'
    if not chain: s += f'<path class="o" style="stroke:#3A4654;stroke-width:7;stroke-dasharray:4 15;stroke-linecap:butt;{flow(m)}" d="{path}"/>'   # teeth going round
    s += '''<circle class="b k-camsp" cx="300" cy="135" r="56"/><circle class="d thin k-camsp" cx="300" cy="135" r="12"/>
    <circle class="b k-cranksp" cx="300" cy="524" r="27"/><circle class="d thin k-cranksp" cx="300" cy="524" r="9"/>'''
    if chain:
        s += f'''<path class="o k-guides" style="stroke-width:11" d="M362 210 Q352 340 340 470"/>
        <path class="o k-guides" style="stroke-width:11" d="M240 200 Q266 340 256 470"/>
        <rect class="b k-tensioner" x="150" y="318" width="62" height="34" rx="5"/><path class="o k-tensioner" style="stroke-width:10" d="M212 335 H244"/>
        {lab('Camshaft sprocket', 440, 110, 352, 118, 'camsp')}
        {lab('Timing chain', 440, 190, 361, 172, 'chain')}
        {lab('Guides', 440, 330, 356, 322, 'guides')}
        {lab('Tensioner', 150, 430, 178, 354, 'tensioner', a='end')}
        {lab('Crankshaft sprocket', 440, 560, 326, 530, 'cranksp')}'''
    else:
        s += f'''<circle class="b k-idler" cx="413" cy="238" r="20"/><circle class="d thin k-idler" cx="413" cy="238" r="6"/>
        <circle class="b k-pump" cx="408" cy="358" r="29"/><circle class="d thin k-pump" cx="408" cy="358" r="8"/>
        <circle class="b k-tensioner" cx="212" cy="330" r="27"/><circle class="d thin k-tensioner" cx="212" cy="330" r="7"/>
        {lab('Camshaft sprocket', 468, 110, 352, 118, 'camsp')}
        {lab('Idler pulley', 468, 236, 432, 236, 'idler')}
        {lab('Water pump', 468, 366, 436, 358, 'pump')}
        {lab('Timing belt', 468, 470, 372, 462, 'belt')}
        {lab('Tensioner', 160, 440, 200, 356, 'tensioner', a='end')}
        {lab('Crankshaft sprocket', 440, 580, 324, 536, 'cranksp')}'''
    return s

@pic
def timing(m=0): return _timing(False, m)
@pic
def chain(m=0): return _timing(True, m)

@pic
def gaskets():
    L, R = 40, 360
    return f'''
    <path class="b k-cover" d="M{L} 112 V86 Q{L} 60 {L+30} 60 H{R-30} Q{R} 60 {R} 86 V112 Z"/>
    <rect class="w k-vcgasket k-set" x="{L}" y="134" width="{R-L}" height="9" rx="3"/>
    <path class="d k-camplugs k-set" d="M{L+4} 143 A17 17 0 0 0 {L+38} 143 Z"/><path class="d k-camplugs k-set" d="M{R-38} 143 A17 17 0 0 0 {R-4} 143 Z"/>
    <path class="b k-head" d="M{L} 176 H{L+4} A17 17 0 0 0 {L+38} 176 H{R-38} A17 17 0 0 0 {R-4} 176 H{R} V250 H{L} Z"/>
    <rect class="w k-headgasket k-set" x="{L}" y="272" width="{R-L}" height="9" rx="3"/>
    <rect class="b k-block" x="{L}" y="303" width="{R-L}" height="160"/>
    <path class="o thin dash" d="M{L-22} 425 H{R+70}"/>
    <rect class="b" x="{R}" y="408" width="26" height="34" rx="3"/>
    <ellipse class="o k-rearseal k-set" style="stroke-width:7" cx="{R+56}" cy="425" rx="9" ry="30"/>
    <rect class="w k-pangasket k-set" x="{L}" y="485" width="{R-L}" height="9" rx="3"/>
    <path class="b k-pan" d="M{L} 516 H{R} V540 Q{R} 590 {R-60} 590 H{L+120} L{L} 556 Z"/>
    {lab('Front', L+8, 340, cls='sm')}{lab('Rear', R-8, 340, a='end', cls='sm')}
    {lab('Valve cover', 452, 92, R, 84, 'cover')}
    {lab('Valve cover gasket', 452, 142, R, 138, 'vcgasket+set')}
    {lab('Cam plugs', 452, 196, R-18, 153, 'camplugs+set')}
    {lab('Cylinder head', 452, 240, R, 226, 'head')}
    {lab('Head gasket', 452, 290, R, 277, 'headgasket+set')}
    {lab('Block', 452, 370, R, 360, 'block')}
    {lab('Rear main seal', 452, 446, R+66, 430, 'rearseal+set')}
    {lab('Oil pan gasket', 452, 504, R, 490, 'pangasket+set')}
    {lab('Oil pan', 452, 566, R, 550, 'pan')}
    '''

@pic
def crank():
    ax = 350
    s = f'<rect class="b k-block" x="90" y="110" width="470" height="150"/><path class="o thin dash k-block" d="M90 260 V450 H560 V260"/>'
    s += ''.join(f'<circle class="d k-coreplugs" cx="{x}" cy="185" r="26"/><circle class="o thin k-coreplugs" cx="{x}" cy="185" r="17"/>' for x in (180, 325, 470))
    s += f'<rect class="b k-balancer" x="34" y="{ax-62}" width="36" height="124" rx="7"/><path class="o thin k-balancer" d="M46 {ax-62} V{ax+62} M58 {ax-62} V{ax+62}"/>'
    s += f'<rect class="b" x="70" y="{ax-14}" width="40" height="28"/><rect class="b" x="560" y="{ax-20}" width="34" height="40" rx="3"/>'
    for i, x in enumerate((125, 225, 325, 425, 525)):      # main journals with a bearing shell above and below
        s += f'<rect class="b" x="{x-17}" y="{ax-20}" width="34" height="40"/>'
        s += f'<rect class="w thin k-mains" x="{x-19}" y="{ax-30}" width="38" height="9" rx="3"/><rect class="w thin k-mains" x="{x-19}" y="{ax+21}" width="38" height="9" rx="3"/>'
    for x, up in ((175, 1), (275, -1), (375, -1), (475, 1)):   # throws: two webs and a rod journal
        y = ax - up * 52
        s += f'<rect class="b" x="{x-33}" y="{min(ax, y)-20}" width="16" height="92"/><rect class="b" x="{x+17}" y="{min(ax, y)-20}" width="16" height="92"/>'
        s += f'<rect class="b" x="{x-17}" y="{y-17}" width="34" height="34"/>'
        s += f'<rect class="w thin k-rods" x="{x-19}" y="{y-27}" width="38" height="9" rx="3"/><rect class="w thin k-rods" x="{x-19}" y="{y+18}" width="38" height="9" rx="3"/>'
    return s + f'''
    {lab('Block', 104, 92, k='block')}
    {lab('Core plugs', 562, 92, 492, 170, 'coreplugs')}
    {lab('Main bearings', 225, 520, 225, 382, 'mains', a='middle')}
    {lab('Rod bearings', 440, 520, 375, 432, 'rods', a='middle')}
    {lab('Harmonic balancer', 140, 590, 52, 414, 'balancer', a='middle')}
    {lab('Crankshaft', 610, 590, 577, 372, a='middle')}
    '''

@pic
def oil():
    threads = ''.join(f'<path class="o thin" d="M{x} 452 L{x+6} 500"/>' for x in range(578, 640, 12))
    flutes = ''.join(f'<path class="o thin" d="M{x} 70 V96"/>' for x in range(540, 650, 18))
    return f'''<g class="k-bottle">
    <path class="b" d="M60 540 V230 Q60 196 92 176 L118 158 V118 H186 V158 Q226 180 226 230 V540 Q226 560 206 560 H80 Q60 560 60 540 Z"/>
    <rect class="b" x="112" y="84" width="80" height="36" rx="6"/>
    <rect class="w" x="78" y="268" width="130" height="230" rx="6"/>
    <rect class="b thin" x="94" y="290" width="98" height="54" rx="5"/>
    <circle class="b thin" cx="143" cy="428" r="42"/><circle class="w thin" cx="143" cy="428" r="22"/>
    <text class="t sm" style="fill:#17202A" x="143" y="436" text-anchor="middle">SP</text>
    {lab('SAE viscosity grade', 260, 326, 192, 317)}
    {lab('API service rating', 260, 437, 186, 428)}</g>
    <g class="k-filter"><rect class="b" x="530" y="64" width="130" height="190" rx="16"/>{flutes}
    <rect class="d" x="540" y="254" width="110" height="12" rx="5"/>
    {lab('Filter', 595, 304, a='middle')}</g>
    <g class="k-drainplug"><path class="b" d="M500 446 H536 V506 H500 Z"/><path class="o thin" d="M500 466 H536 M500 486 H536"/>
    <rect class="b" x="536" y="436" width="12" height="80" rx="3"/>
    <rect class="w" x="556" y="440" width="9" height="72" rx="3"/>
    <rect class="b" x="572" y="452" width="76" height="48"/>{threads}
    {lab('Drain plug', 524, 560, a='middle')}{lab('Gasket', 626, 412, 561, 440, a='middle')}</g>
    '''

@pic
def cooling(m=0):
    fins = ''.join(f'<path class="o thin" style="stroke:#6F7D8B" d="M{x} 236 V464"/>' for x in range(572, 648, 13))
    hfin = ''.join(f'<path class="o thin" style="stroke:#6F7D8B" d="M{x} 76 V134"/>' for x in range(62, 150, 13))
    hose = 'stroke-width:13;stroke:#7C8894'
    return f'''
    <g class="k-hoses"><path class="o" style="{hose}" d="M374 262 C450 262 470 222 560 222"/>
    <path class="o" style="{hose}" d="M560 486 C480 486 450 442 384 442"/>
    <path class="o" d="M392 251 V273 M540 212 V234 M540 475 V497 M404 434 V458"/></g>
    <path class="o" style="{GAS};{flow(m)}" d="M374 262 C450 262 470 222 560 222 M560 486 C480 486 450 442 384 442"/>
    <g class="k-heater"><path class="o" style="stroke-width:7;stroke:#7C8894" d="M150 92 H216 V230 M150 120 H184 V230"/>
    <rect class="b" x="50" y="70" width="100" height="70" rx="6"/>{hfin}</g>
    <rect class="b k-engine" x="150" y="230" width="190" height="240" rx="8"/>
    <text class="t" x="245" y="345" text-anchor="middle">Engine</text>
    <g class="k-thermostat"><rect class="b" x="340" y="244" width="34" height="36" rx="8"/><path class="o thin" d="M357 250 V274"/></g>
    <g class="k-pump"><circle class="b" cx="358" cy="442" r="25"/><path class="o thin" d="M358 424 V460 M340 442 H376"/></g>
    <g class="k-fan"><ellipse class="b" cx="505" cy="345" rx="9" ry="80"/><rect class="b" x="494" y="330" width="22" height="30" rx="4"/></g>
    <g class="k-radiator"><rect class="b" x="560" y="200" width="100" height="300" rx="8"/>{fins}<path class="o thin" d="M560 236 H660 M560 464 H660"/></g>
    <rect class="b k-cap" x="592" y="180" width="36" height="20" rx="5"/>
    <g class="k-overflow"><path class="o thin" d="M610 180 V150 Q610 118 480 118"/><rect class="b" x="400" y="78" width="80" height="78" rx="8"/><path class="o thin" d="M400 120 H480"/></g>
    {lab('Heater core', 100, 176, k='heater', a='middle')}
    {lab('Overflow tank', 440, 58, k='overflow', a='middle')}
    {lab('Thermostat', 290, 206, 350, 244, 'thermostat', a='middle')}
    {lab('Pressure cap', 566, 190, 592, 190, 'cap', a='end')}
    {lab('Fan', 458, 398, 498, 380, 'fan', a='end')}
    {lab('Radiator', 610, 548, k='radiator', a='middle')}
    {lab('Water pump', 250, 528, 346, 462, 'pump', a='middle')}
    {lab('Hoses and clamps', 470, 596, 470, 478, 'hoses', a='middle')}
    '''

def _jug(cx, top, color, k, name, sub):
    return f'''<g class="k-{k}">
    <path class="b" style="fill:{color}" d="M{cx-58} {top+66} Q{cx-58} {top+44} {cx-32} {top+36} L{cx-20} {top+32} V{top+14} H{cx+20} V{top+32} L{cx+32} {top+36} Q{cx+58} {top+44} {cx+58} {top+66} V{top+186} Q{cx+58} {top+202} {cx+42} {top+202} H{cx-42} Q{cx-58} {top+202} {cx-58} {top+186} Z"/>
    <rect class="b" x="{cx-23}" y="{top}" width="46" height="16" rx="4"/>
    <rect class="w thin" x="{cx-42}" y="{top+92}" width="84" height="62" rx="5"/>
    {lab(name, cx, top+244, a='middle', cls='big')}{lab(sub, cx, top+276, a='middle', cls='sm')}</g>'''

@pic
def coolant():
    return (_jug(120, 30, '#3E9B5F', 'iat', 'IAT', 'Green') + _jug(360, 30, '#DB7A2E', 'oat', 'OAT', 'Orange')
            + _jug(600, 30, '#D9B43A', 'hoat', 'HOAT', 'Yellow or gold')
            + '<g class="k-mix" transform="translate(0,300)">' + _jug(190, 36, '#55636F', 'c', '', '') + _jug(530, 36, '#7FB6D9', 'dw', '', '')
            + lab('Concentrate', 190, 300, a='middle') + lab('Distilled water', 530, 300, a='middle')
            + lab('50/50', 360, 165, a='middle', cls='big') + '</g>')

@pic
def fuel(m=0):
    inj = ''.join(f'<rect class="b k-injectors" x="{x-7}" y="160" width="14" height="42" rx="3"/>' for x in (416, 476, 536, 596))
    return f'''
    <path class="o thin dash k-regulator" style="{flow(m)}" d="M346 150 H60 V380"/>
    <path class="o" d="M160 374 V320 H330 M410 320 H670 V150 H630"/>
    <path class="o" style="{GAP};{flow(m)}" d="M160 374 V320 H330 M410 320 H670 V150 H630"/>
    <rect class="b k-tank" x="36" y="380" width="270" height="180" rx="26"/>
    <rect class="w k-seal" x="128" y="372" width="64" height="11" rx="4"/>
    <rect class="b k-pump" x="140" y="400" width="40" height="116" rx="8"/>
    <rect class="w k-sock" x="122" y="518" width="76" height="16" rx="6"/>
    <path class="o k-sender" d="M180 432 L246 468"/><circle class="b k-sender" cx="254" cy="472" r="13"/>
    <rect class="b k-filter" x="330" y="304" width="80" height="32" rx="12"/>
    <rect class="b k-engine" x="380" y="202" width="250" height="58" rx="6"/><text class="t sm" x="505" y="240" text-anchor="middle">Engine</text>
    <rect class="b k-rail" x="380" y="140" width="250" height="20" rx="6"/>{inj}
    <circle class="b k-regulator" cx="362" cy="150" r="17"/>
    <rect class="b k-hpump" x="646" y="176" width="48" height="56" rx="8"/>
    {lab('Regulator', 330, 100, 356, 134, 'regulator', a='middle')}
    {lab('Return line', 76, 136, k='regulator')}
    {lab('Fuel rail', 500, 124, k='rail', a='middle')}
    {lab('Injectors', 350, 222, 409, 186, 'injectors', a='end')}
    {lab('GDI high-pressure pump', 632, 296, 652, 232, 'hpump', a='end')}
    {lab('Filter', 370, 368, k='filter', a='middle')}
    {lab('Tank seal', 206, 362, 192, 377, 'seal')}
    {lab('In-tank pump', 330, 428, 180, 420, 'pump')}
    {lab('Sending unit', 330, 484, 267, 474, 'sender')}
    {lab('Strainer sock', 330, 540, 198, 528, 'sock')}
    {lab('Fuel tank', 170, 600, k='tank', a='middle')}
    '''

@pic
def injector(m=0):
    return f'''
    <rect class="b k-rail" x="110" y="60" width="280" height="64" rx="12"/>
    <path class="b k-rail" d="M216 124 V176 H228 V124 M272 124 V176 H284 V124"/>
    <rect class="b k-manifold" x="110" y="404" width="118" height="130"/><rect class="b k-manifold" x="272" y="404" width="118" height="130"/>
    <g class="k-injector"><rect class="b" x="236" y="146" width="28" height="90"/>
    <rect class="b" x="214" y="232" width="72" height="140" rx="8"/><path class="b" d="M286 252 H340 V296 H286"/>
    <rect class="b" x="236" y="372" width="28" height="84"/><path class="o thin dash" style="{flow(m)}" d="M242 462 L226 520 M258 462 L274 520"/></g>
    <rect class="d k-orings" x="228" y="152" width="44" height="13" rx="6"/>
    <rect class="d k-orings" x="228" y="414" width="44" height="13" rx="6"/>
    <path class="o k-clip" d="M204 150 V196 H224"/>
    {lab('Fuel rail', 430, 100, 390, 92, 'rail')}
    {lab('O-ring', 430, 170, 272, 159, 'orings')}
    {lab('Injector', 430, 330, 286, 322, 'injector')}
    {lab('O-ring', 430, 430, 272, 421, 'orings')}
    {lab('Intake manifold', 430, 500, 390, 490, 'manifold')}
    {lab('Retaining clip', 190, 262, 206, 196, 'clip', a='end')}
    '''

@pic
def fuelhose():
    braid = ''.join(f'<path class="o thin" d="M{x} 132 L{x+26} 208 M{x+26} 132 L{x} 208"/>' for x in range(430, 530, 26))
    cracks = ''.join(f'<path class="o thin" d="M{x} {y} l10 18 l-8 14 l10 16"/>' for x, y in ((300, 392), (352, 384), (404, 396)))
    return f'''<g class="k-good">
    <rect class="d" x="60" y="120" width="370" height="100" rx="10"/>
    <rect class="b" x="430" y="132" width="110" height="76"/>{braid}
    <rect class="d" x="540" y="144" width="110" height="52" rx="6"/><ellipse class="b thin" cx="650" cy="170" rx="9" ry="26"/>
    {lab('Fuel-rated hose', 60, 84, cls='big')}
    {lab('Cover', 240, 262, 240, 220, a='middle')}{lab('Reinforcement', 470, 262, 485, 208, a='middle')}{lab('Tube', 630, 262, 600, 196, a='middle')}</g>
    <g class="k-bad"><path class="d" d="M60 380 H250 Q360 340 470 380 H650 V470 H470 Q360 510 250 470 H60 Z"/>{cracks}
    {cross(360, 425, 46)}
    {lab('Heater hose, vacuum hose, generic rubber', 60, 560)}</g>
    '''

def _plug(x, y=430):
    return (f'<rect class="w thin" x="{x-6}" y="{y}" width="12" height="20"/><rect class="b thin" x="{x-11}" y="{y+20}" width="22" height="12" rx="2"/>'
            f'<rect class="b thin" x="{x-6}" y="{y+32}" width="12" height="18"/>')

@pic
def ignition(m=0):
    wire = lambda tx, ty, px: f'<path class="o" style="stroke-width:5;stroke:#7C8894" d="M{tx} {ty} C{tx} {ty-70} {px} 300 {px} 430"/>'
    fire = lambda xs: _spark(xs[int(m * 4) % 4], 486)
    c1 = ''.join(wire(t, 170, p) for t, p in zip((93, 113, 137, 157), (45, 98, 152, 205))) + ''.join(_plug(p) for p in (45, 98, 152, 205))
    c1 += '''<path class="o" style="stroke-width:5;stroke:#7C8894" d="M125 160 C125 100 205 130 205 236"/>
    <path class="b" d="M80 252 V206 Q80 186 100 186 H150 Q170 186 170 206 V252 Z"/>
    <path class="b" d="M88 186 V170 H98 V186 M108 186 V170 H118 V186 M132 186 V170 H142 V186 M152 186 V170 H162 V186 M120 186 V160 H130 V186"/>
    <rect class="b" x="102" y="252" width="46" height="62"/>
    <rect class="b" x="187" y="246" width="36" height="84" rx="7"/><rect class="b" x="198" y="234" width="14" height="12"/>'''
    c1 += lab('Cap', 62, 232, 82, 222, a='end', cls='sm') + lab('Coil', 205, 356, a='middle', cls='sm')
    c2 = ''.join(wire(t, 190, p) for t, p in zip((315, 345, 375, 405), (285, 335, 385, 435))) + ''.join(_plug(p) for p in (285, 335, 385, 435))
    c2 += '<rect class="b" x="296" y="206" width="128" height="62" rx="8"/>' + ''.join(f'<rect class="b" x="{t-6}" y="190" width="12" height="16"/>' for t in (315, 345, 375, 405))
    c2 += lab('Coil pack', 360, 246, a='middle', cls='sm')
    c3 = ''.join(f'<rect class="b" x="{x-15}" y="236" width="30" height="84" rx="6"/><rect class="b" x="{x-8}" y="222" width="16" height="14"/>'
                 f'<rect class="d" x="{x-8}" y="320" width="16" height="110"/>' + _plug(x) for x in (523, 571, 619, 667))
    t = lambda x, a, b_, c='': lab(a, x, 76, a='middle', cls='big') + lab(b_, x, 540, a='middle', cls='sm') + lab(c, x, 570, a='middle', cls='sm')
    c1 += fire((45, 98, 152, 205)); c2 += fire((285, 335, 385, 435)); c3 += fire((523, 571, 619, 667))
    return (g('dist', c1 + t(125, 'Distributor', 'Cap, rotor, plug wires,', 'single coil'))
            + g('dis', c2 + t(360, 'DIS', 'Coil packs, plug wires', 'No cap, no rotor'))
            + g('cop', c3 + t(595, 'Coil on plug', 'One coil per plug', 'No plug wires')))

@pic
def pickup(m=0):
    star = ' '.join(f'{180 + r*math.cos(i*math.pi/8):.1f},{330 + r*math.sin(i*math.pi/8):.1f}' for i in range(16) for r in ((62,) if i % 2 == 0 else (34,)))
    teeth = ''.join(f'<path class="o" style="stroke-width:9;stroke-linecap:butt" d="M{540 + 72*math.cos(a):.1f} {400 + 72*math.sin(a):.1f} L{540 + 88*math.cos(a):.1f} {400 + 88*math.sin(a):.1f}"/>'
                    for a in (i*math.pi/10 for i in range(20)))
    return f'''<g class="k-dist">
    <circle class="b" cx="180" cy="330" r="130"/><circle class="d" cx="180" cy="330" r="112"/>
    <g transform="rotate({45*m:.1f} 180 330)"><polygon class="b" points="{star}"/></g><circle class="d thin" cx="180" cy="330" r="13"/>
    {lab('Inside a distributor', 180, 150, a='middle', cls='big')}</g>
    <g class="k-pickup"><rect class="b" x="252" y="306" width="34" height="48" rx="5"/><rect class="b" x="244" y="323" width="10" height="14"/>
    {lab('Pick-up coil', 180, 540, 268, 354, a='middle')}</g>
    <g class="k-cranksensor"><rect class="b" x="524" y="236" width="32" height="70" rx="6"/><path class="o thin" d="M540 236 C540 200 600 220 610 190"/>
    {lab('Crank sensor', 540, 150, a='middle', cls='big')}</g>
    <circle class="b" cx="540" cy="400" r="72"/><g transform="rotate({36*m:.1f} 540 400)">{teeth}</g><circle class="d thin" cx="540" cy="400" r="16"/>
    {lab('Crankshaft', 540, 540, a='middle')}
    '''

@pic
def plugwire():
    spiral = ''.join(f'<path class="o thin" style="stroke:#55636F" d="M{x} 284 L{x+8} 316"/>' for x in range(566, 668, 11))
    return f'''
    <path class="d k-boot" d="M50 240 Q50 226 64 226 H170 L206 262 V338 L170 374 H64 Q50 374 50 360 Z"/>
    <rect class="w k-terminal" x="74" y="276" width="84" height="48" rx="6"/>
    <rect class="d k-jacket" x="206" y="262" width="264" height="76"/>
    <rect class="b k-insulation" x="470" y="272" width="94" height="56"/>
    <rect class="w k-core" x="564" y="284" width="106" height="32" rx="4"/><g class="k-core">{spiral}</g>
    {lab('Heat resistant boot', 170, 170, 120, 228, 'boot', a='middle')}
    {lab('Good insulation', 500, 170, 516, 272, 'insulation', a='middle')}
    {lab('Corrosion resistant terminal', 225, 450, 116, 324, 'terminal', a='middle')}
    {lab('Spiral wound core', 590, 420, 616, 316, 'core', a='middle')}{lab('Low resistance', 590, 454, k='core', a='middle')}
    '''

@pic
def exhaust(m=0):
    pipe = 'stroke-width:16;stroke:#7C8894'
    hang = ''.join(f'<path class="o thin" d="M{x} 222 V200 M{x} 250 V{b}"/><rect class="d" x="{x-13}" y="218" width="26" height="36" rx="9"/>' for x, b in ((150, 292), (525, 292), (605, 262), (680, 300)))
    flex = ''.join(f'<path class="o thin" d="M{x} 286 L{x+14} 314 M{x+14} 286 L{x} 314"/>' for x in range(192, 248, 14))
    o2 = lambda x: f'<rect class="b" x="{x-6}" y="262" width="12" height="32" rx="3"/><rect class="b" x="{x-10}" y="270" width="20" height="10" rx="2"/><path class="o thin" d="M{x} 262 q4 -22 22 -26"/>'
    return f'''
    <path class="o" style="{pipe}" d="M75 250 V300 H690"/>
    <path class="o" style="{GAS};{flow(m)}" d="M75 250 V300 H690"/>
    <g class="k-manifold"><rect class="b" x="40" y="186" width="74" height="66" rx="8"/><path class="o thin" d="M58 186 V252 M77 186 V252 M96 186 V252"/></g>
    <g class="k-flex"><rect class="b" x="190" y="286" width="58" height="28"/>{flex}</g>
    <path class="b k-cat" d="M290 300 L306 270 H374 L390 300 L374 330 H306 Z"/>
    <rect class="b k-resonator" x="440" y="280" width="70" height="40" rx="20"/>
    <rect class="b k-muffler" x="540" y="262" width="112" height="76" rx="16"/>
    <g class="k-o2up">{o2(270)}</g><g class="k-o2down">{o2(404)}</g>
    <g class="k-hangers">{hang}</g>
    {lab('Upstream oxygen sensor', 240, 70, 270, 258, 'o2up', a='middle')}
    {lab('Downstream oxygen sensor', 424, 126, 406, 258, 'o2down', a='middle')}
    {lab('Rubber hangers', 602, 182, k='hangers', a='middle')}
    {lab('Exhaust manifold', 130, 158, k='manifold', a='middle')}
    {lab('Head pipe', 150, 420, 150, 310, a='middle')}
    {lab('Flex pipe', 222, 470, 222, 316, 'flex', a='middle')}
    {lab('Catalytic converter', 340, 524, 340, 332, 'cat', a='middle')}
    {lab('Resonator', 475, 420, 475, 322, 'resonator', a='middle')}
    {lab('Muffler', 596, 470, 596, 340, 'muffler', a='middle')}
    {lab('Tailpipe', 650, 524, 676, 310, a='middle')}
    '''

@pic
def pcv(m=0):
    return f'''
    <path class="o" style="stroke-width:22;stroke:#7C8894" d="M200 125 H600 V300"/>
    <path class="o" style="{GAS};{flow(m)}" d="M200 125 H600 V300"/>
    <rect class="b" x="40" y="80" width="170" height="92" rx="10"/><text class="t sm" x="125" y="134" text-anchor="middle">Air cleaner</text>
    <rect class="b k-intake" x="470" y="300" width="220" height="80" rx="10"/><text class="t sm k-intake" x="580" y="348" text-anchor="middle">Intake manifold</text>
    <rect class="b" x="100" y="400" width="340" height="170" rx="8"/><text class="t" x="270" y="496" text-anchor="middle">Engine</text>
    <path class="b" d="M120 400 V356 Q120 330 146 330 H394 Q420 330 420 356 V400 Z"/><text class="t sm" x="262" y="376" text-anchor="middle">Valve cover</text>
    <path class="o k-breather" style="stroke-width:10" d="M112 172 C112 240 150 270 150 330"/>
    <path class="o k-hose" style="stroke-width:10" d="M380 290 C380 240 500 240 500 300"/>
    <path class="o" style="{GAP};{flow(m)}" d="M112 172 C112 240 150 270 150 330 M380 290 C380 240 500 240 500 300"/>
    <rect class="b k-valve" x="367" y="288" width="26" height="44" rx="6"/>
    {lab('Fresh-air breather hose', 152, 198, 126, 222, 'breather')}
    {lab('PCV valve', 352, 302, 367, 312, 'valve', a='end')}
    {lab('PCV hose', 444, 238, k='hose', a='middle')}
    '''

@pic
def egr(m=0):
    run = ''.join(f'<rect class="b k-intake" x="{x}" y="216" width="34" height="116"/>' for x in (170, 240, 310, 380))
    stub = ''.join(f'<rect class="b k-exhaust" x="{x}" y="420" width="34" height="72"/>' for x in (190, 260, 330))
    return f'''{run}{stub}
    <g class="k-flow"><path class="o" style="stroke-width:10" d="M400 520 H580 V232"/>{arrow(596, 470, 596, 300)}{arrow(548, 180, 486, 180)}
    {lab('Exhaust gas', 562, 466, k='flow', a='end')}</g>
    <path class="o" style="{GAP};{flow(m)}" d="M400 520 H580 V232"/>
    <rect class="b k-intake" x="130" y="120" width="340" height="100" rx="22"/><text class="t k-intake" x="300" y="180" text-anchor="middle">Intake manifold</text>
    <rect class="b" x="130" y="330" width="340" height="92"/><text class="t" x="300" y="386" text-anchor="middle">Cylinder head</text>
    <rect class="b k-exhaust" x="160" y="490" width="280" height="62" rx="12"/><text class="t k-exhaust" x="300" y="531" text-anchor="middle">Exhaust manifold</text>
    <g class="k-valve"><rect class="b" x="470" y="196" width="134" height="38" rx="5"/><rect class="b" x="566" y="150" width="28" height="48"/>
    <ellipse class="b" cx="580" cy="128" rx="54" ry="30"/>
    {lab('EGR valve', 580, 74, a='middle')}</g>
    '''

@pic
def evap(m=0):
    dots = ''.join(f'<circle class="dot" cx="{x}" cy="{y}" r="3"/>' for x in range(348, 424, 16) for y in range(270, 366, 16))
    return f'''
    <path class="o" d="M220 400 V310 H330 M380 250 V150 H430 M490 150 H570 M430 340 H500 M560 340 H620"/>
    <path class="o" style="{GAP};{flow(m)}" d="M220 400 V310 H330 M380 250 V150 H430 M490 150 H570"/>
    <path class="o" style="stroke-width:20;stroke:#7C8894" d="M96 402 L70 304"/>
    <rect class="b k-tank" x="40" y="400" width="270" height="170" rx="26"/><text class="t k-tank" x="175" y="494" text-anchor="middle">Fuel tank</text>
    <rect class="b k-cap" x="38" y="270" width="58" height="32" rx="8"/>
    <g class="k-canister"><rect class="b" x="330" y="250" width="100" height="124" rx="10"/>{dots}</g>
    <rect class="b k-purge" x="430" y="128" width="60" height="44" rx="6"/>
    <rect class="b k-vent" x="500" y="318" width="60" height="44" rx="6"/>
    <rect class="b" x="570" y="112" width="124" height="76" rx="10"/><text class="t" x="632" y="159" text-anchor="middle">Engine</text>
    {arrow(620, 340, 660, 340)}
    {lab('Gas cap', 116, 262, 96, 280, 'cap')}
    {lab('Vapor line', 322, 298, a='end')}
    {lab('Charcoal canister', 448, 276, 430, 286, 'canister')}
    {lab('Purge solenoid', 460, 100, k='purge', a='middle')}
    {lab('Vent solenoid', 530, 400, k='vent', a='middle')}
    '''

@pic
def module():
    ribs = ''.join(f'<path class="o thin" d="M{x} 176 V374"/>' for x in range(82, 320, 24))
    pins = ''.join(f'<circle class="dot" cx="{x}" cy="{y}" r="4"/>' for x in range(112, 280, 20) for y in (414, 430))
    return f'''<g class="k-pcm"><rect class="b" x="50" y="150" width="280" height="250" rx="14"/>{ribs}
    <rect class="d" x="94" y="400" width="192" height="44" rx="6"/>{pins}
    {lab('Control module', 190, 500, a='middle')}</g>
    <rect class="b" x="440" y="170" width="200" height="200" rx="18"/><circle class="d" cx="540" cy="270" r="72"/>
    <ellipse class="b" cx="540" cy="270" rx="70" ry="20" transform="rotate(-24 540 270)"/><path class="o" d="M428 270 H652"/>
    {lab('Throttle body', 540, 420, a='middle')}
    <g class="k-tps"><rect class="b" x="640" y="240" width="54" height="60" rx="8"/><rect class="b" x="652" y="300" width="30" height="22" rx="4"/>
    {lab('Throttle position sensor', 686, 120, 668, 240, a='end')}</g>
    '''

MOTION.update({'engine': ('loop', 24), 'timing': ('loop', 8), 'chain': ('loop', 8), 'cooling': ('loop', 8), 'fuel': ('loop', 8),
               'injector': ('loop', 8), 'ignition': ('loop', 16), 'sparkplug': ('loop', 8), 'pickup': ('loop', 8), 'exhaust': ('loop', 8),
               'pcv': ('loop', 8), 'egr': ('loop', 8), 'evap': ('loop', 8)})
WHERE.update({'engine': 'engine', 'timing': 'engine', 'chain': 'engine', 'gaskets': 'engine', 'crank': 'engine', 'injector': 'engine',
              'ignition': 'engine', 'pickup': 'engine', 'sparkplug': 'engine', 'plugwire': 'engine', 'pcv': 'engine', 'egr': 'engine',
              'cooling': 'cooling', 'fuel': 'fuel', 'exhaust': 'exhaust', 'evap': 'evap'})

SLIDES.update({
 (3, 'Engine mechanical: know the major parts'): ['engine:block+crank+rod+piston', 'engine:cam+head+valves+timing', 'engine:oilpump'],
 (3, 'Timing belts and chains'): ['timing:belt', 'engine:valves+piston', 'chain:chain+guides+tensioner', 'timing:pump+tensioner+idler', 'timing:pump'],
 (3, 'Gaskets and seals'): ['gaskets:headgasket', 'gaskets:rearseal', 'gaskets:set', 'gaskets:camplugs+vcgasket'],
 (3, 'Bearings, plugs and oil'): ['crank:mains+rods', 'crank:coreplugs', 'crank:balancer', 'oil:bottle', 'oil:filter+drainplug'],
 (3, 'Cooling system'): ['cooling', 'cooling:thermostat', None, 'cooling:cap', None],
 (3, 'Coolant types'): ['coolant:iat', 'coolant:oat', 'coolant:hoat', 'coolant:iat+oat+hoat', 'coolant:mix'],
 (3, 'Related sales on a radiator'): ['cooling:hoses+cap+thermostat', 'ac-ot:evaporator', None],   # ac-ot is drawn in art_ep5.py
 (3, 'Fuel system'): ['fuel', 'fuel:pump', 'fuel:regulator', 'fuel:hpump'],
 (3, 'The injector seal'): 'injector:orings',
 (3, 'The fuel pump related sale'): ['fuel:filter', None, 'fuel:seal+sock', 'fuel:filter'],
 (3, 'Fuel hose'): ['fuelhose:good', 'fuelhose:bad', 'fuelhose:good', 'fuelhose:bad'],
 (3, 'Three generations of ignition'): ['ignition:dist', 'ignition:dis', 'ignition:cop'],
 (3, "The trap: a part that doesn't exist"): ['ignition:dis', 'pickup:pickup', 'pickup:cranksensor', 'ignition:cop'],
 (3, 'Spark plugs'): ['sparkplug:threads', 'sparkplug:electrode', 'heatrange:hot', 'heatrange:cold', 'sparkplug:gap', 'sparkplug'],
 (3, 'Plug wires'): ['plugwire:core', 'plugwire:core+insulation+boot+terminal', 'plugwire'],
 (3, 'Exhaust system'): ['exhaust', 'exhaust:cat', None, None, None],
 (3, 'The hanger question'): 'exhaust:hangers',
 (3, 'Emissions: four systems'): ['pcv', 'pcv:valve+hose', 'pcv:valve+breather', 'pcv:hose+breather'],
 (3, 'EGR'): ['egr:valve', 'egr:valve+intake', 'egr:flow', 'egr:valve+intake'],
 (3, 'EVAP'): ['evap:canister', 'evap:cap', 'evap:purge+vent', 'evap:cap'],
 (3, 'Oxygen sensors'): ['exhaust:o2up', 'exhaust:o2down', 'exhaust:cat'],
 (3, 'Modules and sensors'): ['module:pcm', None, 'module:tps', None],
})
