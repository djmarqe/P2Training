"""Drawings for episode 1, The test and the math. See art.py for how drawings and SLIDES work.

Several drawings here build up in steps (name1, name2, ...) so a worked example's numbers
only appear once the audio has said them."""
import math
from art import pic, lab, dim, arrow, cross, K, SLIDES, PICS, MOTION, WHERE

def steps(name, n, fn, first=1, moves=False):
    """Register name{first}..name{n}; fn(i) draws everything up to step i. moves: fn(i, m) also takes the motion point m."""
    for i in range(first, n + 1): PICS[f'{name}{i}'] = (lambda m=0, i=i: fn(i, m)) if moves else (lambda i=i: fn(i))

# ---- the test at a glance: 1 = questions and time, 2 = adds the pace ----
def _glance(step, m=0):   # m: the long hand goes once round the clock
    w = round(600 * 75 / 85)
    ticks = ''.join(f'<path class="o thin k-time" d="M{200+82*math.sin(a):.1f} {440-82*math.cos(a):.1f} L{200+94*math.sin(a):.1f} {440-94*math.cos(a):.1f}"/>'
                    for a in (i * math.pi / 6 for i in range(12)))
    s = f'''
    {lab('85 questions', 360, 66, k='total', a='middle', cls='big')}{dim(60, 96, 660, 96, 'total')}
    <rect class="b k-scored" x="60" y="122" width="{w}" height="72" rx="6"/>
    <rect class="d k-research" x="{60+w}" y="122" width="{600-w}" height="72" rx="6"/>
    {lab('75 count', 60 + w/2, 168, k='scored', a='middle')}{lab('10', 60 + w + (600-w)/2, 168, k='research', a='middle')}
    {lab('Your score', 60 + w/2, 228, k='scored', a='middle', cls='sm')}{lab("Don't count", 660, 228, k='research', a='end', cls='sm')}
    <circle class="b k-time" cx="200" cy="440" r="100"/>{ticks}
    <path class="o k-time" transform="rotate({360*m:.1f} 200 440)" d="M200 440 V372"/><path class="o k-time" d="M200 440 L246 466"/><circle class="dot k-time" cx="200" cy="440" r="7"/>
    {lab('90 minutes', 340, 426, k='time', cls='big')}'''
    if step >= 2:
        s += lab('About 63 seconds each', 340, 474, k='pace') + lab('No calculator', 340, 516, k='calc')
    return s
steps('testglance', 2, _glance, moves=True)

# ---- the seven content areas ----
@pic
def blueprint():
    rows = [('Vehicle systems', 40, ', 53%', 'vs+big3'), ('Customer relations and sales skills', 11, ', 15%', 'cr+big3'),
            ('General operations', 10, ', 13%', 'go+big3'), ('Catalog and information systems', 6, '', 'cat+small4'),
            ('Vehicle identification', 3, '', 'vid+small4'), ('Inventory management', 3, '', 'inv+small4'),
            ('Merchandising', 2, '', 'mer+small4')]
    s = ''
    for i, (name, n, pct, k) in enumerate(rows):
        y = 62 + 82 * i
        s += (lab(name, 40, y, k=k) + f'<rect class="b {K(k)}" x="40" y="{y+12}" width="{n*13}" height="28" rx="5"/>'
              + lab(f'{n}{pct}', 40 + n*13 + 14, y + 35, k=k))
    return s

# ---- the five question formats, one more row each step ----
def _formats(step):
    rows = [('Direct question', 'Stem, four choices, one right answer'), ('EXCEPT', 'Three are true. Find the false one'),
            ('Parts Specialist A and B', 'A only, B only, both, or neither'), ('Most likely, least likely', 'Ranking probability, not truth'),
            ('Illustration', 'Identify a part, or a feature of it')]
    s = ''
    for i, (name, cap) in enumerate(rows[:step], 1):
        y = 26 + 119 * (i - 1)
        s += (f'<rect class="b k-f{i}" x="30" y="{y}" width="660" height="102" rx="12"/>'
              + lab(str(i), 76, y + 66, k=f'f{i}', a='middle', cls='big') + lab(name, 124, y + 46, k=f'f{i}') + lab(cap, 124, y + 80, k=f'f{i}', cls='sm'))
    return s
steps('formats', 5, _formats)

