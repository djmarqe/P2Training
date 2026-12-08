"""Part drawings for the video slides.

A drawing is a function that returns SVG markup for a 720 x 640 box (decorate it with @pic).
Give any part of a drawing class="k-NAME" and a slide can light that part in gold with the
spec "drawing:NAME" or "drawing:NAME+OTHER". Which slide shows which drawing is in SLIDES,
filled in by art_ep1.py to art_ep5.py.

  python art.py sparkplug sparkplug:gap    render these specs, print the PNG paths
  python art.py all                        render every drawing with nothing lit
  python art.py check                      every slide's specs exist and match its bullets

Rendering uses headless Chrome or Edge to turn the SVG into a PNG, cached by content.
"""
import os, sys, subprocess, hashlib, tempfile, threading
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

PW, PH = 720, 640
BG, PANEL, GOLD, GOLDFILL = '#0F151C', '#17202A', '#E5A823', '#6A5215'
CACHE = (os.environ.get('P2VIDEO_WORK') or (tempfile.gettempdir().replace(os.sep, '/') + '/p2video')) + '/art'
BROWSERS = [os.environ.get('P2VIDEO_BROWSER', ''),
            'C:/Program Files/Google/Chrome/Application/chrome.exe',
            'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
            'C:/Program Files/Microsoft/Edge/Application/msedge.exe']

# Shared look. o = outline only, b = metal body, d = dark body (rubber, shadow, holes),
# w = light body (ceramic, plastic, paper), thin = hairline, dash = hidden or flow line,
# t = label text, sm = small text, lead/dot = label leader line (use lab()).
CSS = '''
svg{font-family:Bahnschrift,"Segoe UI",sans-serif;font-variation-settings:"wght" 500,"wdth" 92}
.o{fill:none;stroke:#AEB9C4;stroke-width:4;stroke-linecap:round;stroke-linejoin:round}
.b{fill:#2E3C4A;stroke:#AEB9C4;stroke-width:4;stroke-linecap:round;stroke-linejoin:round}
.d{fill:#0F161D;stroke:#AEB9C4;stroke-width:4;stroke-linecap:round;stroke-linejoin:round}
.w{fill:#D5DCE3;stroke:#AEB9C4;stroke-width:4;stroke-linecap:round;stroke-linejoin:round}
.thin{stroke-width:2}
.dash{stroke-dasharray:10 9}
.t{fill:#C4CCD4;font-size:27px;stroke:none}
.sm{font-size:22px}
.big{font-size:40px;font-variation-settings:"wght" 700,"wdth" 84}
.lead{fill:none;stroke:#6F7D8B;stroke-width:2}
.dot{fill:#6F7D8B;stroke:none}
.ah{fill:#AEB9C4}
.no{fill:none;stroke:#E0625B;stroke-width:9;stroke-linecap:round}
'''

PICS = {}      # drawing name -> function returning SVG markup
SLIDES = {}    # (episode number, slide title) -> spec, or a list with one spec per bullet (None = same as the bullet before)
ANSWERS = {}   # (episode number, turn) -> spec shown beside the answer of a practice or quick-fire question, see art_answers.py

def pic(f):
    PICS[f.__name__.replace('_', '-')] = f
    return f

def K(k):
    """class list for a part name or several: 'a+b' -> 'k-a k-b'"""
    return ' '.join('k-' + x for x in k.split('+') if x)

def lab(text, x, y, tx=None, ty=None, k='', a='start', cls=''):
    """A label with its baseline at x,y. With tx,ty it gets a leader line to that point on the part.
    k ties the label to a part so both light up together. a is start, middle or end."""
    s = ''
    if tx is not None:
        if a == 'middle': lx, ly = x, (y + 9 if ty > y else y - 28)
        else: lx, ly = (x - 8 if a == 'start' else x + 8), y - 9
        s += f'<path class="lead {K(k)}" d="M{lx} {ly} L{tx} {ty}"/><circle class="dot {K(k)}" cx="{tx}" cy="{ty}" r="4.5"/>'
    return s + f'<text class="t {cls} {K(k)}" x="{x}" y="{y}" text-anchor="{a}">{text}</text>'

def dim(x1, y1, x2, y2, k=''):
    """A dimension line with a tick at each end (horizontal or vertical)."""
    if y1 == y2: e = f'M{x1} {y1-9} V{y1+9} M{x2} {y2-9} V{y2+9}'
    else: e = f'M{x1-9} {y1} H{x1+9} M{x2-9} {y2} H{x2+9}'
    return f'<path class="o thin {K(k)}" d="M{x1} {y1} L{x2} {y2} {e}"/>'

def arrow(x1, y1, x2, y2, k='', cls='o thin'):
    """A straight arrow from x1,y1 to x2,y2 with a filled head."""
    import math
    t = math.atan2(y2 - y1, x2 - x1); h = 15
    p = [(x2 - h*math.cos(t + s), y2 - h*math.sin(t + s)) for s in (.42, -.42)]
    return (f'<g class="{K(k)}"><path class="{cls}" d="M{x1} {y1} L{x2 - 6*math.cos(t):.1f} {y2 - 6*math.sin(t):.1f}"/>'
            f'<path class="{cls} ah" style="stroke-dasharray:none" d="M{x2} {y2} L{p[0][0]:.1f} {p[0][1]:.1f} L{p[1][0]:.1f} {p[1][1]:.1f} Z"/></g>')

