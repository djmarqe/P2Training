"""Drawings for episode 2, The counter. See art.py for how drawings and SLIDES work."""
from art import pic, lab, dim, arrow, cross, K, SLIDES, MOTION, flow

def dk(text, x, y, a='start', size=24):
    """Dark text for light paper, labels and screens. It stays dark when the part is lit."""
    return f'<text x="{x}" y="{y}" text-anchor="{a}" style="fill:#17202A;stroke:none;font-size:{size}px">{text}</text>'

def box(x, y, w, h, text, k='', cls='b', size=27):
    return (f'<g class="{K(k)}"><rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="10"/>'
            f'<text class="t" style="font-size:{size}px" x="{x + w/2}" y="{y + h/2 + size*.35:.0f}" text-anchor="middle">{text}</text></g>')

# ---------- vehicle identification ----------
@pic
def vin():
    X = lambda n: 22 + (n - 1) * 40          # left edge of position n
    grp = {1: 'mfr', 2: 'mfr', 3: 'mfr', 4: 'desc', 5: 'desc', 6: 'desc', 7: 'desc', 8: 'desc+p8', 9: 'check', 10: 'year', 11: 'plant'}
    s = lab('VIN: 17 characters', 360, 62, a='middle', cls='big')
    for n in range(1, 18):
        s += (f'<g class="{K(grp.get(n, "serial"))}"><rect class="b" x="{X(n)}" y="280" width="36" height="56" rx="5"/>'
              f'<text class="t sm" x="{X(n) + 18}" y="316" text-anchor="middle">{n}</text></g>')
    def under(a, b, k): return f'<path class="o thin {K(k)}" d="M{X(a)} 346 V356 H{X(b) + 36} V346"/>'
    def over(a, b, k): return f'<path class="o thin {K(k)}" d="M{X(a)} 270 V260 H{X(b) + 36} V270"/>'
    s += over(1, 3, 'mfr') + lab('Manufacturer', 22, 240, k='mfr')
    s += lab('Usually the engine code', 110, 130, X(8) + 18, 278, 'p8')
    s += lab('Check digit', 345, 185, X(9) + 18, 278, 'check')
    s += lab('Assembly plant', 452, 240, X(11) + 18, 278, 'plant')
    s += under(4, 8, 'desc') + lab('Vehicle', 240, 392, k='desc', a='middle') + lab('Body, engine, restraints, series', 30, 424, k='desc', cls='sm')
    s += lab('Model year', 400, 500, X(10) + 18, 338, 'year', a='middle')
    s += under(12, 17, 'serial') + lab('Serial number', 580, 392, k='serial', a='middle')
    return s

@pic
def yearcodes():
    s = lab('Position 10: the model year', 360, 62, a='middle', cls='big')
    for i, (yr, ch, k) in enumerate((('2010', 'A', 'a'), ('2020', 'L', 'l'), ('2025', 'S', 's'), ('2026', 'T', 't'))):
        x = 30 + i * 175
        s += (f'<g class="k-{k}"><rect class="b" x="{x}" y="130" width="135" height="150" rx="12"/>'
              f'<text class="t" style="font-size:96px;font-variation-settings:\'wght\' 700,\'wdth\' 84" x="{x + 67}" y="240" text-anchor="middle">{ch}</text>'
              f'<text class="t" x="{x + 67}" y="322" text-anchor="middle">{yr}</text></g>')
    s += lab('The letters run forward', 360, 380, a='middle', cls='sm')
    s += (f'<g class="k-never"><rect class="d" x="60" y="440" width="600" height="150" rx="12"/>'
          f'{lab("Never used", 360, 486, a="middle")}'
          f'<text class="t" style="font-size:54px;letter-spacing:14px" x="367" y="560" text-anchor="middle">IOQUZ0</text></g>')
    return s