# ---- the Specialist A and B trap example ----
def _abex(step):
    s = lab('Customer objects to the price', 360, 62, a='middle') + lab('of a premium product', 360, 96, a='middle')
    if step >= 2:
        s += ('<rect class="b k-a" x="40" y="140" width="640" height="150" rx="12"/>' + lab('A', 86, 232, k='a', a='middle', cls='big')
              + lab('Explain the features', 136, 205, k='a') + lab('and benefits', 136, 240, k='a'))
    if step >= 3:
        s += ('<rect class="b k-b" x="40" y="320" width="640" height="150" rx="12"/>' + lab('B', 86, 412, k='b', a='middle', cls='big')
              + lab('Tell the customer the cheaper', 136, 385, k='b') + lab('option may not be as safe', 136, 420, k='b'))
    if step >= 4: s += cross(625, 395, 24)
    if step >= 5:
        s += ('<path class="o k-a" style="stroke-width:9" d="M600 216 l18 20 l32 -44"/>' + lab('Answer: A only', 360, 560, k='ans', a='middle', cls='big'))
    return s
steps('abex', 5, _abex)

# ---- margin versus markup: one bar, cost plus profit makes the selling price ----
def _mbar(nums, rows):
    t = (lambda a, b: b) if nums else (lambda a, b: a)
    s = f'''
    {lab(t('Selling price', '$60 selling price'), 360, 92, k='price', a='middle')}{dim(60, 118, 660, 118, 'price')}
    <rect class="b k-cost" x="60" y="146" width="300" height="86" rx="6"/><rect class="d k-profit" x="360" y="146" width="300" height="86" rx="6"/>
    {lab(t('Cost', '$30 cost'), 210, 199, k='cost', a='middle')}{lab(t('Profit', '$30 profit'), 510, 199, k='profit', a='middle')}'''
    if rows >= 2: s += lab(t('Markup = profit ÷ cost', 'Markup: $30 ÷ $30 = 100%'), 360, 350, k='markup', a='middle', cls='big')
    if rows >= 3: s += lab(t('Margin = profit ÷ selling price', 'Margin: $30 ÷ $60 = 50%'), 360, 450, k='margin', a='middle', cls='big')
    return s
steps('mm', 3, lambda i: _mbar(False, i))
steps('mn', 3, lambda i: _mbar(True, i))

# ---- cost to selling price, both directions ----
def _pc(step):
    s = lab('Given a margin: divide', 360, 62, k='mhead', a='middle') + lab('Price = cost ÷ (1 − margin)', 360, 128, k='mformula', a='middle', cls='big')
    if step >= 2: s += lab('$48 ÷ 0.6 = $80', 360, 214, k='mex', a='middle', cls='big') + lab('$48 cost, 40% margin', 360, 250, k='mex', a='middle', cls='sm')
    if step >= 3:
        s += ('<path class="lead" d="M60 300 H660"/>' + lab('Given a markup: multiply', 360, 362, k='khead', a='middle')
              + lab('Price = cost × (1 + markup)', 360, 428, k='kformula', a='middle', cls='big'))
    if step >= 4: s += lab('$48 × 1.4 = $67.20', 360, 514, k='kex+trap', a='middle', cls='big') + lab('$48 cost, 40% markup', 360, 550, k='kex', a='middle', cls='sm')
    if step >= 5: s += lab('The trap answer on a margin question', 360, 602, k='trap', a='middle')
    return s
steps('pc', 5, _pc)

# ---- stacked discounts multiply ----
def _ds(step):
    s = ('<rect class="b k-full" x="60" y="60" width="600" height="54" rx="6"/>' + lab('Price', 80, 96, k='full')
         + lab('20% off', 60, 162, k='first', cls='sm') + '<rect class="b k-first" x="60" y="174" width="480" height="54" rx="6"/>'
         + lab('Pay 80%', 80, 210, k='first') + lab('× 0.8', 560, 210, k='first'))
    if step >= 2:
        s += (lab('then 10% off', 60, 276, k='second', cls='sm') + '<rect class="b k-second" x="60" y="288" width="432" height="54" rx="6"/>'
              + lab('× 0.9', 512, 324, k='second'))
    if step >= 3: s += lab('0.8 × 0.9 = 0.72', 360, 440, k='total', a='middle', cls='big')
    if step >= 4: s += lab('28% total discount', 360, 520, k='off', a='middle', cls='big') + lab('Not 30%', 360, 560, k='off', a='middle')
    return s
