"""The see-through car that shows where a part sits before its own drawing appears. See art.py.

A drawing gets a place with WHERE['drawing'] = 'place'. Each place below is the car with some of
its parts lit, a label and a ring; the build holds on it, then zooms in on the ring.
"""
from art import PICS, K, lab

def _wheel(cx, k, wk, disc=True):
    """A wheel you can see through: tire and rim (lit as wk), and its brake (lit as k), a disc with a caliper or a drum."""
    brake = (f'<path class="b {K(k)}" d="M{cx+12} 376 Q{cx+38} 386 {cx+40} 412 L{cx+22} 414 Q{cx+20} 398 {cx+4} 392 Z"/>' if disc
             else f'<circle class="o thin {K(k)}" cx="{cx}" cy="408" r="21"/>')
    return (f'<circle class="o {K(wk)}" cx="{cx}" cy="408" r="62"/><circle class="o thin {K(wk)}" cx="{cx}" cy="408" r="44"/>'
            f'<circle class="b {K(k)}" cx="{cx}" cy="408" r="30"/><circle class="d thin" cx="{cx}" cy="408" r="8"/>' + brake)

def _car():
    return ('<text class="t big" x="360" y="92" text-anchor="middle">Where it is on the car</text>'
            '<path class="o" d="M60 400 L60 352 Q62 322 110 312 L232 292 L302 216 Q320 200 350 200 L470 200 Q510 202 540 236 '
            'L590 290 L650 300 Q668 304 668 330 L668 400 L600 400 A70 70 0 0 0 460 400 L260 400 A70 70 0 0 0 120 400 Z"/>'
            '<path class="o thin" d="M316 224 L352 216 L400 216 L400 286 L262 286 Z M414 216 L468 216 Q500 218 520 240 L556 286 L414 286 Z"/>'
            '<path class="o thin" d="M30 472 L690 472"/>'
            '<rect class="b k-radiator" x="84" y="324" width="12" height="56" rx="3"/>'
            '<g class="k-engine"><rect class="b" x="112" y="324" width="116" height="60" rx="6"/><rect class="b" x="124" y="312" width="92" height="14" rx="4"/></g>'
            '<rect class="b k-condenser" x="74" y="332" width="6" height="44" rx="2"/>'
            '<path class="o thin k-belt" d="M114 336 V372 M130 336 V372"/>'
            '<circle class="b k-alternator" cx="122" cy="336" r="8"/><circle class="b k-compressor" cx="122" cy="372" r="8"/>'
            '<rect class="b k-starter" x="202" y="372" width="26" height="10" rx="4"/>'
            '<rect class="b k-battery" x="222" y="298" width="24" height="18" rx="3"/>'
            '<rect class="b k-lamps" x="64" y="338" width="7" height="14" rx="3"/><rect class="b k-lamps" x="657" y="316" width="8" height="18" rx="3"/>'
            '<rect class="b k-dash" x="252" y="290" width="36" height="26" rx="5"/>'
            '<path class="o thin k-fuelline" d="M396 352 L380 322 H250 L228 336"/>'
            '<path class="b k-trans" d="M230 330 L262 334 L335 348 L335 376 L262 388 L230 388 Z"/>'
            '<path class="b k-shaft" d="M335 356 L492 394 L492 406 L335 368 Z"/>'
            '<ellipse class="b k-diff" cx="510" cy="404" rx="24" ry="20"/>'
            '<rect class="b k-tank" x="396" y="338" width="60" height="32" rx="8"/>'
            '<rect class="b k-canister" x="462" y="340" width="20" height="24" rx="4"/>'
            '<g class="k-exhaust"><path class="o" d="M200 400 L262 424 L380 424 M440 424 L470 424 M592 424 L664 424"/>'
            '<rect class="b" x="290" y="415" width="40" height="18" rx="6"/><rect class="b" x="380" y="413" width="60" height="22" rx="8"/></g>'
            '<g class="k-strut"><path class="o" d="M190 398 L196 328"/><path class="o thin" d="M187 334 L205 340 L186 347 L204 354 L185 361 L203 368"/></g>'
            + _wheel(190, 'fbrake', 'fwheel') + _wheel(530, 'rbrake', 'rwheel', disc=False))

# place -> (lit parts, label, label x, label y, ring x, ring y, ring radius, zoom)
PLACES = {
    'engine':  ('engine', 'Engine', 150, 236, 170, 350, 78, 2.3),
    'cooling': ('radiator', 'Cooling system', 150, 236, 100, 352, 56, 2.3),
    'fuel':    ('tank+fuelline', 'Fuel system', 330, 566, 426, 354, 52, 1.7),
    'exhaust': ('exhaust', 'Exhaust system', 330, 566, 410, 424, 56, 1.6),
    'evap':    ('tank+canister', 'EVAP system', 420, 566, 448, 354, 58, 2.2),
    'dash':    ('dash', 'Evaporator', 150, 236, 270, 303, 44, 2.6),
    'clutch':  ('trans', 'Clutch', 330, 566, 236, 358, 34, 2.6),
    'trans':   ('trans', 'Transmission', 330, 566, 282, 360, 60, 2.3),
    'driveline': ('shaft+diff', 'Drive train', 330, 566, 420, 384, 64, 1.7),
    'brakes':  ('fbrake+rbrake', 'Brakes', 360, 566, 190, 408, 78, 1.15),
    'fbrake':  ('fbrake', 'Disc brake', 250, 566, 190, 408, 80, 2.8),
    'rbrake':  ('rbrake', 'Drum brake', 470, 566, 530, 408, 80, 2.8),
    'susp':    ('strut', 'Suspension', 150, 236, 192, 352, 60, 2.6),
    'wheel':   ('fwheel', 'Wheel', 250, 566, 190, 408, 84, 2.4),
    'ac':      ('condenser+compressor+dash', 'Air conditioning', 150, 236, 110, 354, 60, 2.0),
    'bulbs':   ('lamps', 'Bulbs', 150, 236, 68, 345, 30, 2.2),
    'battery': ('battery', 'Battery', 150, 236, 234, 307, 30, 2.6),
    'charging': ('alternator+starter', 'Alternator and starter', 130, 236, 170, 354, 72, 2.3),
    'belt':    ('belt+alternator+compressor', 'Drive belt', 150, 236, 122, 354, 40, 2.6),
}

def _place(key):
    lit, label, lx, ly, rx, ry, rr, _ = PLACES[key]; k = lit.split('+')[0]
    return (_car() + f'<circle class="{K(k)}" cx="{rx}" cy="{ry}" r="{rr}" fill="none" stroke="none" stroke-width="6"/>'
            + lab(label, lx, ly, rx, ry, k, 'middle'))
for _k in PLACES: PICS[f'car-{_k}'] = (lambda _k=_k: _place(_k))

def spec(key, lit=True):
    """The car drawing for a place, with its parts lit or not."""
    return f'car-{key}' + (':' + PLACES[key][0] if lit else '')