@pic
def vinloc():
    return f'''
    <path class="b" d="M60 400 V350 Q70 322 150 312 L240 300 L300 232 Q310 222 330 222 H480 Q500 222 515 236 L575 300 L640 310 Q660 315 660 340 V400 Z"/>
    <path class="d" d="M262 298 L312 240 H392 V298 Z M408 240 H478 Q492 240 502 250 L546 298 H408 Z"/>
    <path class="o thin" d="M400 232 V400 M258 300 V400 M556 300 V400"/>
    <circle class="d" cx="180" cy="400" r="50"/><circle class="b" cx="180" cy="400" r="22"/>
    <circle class="d" cx="545" cy="400" r="50"/><circle class="b" cx="545" cy="400" r="22"/>
    <rect class="w k-dash" x="246" y="286" width="30" height="12" rx="2"/>
    <rect class="w k-jamb" x="388" y="318" width="12" height="34" rx="2"/>
    <rect class="w k-glove" x="284" y="312" width="30" height="20" rx="3"/>
    <rect class="w k-trunk" x="596" y="298" width="34" height="10" rx="2"/>
    {lab('VIN', 30, 100, k='dash')}<path class="lead k-dash" d="M150 172 L258 290"/><circle class="dot k-dash" cx="258" cy="290" r="4.5"/>{lab('Through the windshield,', 30, 132, k='dash', cls='sm')}{lab("driver's side", 30, 158, k='dash', cls='sm')}
    {lab('Glove box', 330, 132, 300, 320, 'glove')}
    {lab('Trunk lid', 560, 132, 613, 302, 'trunk')}
    {lab("Driver's door jamb label", 394, 540, 394, 354, 'jamb', a='middle')}
    '''

@pic
def labels():
    return f'''
    <g class="k-dash"><rect class="b" x="40" y="60" width="640" height="210" rx="14"/>
    {lab('Dash VIN plate', 70, 122, cls='big')}{lab('Country of origin', 70, 182)}{lab('The first character', 70, 222, cls='sm')}</g>
    <g class="k-jamb"><rect class="b" x="40" y="310" width="640" height="280" rx="14"/>
    {lab('Door jamb certification label', 70, 372, cls='big')}{lab('Production date', 70, 432)}
    {lab('Gross vehicle weight rating', 70, 482)}{lab('Tire specs', 70, 532)}</g>
    '''

@pic
def splitdate():
    return f'''
    {lab('Catalogs split parts by build date', 360, 80, a='middle')}
    <path class="o" d="M60 250 H660"/><path class="o" d="M360 215 V285"/>
    {lab('March', 360, 190, a='middle', cls='big')}
    {arrow(340, 250, 70, 250, cls='o')}{arrow(380, 250, 650, 250, cls='o')}
    {lab('Before March', 200, 320, a='middle')}{lab('After March', 520, 320, a='middle')}
    {box(90, 370, 220, 110, 'One part number', size=24)}{box(410, 370, 220, 110, 'A different one', size=24)}
    {lab('No build date, and you are guessing', 360, 560, a='middle', cls='sm')}
    '''

# ---------- body styles ----------
def _truck(yb, end, doors, k, name, l1, l2):
    """A pickup facing left with its wheels on the line yb. end is where the cab stops, doors are (x1, x2, full)."""
    s = f'<g class="k-{k}">'
    s += (f'<path class="b" d="M24 {yb-30} V{yb-66} Q24 {yb-76} 44 {yb-76} H130 L165 {yb-130} H{end-10} Q{end} {yb-130} {end} {yb-116} V{yb-80} H430 V{yb-30} Z"/>'
          f'<path class="o thin" d="M{end} {yb-80} V{yb-30}"/>')
    for i, (a, b, full) in enumerate(doors):
        top = f'M{a} {yb-86} L{a+22} {yb-122} H{b-6} V{yb-86} Z' if i == 0 else f'M{a+6} {yb-122} H{b-6} V{yb-86} H{a+6} Z'
        s += f'<path class="d" d="{top}"/><path class="o thin" d="M{a} {yb-80} V{yb-36} H{b} V{yb-124}"/>'
        if full: s += f'<path class="o thin" d="M{b-26} {yb-70} H{b-10}"/>'
    s += ''.join(f'<circle class="d" cx="{x}" cy="{yb-30}" r="29"/><circle class="b" cx="{x}" cy="{yb-30}" r="12"/>' for x in (88, 372))
    return s + f'{lab(name, 450, yb-96)}{lab(l1, 450, yb-64, cls="sm")}{lab(l2, 450, yb-36, cls="sm")}</g>'