steps('ds', 4, _ds)

def _tag(x, y, text, k, cls='b'):
    return f'<rect class="{cls} {K(k)}" x="{x}" y="{y}" width="170" height="84" rx="12"/>' + lab(text, x + 85, y + 56, k=k, a='middle', cls='big')

def _de(step):
    s = _tag(40, 150, '$150', 'start') + lab('20% off, then 10% off', 360, 80, a='middle')
    if step >= 2: s += arrow(218, 192, 266, 192, 's1') + lab('× 0.8', 242, 140, k='s1', a='middle', cls='sm') + _tag(275, 150, '$120', 's1')
    if step >= 3:
        s += (arrow(453, 192, 501, 192, 's2') + lab('× 0.9', 477, 140, k='s2', a='middle', cls='sm') + _tag(510, 150, '$108', 's2')
              + lab('The customer pays', 595, 272, k='s2', a='middle', cls='sm'))
    if step >= 4:
        s += (_tag(275, 400, '$105', 'trap', 'd') + cross(500, 442, 26) + lab('The trap answer', 360, 530, k='trap', a='middle')
              + lab('Adding the discounts to 30%', 360, 564, k='trap', a='middle', cls='sm'))
    return s
steps('de', 4, _de)

# ---- battery value: cost per month of warranty ----
def _bv(step):
    s = '<g class="k-four">' + ''.join(
        f'<rect class="b" x="{x-50}" y="52" width="100" height="62" rx="6"/><rect class="b" x="{x-34}" y="40" width="16" height="12"/><rect class="b" x="{x+18}" y="40" width="16" height="12"/>'
        for x in (105, 275, 445, 615)) + '</g>'
    if step >= 1: s += lab('Price ÷ months = cost per month', 360, 190, k='formula', a='middle', cls='big')
    def card(x, k, price, months, per):
        cx = x + 150
        return (f'<rect class="b k-{k}" x="{x}" y="236" width="300" height="330" rx="14"/>' + lab(price, cx, 300, k=k, a='middle', cls='big')
                + lab(f'{months} month warranty', cx, 346, k=k, a='middle') + f'<path class="lead k-{k}" d="M{x+40} 380 H{x+260}"/>'
                + lab(per, cx, 446, k=k, a='middle', cls='big') + lab('a month', cx, 482, k=k, a='middle'))
    if step >= 2: s += card(40, 'a', '$89.95', 36, '$2.50')
    if step >= 3: s += card(380, 'b', '$179.95', 84, '$2.14')
    if step >= 4: s += lab('Best value', 530, 538, k='best', a='middle')
    return s
steps('bv', 4, _bv, first=0)

# ---- one inch in eighths and sixteenths ----
@pic
def ruler():
    X = lambda sixteenths: 60 + 37.5 * sixteenths
    s = lab('1 inch', 360, 150, a='middle') + dim(60, 176, 660, 176) + '<rect class="b" x="60" y="300" width="600" height="84" rx="4"/>'
    eighths = {2: ('1/8', '0.125', 'e1'), 4: ('1/4', '0.25', 'q1'), 6: ('3/8', '0.375', 'e3'), 8: ('1/2', '0.5', 'h'),
               10: ('5/8', '0.625', 'e5'), 12: ('3/4', '0.75', 'q3')}
    sixteenths = {1: ('1/16 = 0.0625', 's1', 554), 3: ('3/16 = 0.1875', 's3', 500), 5: ('5/16 = 0.3125', 's5', 446)}
    for i in range(1, 16):
        k = eighths[i][2] if i in eighths else sixteenths[i][1] if i in sixteenths else ''
        ln = 56 if i == 8 else 46 if i % 4 == 0 else 34 if i % 2 == 0 else 20
        s += f'<path class="o thin {K(k)}" d="M{X(i)} 300 v{ln}"/>'
    for i, (frac, dec, k) in eighths.items():
        s += lab(frac, X(i), 246, k=k, a='middle') + lab(dec, X(i), 278, k=k, a='middle', cls='sm')
    for i, (text, k, y) in sixteenths.items():
        s += f'<path class="lead {K(k)}" d="M{X(i)} 384 V{y-12}"/>' + lab(text, X(i) + 10, y - 10, k=k)
    return s