def cross(x, y, r=34):
    """A red X: this is the wrong part or the wrong way."""
    return f'<path class="no" d="M{x-r} {y-r} L{x+r} {y+r} M{x+r} {y-r} L{x-r} {y+r}"/>'

def parts(spec):
    name, _, hl = spec.partition(':')
    return name, [h for h in hl.split('+') if h]

def svg(spec):
    name, hl = parts(spec)
    body = PICS[name]()
    for h in hl:
        assert f'k-{h}"' in body or f'k-{h} ' in body, f'{spec}: drawing {name} has no part k-{h}'
    lit = ''.join(f'.k-{h},.k-{h} *{{stroke:{GOLD}}}'
                  f'.b.k-{h},.d.k-{h},.k-{h} .b,.k-{h} .d{{fill:{GOLDFILL}}}'
                  f'.w.k-{h},.k-{h} .w{{fill:#F1D48A}}'
                  f'text.k-{h},.k-{h} text{{stroke:none;fill:{GOLD}}}'
                  f'.dot.k-{h},.k-{h} .dot{{stroke:none;fill:{GOLD}}}.ah.k-{h},.k-{h} .ah{{fill:{GOLD}}}' for h in hl)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {PW} {PH}" width="{PW*2}" height="{PH*2}">'
            f'<style>{CSS}{lit}</style><rect width="{PW}" height="{PH}" rx="18" fill="{PANEL}"/>{body}</svg>')

_tl = threading.local()
def render(spec):
    """PNG path for a spec, drawn at 2x and scaled down so the edges are smooth."""
    s = svg(spec)
    png = f"{CACHE}/{spec.replace(':', '--').replace('+', '_')}-{hashlib.md5(s.encode()).hexdigest()[:10]}.png"
    if os.path.exists(png): return png
    os.makedirs(CACHE, exist_ok=True)
    exe = next((b for b in BROWSERS if b and os.path.exists(b)), None)
    assert exe, 'No Chrome or Edge found. Set P2VIDEO_BROWSER to the browser exe.'
    tid = f'{os.getpid()}-{threading.get_ident()}'   # several builds can share the cache
    html, shot = f'{CACHE}/_{tid}.html', f'{CACHE}/_{tid}.png'
    open(html, 'w', encoding='utf-8').write(f'<!doctype html><meta charset="utf-8"><body style="margin:0;background:{BG};overflow:hidden">{s}')
    if os.path.exists(shot): os.remove(shot)
    subprocess.run([exe, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                    f'--user-data-dir={CACHE}/_profile{tid}', f'--window-size={PW*2},{PH*2+240}',
                    f'--screenshot={shot}', 'file:///' + html], capture_output=True, timeout=120)
    assert os.path.exists(shot), f'{exe} made no screenshot for {spec}'
    Image.open(shot).convert('RGB').crop((0, 0, PW*2, PH*2)).resize((PW, PH), Image.LANCZOS).save(png)
    return png

def render_all(specs):
    with ThreadPoolExecutor(4) as ex: return dict(zip(specs, ex.map(render, specs)))

def slide_specs(num, title, nbullets):
    """One spec per bullet for a slide (None if the slide has no drawing)."""
    v = SLIDES.get((num, title))
    if v is None: return None
    if isinstance(v, str): return [v] * nbullets
    assert len(v) == nbullets and v[0], f'{title}: {len(v)} specs for {nbullets} bullets'
    out = []
    for s in v: out.append(s or out[-1])
    return out

for _m in ('art_ep1', 'art_ep2', 'art_ep3', 'art_ep4', 'art_ep5', 'art_answers'):
    try: __import__(_m)
    except ModuleNotFoundError as e:
        if e.name != _m: raise

def check():
    """Every slide that names a drawing: the drawing exists, the lit parts exist, one spec per bullet."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from content import EPISODES
    titles = {(E['num'], t[2]): len(t[3]) for E in EPISODES for t in E['teach']}
    n = 0
    for key in SLIDES:
        assert key in titles, f'SLIDES has {key} but no slide has that title'
        for s in slide_specs(key[0], key[1], titles[key]): svg(s); n += 1
    asked = {(E['num'], t) for E in EPISODES for t in [p[0] for p in E['practice']] + list(range(E['quick'][0], E['quick'][1] + 1, 2))}
    for key, spec in ANSWERS.items():
        assert key in asked, f'ANSWERS has {key} but no practice or quick-fire question is at that turn'
        svg(spec)
    bare = [k for k in titles if k not in SLIDES]
    return f'{len(PICS)} drawings, {len(SLIDES)} of {len(titles)} slides have one, {n} bullet specs ok, {len(ANSWERS)} of {len(asked)} answers have one. No drawing: {[t for _, t in bare]}'

if __name__ == '__main__':
    import art as A   # the drawing files register into the imported module, not into __main__
    a = sys.argv[1:] or ['check']
    if a == ['check']: print(A.check())
    else:
        for s, p in A.render_all(sorted(A.PICS) if a == ['all'] else a).items(): print(s, p)