@pic
def cabs():
    return (_truck(190, 250, [(160, 242, True)], 'regular', 'Regular cab', 'Two doors', 'No rear seat')
            + _truck(400, 300, [(160, 242, True), (246, 292, False)], 'extended', 'Extended cab', 'Or club cab. Small', 'rear doors or none')
            + _truck(610, 350, [(160, 250, True), (254, 342, True)], 'crew', 'Crew cab', 'Four full-size doors', 'Full rear seat'))

# ---------- catalog skills ----------
def _chip(x, y, w, text):
    return f'<rect class="d thin" x="{x}" y="{y}" width="{w}" height="46" rx="8"/><text class="t sm" x="{x + w/2}" y="{y + 31}" text-anchor="middle">{text}</text>'

@pic
def lookup():
    return f'''
    <rect class="b" x="36" y="30" width="648" height="580" rx="16"/>
    <g class="k-start">{lab('Start every lookup with', 66, 84)}
    {_chip(66, 104, 100, 'Year')}{_chip(178, 104, 110, 'Make')}{_chip(300, 104, 120, 'Model')}{_chip(432, 104, 124, 'Engine')}{_chip(66, 162, 164, 'Sub-model')}</g>
    <g class="k-narrow">{lab('Then narrow with', 66, 270)}
    {_chip(66, 290, 160, 'Build date')}{_chip(238, 290, 84, 'VIN')}{_chip(334, 290, 160, 'Drivetrain')}{_chip(506, 290, 130, 'Options')}</g>
    <g class="k-foot">{lab('Then read the footnotes', 66, 404)}
    <rect class="d thin" x="66" y="424" width="588" height="150" rx="8"/>
    {lab('Before production date', 90, 466, cls='sm')}{lab('With heavy duty cooling', 90, 506, cls='sm')}{lab('Four wheel drive only', 90, 546, cls='sm')}</g>
    '''

@pic
def interchange():
    return f'''
    <g class="k-app">{lab('Application', 40, 80, cls='big')}
    {box(60, 110, 220, 90, 'The vehicle')}{arrow(300, 155, 410, 155, cls='o')}{box(430, 110, 230, 90, 'The part')}
    {lab('You have the car, you want the part', 360, 250, a='middle', cls='sm')}</g>
    <path class="lead" d="M40 310 H680"/>
    <g class="k-inter">{lab('Interchange or cross-reference', 40, 390, cls='big')}
    {box(60, 420, 220, 90, 'A part number')}{arrow(300, 465, 410, 465, cls='o')}{box(430, 420, 230, 90, 'The equivalent')}
    {lab('From another brand, or from the OE number', 360, 560, a='middle', cls='sm')}</g>
    '''

@pic
def sortorder():
    s = lab('On the shelf, left to right', 360, 80, a='middle') + arrow(70, 130, 650, 130, cls='o')
    for i, n in enumerate(('A2760', 'A2760A', 'A2760AX', 'B')):
        s += box(34 + i * 166, 210, 154, 210, n, f'n{i + 1}')
    s += '<path class="o" style="stroke-width:8" d="M20 426 H700"/>'
    s += lab('Character by character', 360, 500, a='middle') + lab('Shorter before longer', 360, 540, a='middle', cls='sm')
    return s