# ---- conversions: an inch in millimeters, a quart and a gallon in liters, then seven quarts ----
def _conv(step):
    mm = ''.join(f'<path class="o thin k-inch" d="M{60+10*i} 126 v{16 if i % 5 == 0 else 9}"/>' for i in range(26))
    s = lab('1 inch = 25.4 millimeters', 60, 62, k='inch') + '<rect class="b k-inch" x="60" y="84" width="254" height="42" rx="3"/>' + mm
    if step >= 2:
        s += ('<g class="k-quart"><rect class="b" x="184" y="226" width="32" height="30" rx="4"/><rect class="b" x="150" y="256" width="100" height="180" rx="16"/></g>'
              + lab('Quart', 200, 478, k='quart', a='middle') + lab('0.946 liters', 200, 510, k='quart', a='middle', cls='sm'))
    if step >= 3:
        s += ('<g class="k-gallon"><rect class="b" x="456" y="206" width="40" height="34" rx="4"/><rect class="b" x="390" y="240" width="190" height="196" rx="18"/>'
              '<path class="o" d="M580 290 h22 q14 0 14 14 v52 q0 14 -14 14 h-22"/></g>'
              + lab('Gallon', 485, 478, k='gallon', a='middle') + lab('3.785 liters', 485, 510, k='gallon', a='middle', cls='sm'))
    if step >= 4: s += lab('7 quarts = 1 gallon + 3 quarts', 360, 572, k='seven', a='middle', cls='big') + lab('One gallon is four quarts', 360, 608, k='seven', a='middle', cls='sm')
    return s
steps('conv', 4, _conv)

# ---- bearing undersizes: count the decimal places ----
def _us(step):
    s = ('<path class="o" style="stroke-width:18" d="M250 150 A110 110 0 0 1 470 150"/><path class="o" style="stroke-width:18" d="M250 182 A110 110 0 0 0 470 182"/>'
         + lab('Undersizes, in thousandths of an inch', 360, 352, a='middle'))
    if step >= 2: s += lab('0.010', 300, 424, k='t10', a='end', cls='big') + lab('ten thousandths', 326, 420, k='t10')
    if step >= 3: s += lab('0.020', 300, 478, k='t20', a='end', cls='big') + lab('twenty thousandths', 326, 474, k='t20')
    if step >= 4:
        s += ('<path class="lead" d="M60 510 H660"/>' + lab('0.0002', 60, 566, k='four', cls='big') + lab('0.002', 232, 566, k='four', cls='big')
              + lab('0.020', 390, 566, k='four+pick', cls='big') + lab('0.200', 548, 566, k='four', cls='big') + lab('Four different parts', 360, 608, k='four', a='middle', cls='sm'))
    return s
steps('us', 4, _us)

# ---- micrometer: 0.275 on the sleeve plus 12 on the thimble ----
def _mic(step):
    lines = ''.join(f'<path class="o thin k-lines" d="M{260+12*i} 310 v{-22 if i % 4 == 0 else -13}"/>' for i in range(12))
    nums = ''.join(f'<text class="t sm k-num" x="{260+48*i}" y="{284}" text-anchor="middle">{i}</text>' for i in range(3))
    th = ''.join(f'<path class="o thin k-thimble" d="M394 {310-(v-12)*11} h{20 if v % 5 == 0 else 12}"/>' for v in range(8, 17))
    s = f'''
    <path d="M78 336 C78 480 258 480 258 346" fill="none" stroke="#AEB9C4" stroke-width="42" stroke-linecap="butt"/>
    <path d="M78 336 C78 480 258 480 258 346" fill="none" stroke="#2E3C4A" stroke-width="34" stroke-linecap="butt"/>
    <rect class="b" x="56" y="292" width="44" height="46" rx="4"/><rect class="w" x="100" y="302" width="24" height="16"/>
    <rect class="w" x="150" y="302" width="96" height="16"/>
    <rect class="b k-sleeve" x="240" y="260" width="170" height="100" rx="4"/><path class="o thin k-sleeve" d="M250 310 H394"/>{lines}{nums}
    <path class="b k-thimble" d="M394 252 L414 236 H580 V384 H414 L394 368 Z"/>{th}
    <text class="t sm k-thimble" x="424" y="{310-3*11+7}">15</text><text class="t sm k-thimble" x="424" y="{310+2*11+7}">10</text>
    <rect class="b" x="580" y="282" width="40" height="56" rx="6"/>
    {lab('Number on the sleeve', 200, 110, 356, 266, 'num', a='middle')}
    {lab('Lines on the barrel, 25 thousandths each', 400, 500, 326, 303, 'lines', a='middle')}
    {lab('Thimble, in thousandths', 540, 110, 500, 236, 'thimble', a='middle')}
    {arrow(470, 310, 422, 310, 'thimble')}{lab('12', 480, 319, k='thimble')}'''
    if step >= 2: s += lab('0.275 + 0.012 = 0.287', 360, 580, k='sum', a='middle', cls='big')
    return s
steps('mic', 2, _mic)

# ---- safety ----
@pic
def safety():
    sds = ('<g class="k-sds"><path class="w" d="M70 40 H160 L190 70 V200 H70 Z"/><path class="o thin" d="M160 40 V70 H190"/>'
           '<text class="t big" x="130" y="118" text-anchor="middle" style="fill:#17202A">SDS</text>'
           '<path class="o thin" style="stroke:#6F7D8B" d="M88 142 H172 M88 160 H172 M88 178 H150"/></g>'
           + lab('Safety data sheet', 130, 236, k='sds', a='middle', cls='sm') + lab('16 sections', 130, 262, k='sds', a='middle', cls='sm'))
    cab = ('<g class="k-cabinet"><rect class="b" x="295" y="40" width="130" height="160" rx="6"/><path class="o thin" d="M360 40 V200 M346 112 v20 M374 112 v20"/>'
           '<path class="o" d="M393 62 q-17 22 -17 36 a17 17 0 0 0 34 0 q0 -14 -17 -36 Z"/></g>'
           + lab('Flammables', 360, 236, k='cabinet', a='middle', cls='sm') + lab('Approved cabinet', 360, 262, k='cabinet', a='middle', cls='sm'))
    rec = ('<g class="k-recycle"><rect class="b" x="535" y="48" width="110" height="152" rx="10"/><ellipse class="b" cx="590" cy="48" rx="55" ry="12"/>'
           '<path class="o thin" d="M535 98 H645 M535 150 H645"/></g>'
           + lab('Used oil, antifreeze,', 590, 236, k='recycle', a='middle', cls='sm') + lab('old batteries: recycle', 590, 262, k='recycle', a='middle', cls='sm'))
    soda = ('<g class="k-soda"><rect class="b" x="180" y="350" width="130" height="150" rx="6"/><path class="o thin" d="M180 382 H310"/>'
            '<text class="t sm" x="245" y="436" text-anchor="middle">Baking</text><text class="t sm" x="245" y="464" text-anchor="middle">soda</text></g>'
            + lab('Neutralizes', 245, 538, k='soda', a='middle', cls='sm') + lab('battery acid', 245, 564, k='soda', a='middle', cls='sm'))
    lift = ('<g class="k-lift"><circle class="b" cx="452" cy="362" r="17"/>'
            '<path class="o" d="M455 380 L440 432 L488 446 L474 500 M452 396 L520 426"/>'
            '<rect class="b" x="520" y="398" width="60" height="52" rx="4"/><path class="o thin" d="M420 500 H600"/></g>'
            + lab('Lift with your knees,', 500, 538, k='lift', a='middle', cls='sm') + lab('not your back', 500, 564, k='lift', a='middle', cls='sm'))
    return sds + cab + rec + soda + lift