@pic
def hubtable():
    cols = ('Hub part number', 'Hub assembly number', 'Bolt pattern', 'Pilot diameter', 'Inner bearing', 'Outer bearing', 'Capacity')
    x0, cw, top, rh = 30, 94, 260, 64
    s = f'<rect class="b" x="{x0}" y="20" width="{cw*7}" height="{top - 20 + rh*4}" rx="8"/>'
    for c, name in enumerate(cols):
        cx = x0 + c * cw + cw / 2
        k = {0: 'trap', 4: 'inner'}.get(c, '')
        s += f'<text class="t sm {K(k)}" transform="translate({cx + 8} {top - 12}) rotate(-90)">{name}</text>'
        if c: s += f'<path class="o thin" d="M{x0 + c*cw} 20 V{top + rh*4}"/>'
    for r in range(4):
        y = top + r * rh
        s += f'<path class="o thin" d="M{x0} {y} H{x0 + cw*7}"/>'
        for c in range(7):
            cx = x0 + c * cw + cw / 2
            if r == 2 and c == 2: s += f'<text class="t sm" x="{cx}" y="{y + 40}" text-anchor="middle">6 bolt</text>'
            elif r == 2 and c == 6: s += f'<text class="t sm" x="{cx}" y="{y + 40}" text-anchor="middle">3,560</text>'
            else:
                k = {(2, 0): 'trap', (2, 4): 'inner'}.get((r, c), '')
                s += f'<rect class="d thin {K(k)}" x="{cx - 30}" y="{y + 22}" width="60" height="20" rx="6"/>'
    y = top + 2 * rh
    s += f'<rect class="o k-row" x="{x0 + 4}" y="{y + 4}" width="{cw*7 - 8}" height="{rh - 8}" rx="6"/>'
    s += lab('Find the row, then read across', 360, 580, a='middle', k='row')
    return s

# ---------- inventory ----------
@pic
def turnover():
    return f'''
    {lab('Inventory turnover', 360, 110, a='middle')}
    <rect class="b" x="60" y="160" width="600" height="250" rx="14"/>
    {lab('Cost of goods sold', 360, 250, a='middle', cls='big')}
    <path class="o" d="M110 285 H610"/>
    {lab('Average inventory value', 360, 350, a='middle', cls='big')}
    {lab('Higher turns: dollars working harder', 360, 490, a='middle', cls='sm')}
    {lab('Very low turns: dead stock on a shelf', 360, 530, a='middle', cls='sm')}
    '''