# ---- purchase order: from the buyer to the seller ----
@pic
def po(m=0):   # m: the order travels from the buyer to the seller
    rows = ''.join(f'<path class="o thin" style="stroke:#6F7D8B" d="M270 {y} H360 M394 {y} H450"/>' for y in (226, 252, 278))
    x = 250 + 190 * m
    return f'''
    <g class="k-doc" style="opacity:{min(1, 5*m, 5*(1-m)):.2f}"><rect class="w" x="{x:.1f}" y="424" width="30" height="40" rx="3"/>
    <path class="o thin" style="stroke:#6F7D8B" d="M{x+6:.1f} 436 h18 m-18 9 h18 m-18 9 h12"/></g>
    <g class="k-doc"><rect class="w" x="240" y="96" width="240" height="220" rx="6"/>
    <text class="t" x="360" y="138" text-anchor="middle" style="fill:#17202A">Purchase order</text>
    <text class="t sm" x="270" y="196" style="fill:#3A4856">Quantity</text><text class="t sm" x="394" y="196" style="fill:#3A4856">Price</text>{rows}</g>
    <rect class="b k-buyer" x="40" y="390" width="200" height="110" rx="12"/>{lab('Buyer', 140, 456, k='buyer', a='middle', cls='big')}
    <rect class="b k-seller" x="480" y="390" width="200" height="110" rx="12"/>{lab('Seller', 580, 456, k='seller', a='middle', cls='big')}
    {arrow(250, 445, 470, 445, 'doc', cls='o')}
    {lab("The buyer's written authorization", 360, 556, k='doc', a='middle')}{lab('Commercial accounts', 580, 372, k='seller', a='middle', cls='sm')}
    '''

MOTION.update({'testglance1': ('loop', 45), 'testglance2': ('loop', 45), 'po': ('loop', 45)})
WHERE.update({'bv0': 'battery', 'us1': 'engine'})

SLIDES.update({
 (1, 'The test at a glance'): ['testglance1:total+time', 'testglance1:research', None, 'testglance1:scored'],
 (1, 'Answer every question'): 'testglance1:total',
 (1, 'The big three'): ['blueprint', 'blueprint:big3', 'blueprint:vs', 'blueprint:cr', 'blueprint:go'],
 (1, 'The four small areas'): ['blueprint:cat', 'blueprint:vid', 'blueprint:inv', 'blueprint:mer', 'blueprint:small4', 'blueprint:vs+go'],
 (1, 'Five question formats'): ['formats1', 'formats1:f1', None, None],
 (1, '2. The EXCEPT question'): 'formats2:f2',
 (1, '3. Parts Specialist A and B'): 'formats3:f3',
 (1, 'The trap, a real example'): ['abex1', 'abex2:a', 'abex3:b', 'abex4:b', 'abex5:a+ans'],
 (1, '4. Most likely and least likely'): 'formats4:f4',
 (1, '5. Illustration questions'): ['formats5:f5', None, 'exhaust:hangers', None, None],
 (1, 'Timing'): ['testglance2:time+pace', 'testglance2', None, 'testglance2:calc', None],
 (1, 'Margin versus markup'): ['mm1', 'mm1:profit', 'mm2:markup+cost', 'mm3:margin+price'],
 (1, 'Same part, two answers'): ['mn1', 'mn2:markup+cost', 'mn3:margin+price', 'mn3:markup+margin', 'mn3:margin'],
 (1, 'Remember it, then find the price'): ['mm3:margin+price', 'mm3:markup+cost', 'pc1:mhead', 'pc1:mformula', 'pc2:mex'],
 (1, 'Given a markup instead'): ['pc3:khead', 'pc3:kformula', 'pc4:kex', 'pc5:trap', None],
 (1, 'Discounts'): ['ds1:first', 'ds1', 'ds2:second', 'ds3:total', 'ds4:off'],
 (1, 'Discount example'): ['de1:start', 'de2:s1', 'de3:s2', None, 'de4:trap'],
 (1, 'Battery value questions'): ['bv0:four', 'bv1:formula', None, 'bv2:a', 'bv3:b', 'bv4:b+best'],
 (1, 'Eighths and sixteenths, cold'): ['ruler:e1+q1', 'ruler:e3+h', 'ruler:e5+q3', 'ruler:s1', 'ruler:s3+s5', 'ruler:e5'],
 (1, 'Conversions'): ['conv1:inch', 'conv2:quart', 'conv3:gallon', 'conv3', None, 'conv4:seven'],
 (1, 'Bearing undersizes'): ['us1', 'us2:t10', 'us3:t20', 'us4:four', 'us4:pick+t20'],
 (1, 'Micrometers'): ['mic1', 'mic1:num', 'mic1:lines', 'mic1:thimble', 'mic2:sum', 'mic2'],
 (1, 'Safety'): ['safety:sds', None, 'safety:cabinet', 'safety:recycle', 'safety:soda', 'safety:lift'],
 (1, 'The purchase order'): ['po:buyer', 'po:doc', 'po:seller', 'po', None, 'po:buyer+doc'],
})