def _cans(screen, left):
    """The computer's count, the invoice, and 16 cans on the shelf. The first 12 are the case; left says how many still stand."""
    s = (f'<g class="k-computer"><rect class="b" x="40" y="40" width="270" height="180" rx="12"/><rect class="d" x="58" y="58" width="234" height="144" rx="6"/>'
         f'<path class="o" d="M150 220 V246 M110 248 H240"/>{lab("Computer shows", 175, 100, a="middle", cls="sm")}'
         f'<text class="t" style="font-size:76px" x="175" y="180" text-anchor="middle">{screen}</text></g>')
    s += (f'<g class="k-invoice"><rect class="w" x="400" y="50" width="270" height="150" rx="6"/>'
          f'{dk("Invoice", 424, 96, size=30)}{dk("1 can", 424, 150, size=40)}</g>')
    for i in range(16):
        x, y = 62 + (i % 8) * 76, 320 + (i // 8) * 120
        gone = i < 16 - left
        k = 'case' if i < 12 else 'rest'
        cls = 'o thin dash' if gone else 'b'
        s += f'<g class="k-{k}"><rect class="{cls}" x="{x}" y="{y}" width="56" height="84" rx="6"/>' + ('' if gone else f'<path class="o thin" d="M{x} {y+14} H{x+56}"/>') + '</g>'
    s += '<path class="o" style="stroke-width:7" d="M40 410 H680 M40 530 H680"/>'
    s += lab(f'On the shelf: {left}', 360, 590, a='middle', k='shelf')
    return s

@pic
def cans_before(): return _cans(16, 16)
@pic
def cans_after(): return _cans(15, 4)

@pic
def fifo(m=0):   # m: the front box sells, the rest move up one place, a new box comes in at the back
    s = lab('First in, first out', 360, 80, a='middle', cls='big')
    for i in range(6):
        k = 'old' if i < 3 else 'new'
        o = 1 - m if i == 0 else m if i == 5 else 1
        s += f'<rect class="b k-{k}" style="opacity:{o:.2f}" x="{110 + (i - m)*100:.1f}" y="300" width="88" height="110" rx="6"/>'
    s += '<path class="o" style="stroke-width:8" d="M90 416 H640"/>'
    s += f'<path class="o thin k-old" d="M110 286 V274 H398 V286"/>{lab("Existing stock", 254, 250, k="old", a="middle")}'
    s += f'<path class="o thin k-new" d="M410 286 V274 H598 V286"/>{lab("New stock", 504, 250, k="new", a="middle")}'
    s += arrow(700, 355, 612, 355, 'new', cls='o') + arrow(100, 355, 24, 355, 'old', cls='o')
    s += lab('Front of the shelf', 100, 470, cls='sm') + lab('Back', 640, 470, a='end', cls='sm')
    s += lab('New stock goes behind', 360, 560, k='new', a='middle')
    return s

@pic
def core(m=0):   # m: the old part goes back to the vendor
    return f'''
    <g class="k-invoice"><rect class="w" x="40" y="80" width="250" height="330" rx="6"/>{dk('Invoice', 62, 128, size=30)}
    <rect x="62" y="160" width="190" height="14" rx="5" style="fill:#8793A0"/><rect x="62" y="196" width="150" height="14" rx="5" style="fill:#8793A0"/></g>
    <g class="k-charge"><rect class="b" x="56" y="250" width="218" height="56" rx="8"/>{lab('Core charge', 165, 288, a='middle')}</g>
    <g class="k-part"><rect class="b" x="430" y="70" width="130" height="44" rx="10"/><rect class="b" x="400" y="110" width="210" height="110" rx="18"/>
    <rect class="b" x="610" y="138" width="50" height="54" rx="6"/><path class="o thin" d="M440 110 V220 M570 110 V220"/>{lab('The core', 505, 266, a='middle')}</g>
    <g class="k-tag"><path class="o thin" d="M410 210 L372 318"/><rect class="w" x="322" y="318" width="100" height="46" rx="6"/>{dk('Tag', 372, 350, a='middle')}</g>
    <g class="k-vendor">{arrow(545, 290, 545, 420, cls='o')}<path class="o" style="stroke:#17202A;stroke-width:5;stroke-dasharray:5 14;stroke-linecap:butt;{flow(m)}" d="M545 290 V406"/>{box(430, 430, 230, 120, 'Vendor')}{lab('Needs that part back', 545, 596, a='middle', cls='sm')}</g>
    '''

# ---------- merchandising ----------
@pic
def display():
    s = '<rect class="b" x="50" y="50" width="330" height="66" rx="8"/><rect class="d" x="300" y="62" width="62" height="42" rx="5"/>'
    s += lab('Counter', 120, 92) + lab('Register', 331, 150, a='middle', cls='sm')
    s += f'<g class="k-impulse"><rect class="b" x="392" y="50" width="64" height="66" rx="6"/><path class="o thin" d="M392 72 H456 M392 94 H456"/></g>'
    s += lab('Impulse items', 480, 78, k='impulse') + lab('At the counter and', 480, 108, k='impulse', cls='sm') + lab('near the register', 480, 134, k='impulse', cls='sm')
    for i, x in enumerate((70, 210, 350)):
        s += f'<rect class="b" x="{x}" y="270" width="60" height="290" rx="4"/>'
        s += f'<rect class="b k-endcap" x="{x - 8}" y="226" width="76" height="40" rx="4"/>'
    s += f'<g class="k-cross"><rect class="b" x="350" y="390" width="60" height="50"/><rect class="b" x="350" y="440" width="60" height="50"/></g>'
    s += lab('End caps', 450, 236, 420, 246, 'endcap') + lab('Seasonal items,', 450, 266, k='endcap', cls='sm') + lab('ahead of the season', 450, 292, k='endcap', cls='sm')
    s += lab('Brake pads', 450, 424, 412, 415, 'cross') + lab('Brake cleaner', 450, 474, 412, 465, 'cross')
    s += lab('Related items, side by side', 450, 520, k='cross', cls='sm')
    s += lab('Aisles', 240, 610, a='middle', cls='sm')
    return s

@pic
def shelf():
    s = '<rect class="o" x="40" y="50" width="400" height="560" rx="6"/>'
    for r, y in enumerate((170, 300, 430, 560)):
        g = ('faced', 'eye', '', '')[r]
        s += f'<g class="{K(g)}">'
        for i in range(5):
            x = 58 + i * 76
            if r == 2 and i == 3: s += f'</g><rect class="o thin dash k-gap" x="{x}" y="{y - 86}" width="60" height="82" rx="4"/><g class="{K(g)}">'
            elif r == 3 and i == 1: s += f'</g><rect class="w k-faded" x="{x}" y="{y - 86}" width="60" height="82" rx="4" style="fill:#5B6874"/><g class="{K(g)}">'
            else: s += f'<rect class="b" x="{x}" y="{y - 86}" width="60" height="82" rx="4"/>'
        s += f'</g><rect class="d thin" x="40" y="{y}" width="400" height="20"/>'
        s += ''.join(f'<rect class="w k-price" x="{72 + i*76}" y="{y + 4}" width="32" height="12" rx="2" style="stroke-width:1"/>' for i in range(5) if not (r == 2 and i == 3))
    s += lab('Faced and fronted', 462, 120, 422, 128, 'faced')
    s += lab('Clearly priced', 462, 196, 408, 180, 'price')
    s += lab('Eye level', 462, 250, 422, 258, 'eye') + lab('Premium position', 462, 280, k='eye', cls='sm')
    s += lab('A gap', 462, 380, 348, 388, 'gap') + lab('Reads as out of stock', 462, 410, k='gap', cls='sm')
    s += lab('Faded packaging', 462, 510, 196, 518, 'faded') + lab('Pull it', 462, 540, k='faded', cls='sm')
    return s

MOTION.update({'fifo': ('loop', 45), 'core': ('loop', 8)})

SLIDES.update({
 (2, 'Related sales'): ['timing:belt+pump', None, None, 'timing:pump', 'caliper:hardware', 'fuel:filter'],
 (2, 'Core charges'): ['core:charge', 'core:part', 'core:charge', None, 'core:vendor', 'core:charge'],
 (2, 'Electronic parts'): 'module:pcm',
 (2, 'The VIN: 17 characters'): ['vin', 'vin:mfr', 'vin:desc', 'vin:check', 'vin:year', 'vin:plant', 'vin:serial'],
 (2, 'The positions the test asks about'): ['vin:year+p8', 'vin:p8', 'yearcodes:never', 'yearcodes:a', 'yearcodes:l+s+t'],
 (2, 'Where is the VIN?'): ['vinloc:dash', 'vinloc:jamb', 'labels:dash', None, 'labels:jamb', 'labels:dash'],
 (2, 'Why the production date matters'): ['splitdate', None, None, 'vinloc:glove+trunk+jamb', None, None],
 (2, 'Body styles: know your cabs'): ['cabs:regular', 'cabs:extended', 'cabs:crew', 'cabs', 'cabs:crew'],
 (2, 'Catalog skills: every lookup'): ['lookup:start', 'lookup:narrow', 'lookup:foot', None, None],
 (2, 'Application versus interchange'): ['interchange:app', 'interchange:inter', None, None, None, None],
 (2, 'Alphanumeric sorting'): ['sortorder', None, 'sortorder:n1+n2', 'sortorder:n3', 'sortorder:n4', 'sortorder'],
 (2, 'Reading catalog tables'): ['hubtable', 'hubtable:row', 'hubtable:row+inner', 'hubtable:trap', 'hubtable:inner'],
 (2, 'Inventory turnover'): 'turnover',
 (2, 'The inventory math question'): ['cans-before:computer', 'cans-before:invoice', 'cans-before:case', 'cans-after:computer', 'cans-after:rest+shelf', 'cans-after'],
 (2, 'Stock rotation'): ['fifo', 'fifo:new', 'fifo', None, None, None],
 (2, 'Cores'): ['core:part', None, 'core:tag+invoice', 'core:part+invoice'],
 (2, 'Merchandising: displays'): ['display', 'display:impulse', 'display:endcap', None, 'display:cross'],
 (2, 'Shelf rules'): ['shelf:price', 'shelf:faced', 'shelf:gap', 'shelf:eye', 'shelf', 'shelf:faded'],
})
