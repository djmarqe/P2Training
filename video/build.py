import os, re, subprocess, sys, json, tempfile, statistics as st
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(__file__))
from content import EPISODES
import art, art_car

HERE=os.path.dirname(os.path.abspath(__file__)).replace(os.sep,'/')
SRC=HERE+'/../podcast'                       # episode .md and .mp3; the finished .mp4 lands beside them
WORK=os.environ.get('P2VIDEO_WORK') or (tempfile.gettempdir().replace(os.sep,'/')+'/p2video')   # scratch: scene PNGs, clips, previews
OUT=WORK
FPS=30; W,H=1920,1080; MX=130
BG=(15,21,28); INK=(238,241,244); MUT=(140,153,166); DIM=(196,204,212); GOLD=(229,168,35); LINE=(40,52,65); PANEL=(23,32,42)
# Bahnschrift ships with Windows 10 and 11. One variable font: (weight, width) per style.
FONT='C:/Windows/Fonts/bahnschrift.ttf'
AX={'B400':(400,100),'B500':(500,100),'B600':(600,100),'C600':(600,84),'C700':(700,84)}
_fc={}
def F(n,s):
    if (n,s) not in _fc:
        f=ImageFont.truetype(FONT,s); f.set_variation_by_axes(list(AX[n])); _fc[(n,s)]=f
    return _fc[(n,s)]

# ---------- audio alignment ----------
def turns(md):
    return [(m.group(1),m.group(2)) for m in (re.match(r'^([ZD]):\s*(.*)$',l.rstrip('\n')) for l in open(md,encoding='utf-8')) if m]
def silences(mp3):
    err=subprocess.run(['ffmpeg','-hide_banner','-i',mp3,'-af','silencedetect=noise=-38dB:d=0.25','-f','null','-'],capture_output=True,text=True).stderr
    s=[float(x) for x in re.findall(r'silence_start: (-?[\d.]+)',err)]
    e=[float(a) for a in re.findall(r'silence_end: ([\d.]+)',err)]
    return [(max(0,a),b) for a,b in zip(s,e)]
def duration(mp3):
    return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',mp3],capture_output=True,text=True).stdout)
def pick(cands,lens,rates,t0,t1):
    """choose len(lens)-1 gaps from cands so each piece's length matches chars/rate. returns chosen gaps or None"""
    n=len(lens); m=len(cands); need=n-1
    if need==0: return []
    if m<need: return None
    INF=1e18
    exp=[l/r+0.15 for l,r in zip(lens,rates)]
    dp=[[INF]*m for _ in range(need)]; bk=[[-1]*m for _ in range(need)]
    for j in range(m):
        if j<=m-need: dp[0][j]=((cands[j][0]-t0)-exp[0])**2
    for i in range(1,need):
        for j in range(i,m-(need-1-i)):
            best=INF;bb=-1
            for k in range(i-1,j):
                if dp[i-1][k]>=INF: continue
                c=dp[i-1][k]+((cands[j][0]-cands[k][1])-exp[i])**2
                if c<best: best=c;bb=k
            dp[i][j]=best;bk[i][j]=bb
    best=INF;bj=-1
    for j in range(need-1,m):
        c=dp[need-1][j]+((t1-cands[j][1])-exp[n-1])**2
        if c<best: best=c;bj=j
    out=[];j=bj
    for i in range(need-1,-1,-1):
        out.append(cands[j]); j=bk[i][j]
    return out[::-1]
def align(E,log):
    md=f"{SRC}/{E['slug']}.md"; mp3=f"{SRC}/{E['slug']}.mp3"
    T=turns(md); dur=duration(mp3); S=silences(mp3)
    lead=S[0][1] if S and S[0][0]<0.05 else 0.0
    tail=S[-1][0] if S and S[-1][1]>dur-0.05 else dur
    inner=[g for g in S if g[0]>lead+0.2 and g[1]<tail-0.2]
    rate={'Z':16.7,'D':15.0}
    for _ in range(2):
        big=[g for g in inner if g[1]-g[0]>=0.9]
        ch=pick(big,[len(t) for _,t in T],[rate[s] for s,_ in T],lead,tail)
        if ch is None:
            big=[g for g in inner if g[1]-g[0]>=0.55]
            ch=pick(big,[len(t) for _,t in T],[rate[s] for s,_ in T],lead,tail)
        starts=[lead]+[g[1] for g in ch]; ends=[g[0] for g in ch]+[tail]
        for k in 'ZD':
            v=[len(t)/(b-a) for (s,t),a,b in zip(T,starts,ends) if s==k and len(t)>80]
            if v: rate[k]=st.median(v)
    # validation
    worst=[]
    for i,((s,t),a,b) in enumerate(zip(T,starts,ends)):
        if len(t)>40:
            r=len(t)/(b-a)/rate[s]
            if r<0.8 or r>1.25: worst.append((i,round(r,2)))
    log(f"  turns {len(T)}, long pauses {len(big)}, rates Z {rate['Z']:.1f} D {rate['D']:.1f} chars/s, off-rate turns: {worst or 'none'}")
    # sentence level
    sent=[]; exact=0; multi=0
    for i,((s,t),a,b) in enumerate(zip(T,starts,ends)):
        cuts=[0]+[m.end() for m in re.finditer(r'(?<=[.?!])\s+',t)]+[len(t)]
        parts=[(cuts[q],cuts[q+1]) for q in range(len(cuts)-1) if cuts[q+1]>cuts[q]]
        ch=[] if len(parts)==1 else None
        for thr in (0.45,0.3,0.25):
            if ch is not None: break
            g=[x for x in S if x[0]>a+0.1 and x[1]<b-0.1 and x[1]-x[0]>=thr]
            ch=pick(g,[e-s_ for s_,e in parts],[rate[s]]*len(parts),a,b)
        if len(parts)>1: multi+=1
        if ch is None:
            tt=[a+(b-a)*p[0]/len(t) for p in parts]; te=tt[1:]+[b]
        else:
            if len(parts)>1: exact+=1
            tt=[a]+[x[1] for x in ch]; te=[x[0] for x in ch]+[b]
        sent.append([(p[0],p[1],x,y) for p,x,y in zip(parts,tt,te)])
    log(f"  sentence timing matched to pauses in {exact} of {multi} multi-sentence turns")
    def when(turn,anchor):
        t=T[turn][1]; idx=t.find(anchor); assert idx>=0,(turn,anchor)
        for (cs,ce,x,y) in sent[turn]:
            if cs<=idx<ce: return x+(y-x)*(idx-cs)/max(1,ce-cs)
        return starts[turn]
    return T,starts,ends,dur,when

# ---------- drawing ----------
def wrap(d,text,font,maxw):
    ls=_wrap(d,text,font,maxw)
    if len(ls)<2: return ls
    lo,hi=int(maxw*0.5),maxw
    while hi-lo>8:
        mid=(lo+hi)//2
        if len(_wrap(d,text,font,mid))<=len(ls): hi=mid
        else: lo=mid
    return _wrap(d,text,font,hi)
def _wrap(d,text,font,maxw):
    out=[];cur=''
    for w in text.split(' '):
        t=(cur+' '+w) if cur else w
        if d.textlength(t,font=font)<=maxw: cur=t
        else:
            if cur: out.append(cur)
            cur=w
    if cur: out.append(cur)
    return out
def chrome(d,sp):
    d.text((MX,64),sp['section'],font=F('C600',40),fill=GOLD)
    if sp.get('note'):
        x=MX+d.textlength(sp['section'],font=F('C600',40))+22
        d.text((x,72),sp['note'],font=F('B500',30),fill=MUT)
    r=f"The P2 Counter   Episode {sp['num']}"
    d.text((W-MX-d.textlength(r,font=F('B500',30)),72),r,font=F('B500',30),fill=MUT)
    y=H-58; d.rounded_rectangle([MX,y,W-MX,y+6],3,fill=LINE)
    d.rounded_rectangle([MX,y,MX+max(6,int((W-2*MX)*sp['prog'])),y+6],3,fill=GOLD)
    for t in sp['ticks']:
        x=MX+int((W-2*MX)*t); d.rectangle([x-1,y-7,x+1,y+13],fill=BG); d.rectangle([x,y-5,x,y+11],fill=MUT)
def draw(sp,path=None,bare=False):
    """Draw one scene. Returns the image and where its drawing panel sits (x, y, w, h) or None.
    bare leaves the panel empty, for the animated build to fill frame by frame."""
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); k=sp['kind']; maxw=W-2*MX; spot=None
    def panel(x,y,h=art.PH):
        nonlocal spot
        spot=(x,y,art.PW*h//art.PH,h)
        if bare: return
        p=Image.open(art.render(sp['pic']))
        if h<p.height: p=p.resize(spot[2:],Image.LANCZOS)
        im.paste(p,(x,y))
    if k=='title':
        d.text((MX,150),f"The P2 Counter   Episode {sp['num']}",font=F('C600',46),fill=GOLD)
        f=F('C700',170); ls=wrap(d,sp['title'],f,maxw)
        if len(ls)>2: f=F('C700',132); ls=wrap(d,sp['title'],f,maxw)
        y=300
        for l in ls: d.text((MX-6,y),l,font=f,fill=INK); y+=int(f.size*1.02)
        y+=40; d.rectangle([MX,y,MX+220,y+8],fill=GOLD); y+=56
        for l in wrap(d,sp['sub'],F('B500',58),maxw): d.text((MX,y),l,font=F('B500',58),fill=DIM); y+=76
        d.text((MX,H-110),'Study audio for the ASE P2 Automobile Parts Specialist test. Practice material, not affiliated with or endorsed by ASE.',font=F('B400',28),fill=MUT)
    elif k=='card':
        chrome(d,sp); f=F('C700',150); y=330
        for l in wrap(d,sp['title'],f,maxw): d.text((MX-5,y),l,font=f,fill=INK); y+=154
        y+=30; d.rectangle([MX,y,MX+220,y+8],fill=GOLD); y+=56
        for l in wrap(d,sp['sub'],F('B500',54),maxw): d.text((MX,y),l,font=F('B500',54),fill=DIM); y+=72
    elif k=='teach':
        chrome(d,sp); f=F('C700',98); ls=wrap(d,sp['title'],f,maxw)
        if len(ls)>1: f=F('C700',80); ls=wrap(d,sp['title'],f,maxw)
        y=168
        for l in ls: d.text((MX-3,y),l,font=f,fill=INK); y+=int(f.size*1.08)
        y+=22; d.rectangle([MX,y,MX+150,y+6],fill=GOLD); top=y+54
        full=sp['all']
        if sp.get('pic'):   # drawing of the part on the right, notes in a narrower column on the left
            ph=min(art.PH,H-84-(top-26)); panel(W-MX-art.PW*ph//art.PH,top-26,ph); maxw-=art.PW+56
        for size in (54,50,46,42,38,34,30):
            bf=F('B500',size); lh=int(size*1.28); gap=int(size*0.62)
            hh=sum(len(wrap(d,b,bf,maxw-70))*lh+gap for b in full)
            if top+hh<=H-90: break
        else: print('  does not fit:',sp['title'])
        y=top
        for i,b in enumerate(sp['bullets']):
            new=(i==len(sp['bullets'])-1)
            d.rectangle([MX,y+lh//2-8,MX+16,y+lh//2+8],fill=GOLD if new else (86,98,111))
            for l in wrap(d,b,bf,maxw-70):
                d.text((MX+56,y),l,font=bf,fill=INK if new else DIM); y+=lh
            y+=gap
    elif k=='practice':
        chrome(d,sp)
        if sp.get('side'):   # a drawing joins the answer on the right, so the text keeps to a left column from the start
            lw=maxw-(art.PW+56); ans,why=sp['full']; rows=(len(sp['choices'])+1)//2
            for size in (58,52,46,42,38,34,30):
                qf=F('B500',size); ls=wrap(d,sp['q'],qf,lw); cs=min(size,44)
                af=F('C700',min(66,size+10)); al=_wrap(d,ans,af,lw-80)
                wf=F('B500',max(30,size-10)); wl=_wrap(d,why,wf,lw-80) if why else []
                ah=62+len(al)*int(af.size*1.15)+(12+len(wl)*int(wf.size*1.3) if wl else 0)+22
                if 190+len(ls)*int(size*1.3)+26+rows*(cs+46)+(14 if rows else 0)+ah<=H-90: break
            else: print('  does not fit:',sp['q'][:50])
            y=190
            for l in ls: d.text((MX,y),l,font=qf,fill=INK); y+=int(size*1.3)
            y+=26; cw=(lw-30)//2
            for i,c in enumerate(sp['choices']):
                x=MX+(i%2)*(cw+30); yy=y+(i//2)*(cs+46)
                hit=sp['answer'] and c.lower() in sp['answer'].lower()
                d.rounded_rectangle([x,yy,x+cw,yy+cs+30],12,fill=PANEL,outline=GOLD if hit else LINE,width=4 if hit else 2)
                d.text((x+24,yy+12),'ABCD'[i],font=F('C700',cs),fill=GOLD if hit else MUT)
                d.text((x+78,yy+13),c,font=F('B500',cs),fill=INK)
            y+=rows*(cs+46)+(14 if rows else 0)
            if sp['answer']:
                d.rounded_rectangle([MX,y,MX+lw,y+ah],16,fill=PANEL); d.rectangle([MX,y,MX+10,y+ah],fill=GOLD)
                d.text((MX+44,y+18),'Answer',font=F('B500',28),fill=MUT); yy=y+56
                for l in al: d.text((MX+44,yy),l,font=af,fill=GOLD); yy+=int(af.size*1.15)
                yy+=12
                for l in wl: d.text((MX+44,yy),l,font=wf,fill=DIM); yy+=int(wf.size*1.3)
                if sp.get('pic'): panel(W-MX-art.PW,190)
            if path: im.save(path)
            return im,spot
        for size in (64,58,52,46):
            qf=F('B500',size); ls=wrap(d,sp['q'],qf,maxw-40)
            if len(ls)<=5: break
        y=190
        for l in ls: d.text((MX,y),l,font=qf,fill=INK); y+=int(size*1.3)
        y+=26
        if sp['choices']:
            cf=F('B500',50); cw=(maxw-40)//2
            for i,c in enumerate(sp['choices']):
                x=MX+(i%2)*(cw+40); yy=y+(i//2)*104
                hit=sp['answer'] and c.lower() in sp['answer'].lower()
                d.rounded_rectangle([x,yy,x+cw,yy+84],14,fill=PANEL,outline=GOLD if hit else LINE,width=4 if hit else 2)
                d.text((x+30,yy+12),'ABCD'[i],font=F('C700',50),fill=GOLD if hit else MUT)
                d.text((x+96,yy+13),c,font=cf,fill=INK)
            y+=104*((len(sp['choices'])+1)//2)+20
        if sp['answer']:
            why=_wrap(d,sp['why'],F('B500',44),maxw-90) if sp['why'] else []
            hgt=150+len(why)*58+(24 if why else 0)
            y=max(y+10,H-160-hgt)
            d.rounded_rectangle([MX,y,W-MX,y+hgt],16,fill=PANEL); d.rectangle([MX,y,MX+10,y+hgt],fill=GOLD)
            d.text((MX+50,y+22),'Answer',font=F('B500',32),fill=MUT)
            d.text((MX+50,y+58),sp['answer'],font=F('C700',70),fill=GOLD)
            yy=y+150
            for l in why: d.text((MX+50,yy),l,font=F('B500',44),fill=DIM); yy+=58
    elif k=='quick':
        side=sp.get('side'); lw=maxw-(art.PW+56) if side else maxw   # a drawing joins the answer on the right
        def fit(t,sizes):
            for s in sizes:
                f=F('C700',s); ls=wrap(d,t,f,lw)
                if len(ls)<=(3 if side else 2): break
            return f,ls
        chrome(d,sp); f,ls=fit(sp['q'],(112,92,76,64) if side else (112,92))
        y=250
        for l in ls: d.text((MX-4,y),l,font=f,fill=INK); y+=int(f.size*1.1)
        y+=30; d.rectangle([MX,y,MX+150,y+6],fill=GOLD); y+=60
        if sp['answer']:
            f,ls=fit(sp['answer'],(112,88,72,60) if side else (112,88))
            for l in ls: d.text((MX-4,y),l,font=f,fill=GOLD); y+=int(f.size*1.1)
            if y>H-80: print('  does not fit:',sp['q'][:50])
            if sp.get('pic'): panel(W-MX-art.PW,230)
    if path: im.save(path)
    return im,spot

# ---------- scenes ----------
def clean(s): return re.sub(r'\.$','',s.strip())
def scenes(E,T,starts,ends,dur,when):
    sec=E['sections']
    def section(turn):
        cur=sec[0]
        for s in sec:
            if s[0]<=turn: cur=s
        return cur
    ticks=[starts[s[0]]/dur for s in sec[1:]]
    base=dict(num=E['num'],ticks=ticks)
    ev=[]  # (time, spec)
    def add(t,turn,**kw):
        s=section(turn); sp=dict(base,section=s[1],note=s[2]); sp.update(kw); ev.append((max(0.0,t),sp))
    add(0.0,0,kind='title',title=E['title'],sub=E['sub'])
    for at,src,title,bl in E['teach']:
        allb=[b for _,b in bl]
        t0=starts[at]-0.3
        tb=[when(src,a)-0.12 for a,_ in bl]
        px=art.slide_specs(E['num'],title,len(bl))   # one drawing spec per bullet, or None
        if tb[0]-t0<1.2 and at==src: add(t0,at,kind='teach',title=title,bullets=allb[:1],all=allb,pic=px and px[0]); first=1
        else: add(t0,at,kind='teach',title=title,bullets=[],all=allb,pic=px and px[0].split(':')[0]); first=0
        for i in range(first,len(bl)): add(max(tb[i],t0+0.1),at,kind='teach',title=title,bullets=allb[:i+1],all=allb,pic=px and px[i])
    for at,title,sub in E.get('section_cards',[]): add(starts[at]-0.3,at,kind='card',title=title,sub=sub)
    n=len(E['practice'])
    for i,(dt,anc,q,ch,ans,why) in enumerate(E['practice']):
        note=f'{i+1} of {n}'
        tq=when(dt,anc)-0.25 if T[dt][1].find(anc)>0 else starts[dt]-0.3
        pic=art.ANSWERS.get((E['num'],dt))   # shown with the answer; the question slide leaves its space empty so nothing jumps
        ev.append((tq,dict(base,section='Practice questions',note=note,kind='practice',q=q,choices=ch,answer='',why='',side=bool(pic),full=(ans,why))))
        ev.append((starts[dt+1]+0.15,dict(base,section='Practice questions',note=note,kind='practice',q=q,choices=ch,answer=ans,why=why,side=bool(pic),full=(ans,why),pic=pic)))
    a,b=E['quick']; qs=list(range(a,b+1,2)); fix=E['quick_fix']
    for i,zt in enumerate(qs):
        q=fix.get(zt) or clean(re.sub(r'^(Final quick-fire|Quick-fire)\.\s*','',T[zt][1]))
        last=q.split()[-1].lower()
        if last=='what': q+='?'
        elif last in ('the','is','uses','needs','at','by','means','sell','except','when'): q+=' …'
        ans=fix.get(zt+1) or clean(T[zt+1][1]); note=f'{i+1} of {len(qs)}'
        tq=starts[zt]-0.3
        if i==0 and T[zt][1].lower().find('quick-fire.')>=0: tq=starts[zt]-0.3
        pic=art.ANSWERS.get((E['num'],zt))
        ev.append((tq,dict(base,section='Quick-fire review',note=note,kind='quick',q=q,answer='',side=bool(pic))))
        ev.append((starts[zt+1]+0.1,dict(base,section='Quick-fire review',note=note,kind='quick',q=q,answer=ans,side=bool(pic),pic=pic)))
    ot,otitle,obl=E['outro']; allb=[x[2] for x in obl]; shown=[]
    pre=[x[2] for x in obl if x[0] is None]
    add(starts[ot]-0.3,ot,kind='teach',title=otitle,bullets=pre,all=allb)
    cur=list(pre)
    for anc,src,txt in obl:
        if anc is None: continue
        cur=cur+[txt]; add(when(src,anc)-0.12,ot,kind='teach',title=otitle,bullets=list(cur),all=allb)
    ev.sort(key=lambda x:x[0])
    total=round(dur*FPS); fr=[]
    for t,sp in ev:
        f=round(t*FPS)
        if fr and f<=fr[-1][0]: f=fr[-1][0]+3
        fr.append((f,sp))
    fr[0]=(0,fr[0][1])
    out=[]
    for i,(f,sp) in enumerate(fr):
        nxt=fr[i+1][0] if i+1<len(fr) else total
        sp['prog']=f/total; out.append((f,nxt-f,sp))
    assert all(n>0 for _,n,_ in out) and sum(n for _,n,_ in out)==total
    return out,total

# ---------- animation ----------
OF=15                                  # frames a second in the finished video
HOLD,ZOOM,ZFADE,XF=1.6,1.0,0.35,0.4    # seconds: car on screen, zoom in, end of the zoom fading into the part, fade between scenes
PLAY,REPLAY=6.0,3.0                    # seconds a drawing moves after it appears, and again when a different part lights up
def ease(t): t=min(1.0,max(0.0,t)); return t*t*(3-2*t)
def worked(t):
    """How far a 'cycle' drawing is into its work, 0 to 1, t seconds into a 3 second cycle: rest, go, hold, back, rest."""
    return 0.0 if t<0.6 else ease((t-0.6)/0.45) if t<1.05 else 1.0 if t<2.1 else 1-ease((t-2.1)/0.45)
def places(sc):
    """Per scene: (first frame of its slide, place on the car) when the slide opens on the see-through car, else None.
    A slide opens on the car when its drawing has a place, the place is not the one shown last, and the slide lasts 8 seconds."""
    out=[None]*len(sc); shown=None; i=0
    while i<len(sc):
        sp=sc[i][2]; j=i+1
        if sp['kind']=='teach':
            while j<len(sc) and sc[j][2]['kind']=='teach' and sc[j][2]['title']==sp['title']: j+=1
            key=art.WHERE.get(art.parts(sp['pic'])[0]) if sp.get('pic') else None
            if key and key!=shown and (sc[j-1][0]+sc[j-1][1]-sc[i][0])/FPS>=8:
                shown=key
                for q in range(i,j): out[q]=(sc[i][0],key)
        i=j
    return out
def animate(E,sc,total,final,span=None,crf='26'):
    """Write the video frame by frame: scenes fade into each other, a slide can open on the car and zoom in to its part,
    and drawings listed in art.MOTION move. span=(a,b) renders only those seconds, for a quick look."""
    import math
    step=FPS//OF; loc=places(sc); n0,n1=(int(span[0]*OF),int(span[1]*OF)) if span else (0,-(-total//step))
    need=set()
    for (_,_,sp),L in zip(sc,loc):
        if sp.get('pic'): need.update(art.at(sp['pic'],j) for j in range(art.MOTION.get(art.parts(sp['pic'])[0],(0,1))[1]))
        if L: need.update((art_car.spec(L[1]),art_car.spec(L[1],False)))
    art.render_all(sorted(need))
    cache={}; masks={}
    def panel(spec,big=1):
        if (spec,big) not in cache:
            if len(cache)>80: cache.clear()
            cache[(spec,big)]=Image.open(art.render(spec,big)).convert('RGB')
        return cache[(spec,big)]
    def mask(w,h):
        if (w,h) not in masks:
            masks[(w,h)]=Image.new('L',(w,h),0); ImageDraw.Draw(masks[(w,h)]).rounded_rectangle([0,0,w-1,h-1],18*w//art.PW,fill=255)
        return masks[(w,h)]
    def zoomed(key,t):
        cx,cy,zm=art_car.PLACES[key][4],art_car.PLACES[key][5],art_car.PLACES[key][7]
        e=ease(t); z=1+(zm-1)*e; w,h=art.PW/z,art.PH/z
        x=min(max((art.PW/2)*(1-e)+cx*e-w/2,0),art.PW-w); y=min(max((art.PH/2)*(1-e)+cy*e-h/2,0),art.PH-h)
        return panel(art_car.spec(key),3).resize((art.PW,art.PH),Image.BICUBIC,box=(x*3,y*3,(x+w)*3,(y+h)*3))
    tmp=final.replace('.mp4','.part.mp4'); mp3=f"{SRC}/{E['slug']}.mp3"
    cut=['-ss',f'{n0/OF:.3f}'] if span else []
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(OF),'-i','-',*cut,'-i',mp3,
        # Moving pictures cost far more than stills. 720p, 15 frames a second and 32k speech keep an episode under 10 MB.
        '-vf','scale=1280:720:flags=lanczos,format=yuv420p','-c:v','libx264','-crf',crf,'-tune','animation','-preset','slow','-g',str(OF*60),
        '-c:a','aac','-b:a','32k',
        '-t',f'{(n1-n0)/OF if span else total/FPS:.3f}','-movflags','+faststart',tmp],stdin=subprocess.PIPE)
    i=-1; layer=spot=prev=last=raw=sent=lastkey=lastim=oldlayer=oldp=curp=None; fade0=-999; same=False
    name=lit=None; t_name=t_lit=jc=0
    for n in range(n1):
        f=n*step
        if i<0 or (i+1<len(sc) and sc[i+1][0]<=f):
            was=sc[i][2] if i>=0 else None
            while i+1<len(sc) and sc[i+1][0]<=f: i+=1
            sp=sc[i][2]; pic=sp.get('pic'); prev=last; fade0=n; oldlayer,oldp=layer,curp; layer,spot=draw(sp,bare=True); lastkey=None
            # inside one slide only the notes and the drawing fade, so a moving drawing never leaves a ghost of itself
            same=bool(was and pic and was.get('pic') and was['kind']==sp['kind']=='teach' and was['title']==sp['title'])
        fading=prev is not None and n-fade0<XF*OF; a=(n-fade0+1)/(XF*OF+1)
        if not pic: name=None; im=layer
        else:
            L=loc[i]; dt=(f-L[0])/FPS if L else 99.0; key=None
            if dt<HOLD+ZOOM-ZFADE: name=None                      # the car: held with its ring pulsing, then zooming in
            else:                                                 # the part's own drawing, moving for a while
                nm=art.parts(pic)[0]
                if nm!=name: name=nm; lit=pic; t_name=n; t_lit=n-10**6; jc=0
                elif pic!=lit: lit=pic; t_lit=n
                kind,ns=art.MOTION.get(nm,(None,1)); go=(n-t_name)/OF<PLAY or (n-t_lit)/OF<REPLAY; j=0
                if kind=='loop': jc+=go; j=jc%ns
                elif kind=='cycle' and go: j=round(worked(((n-t_name)/OF if (n-t_name)/OF<PLAY else (n-t_lit)/OF)%3)*(ns-1))
                p=panel(art.at(pic,j)); key=(i,j)
            if dt<HOLD: p=Image.blend(panel(art_car.spec(L[1],False)),panel(art_car.spec(L[1])),0.5-0.5*math.cos(2*math.pi*dt/0.9))
            elif dt<HOLD+ZOOM:
                z=zoomed(L[1],(dt-HOLD)/ZOOM); left=HOLD+ZOOM-dt; key=None
                p=Image.blend(z,p,1-left/ZFADE) if left<ZFADE else z
            curp=p; base=layer
            if fading and same:
                key=None; base=Image.blend(oldlayer,layer,a)
                if dt>=HOLD+ZOOM and oldp is not None: p=Image.blend(oldp,p,a)
            if key is not None and key==lastkey: im=lastim
            else:
                im=base.copy(); x,y,w,h=spot
                im.paste(p if p.size==(w,h) else p.resize((w,h),Image.LANCZOS),(x,y),mask(w,h))
            lastkey,lastim=key,im
        out=Image.blend(prev,im,a) if fading and not same else im
        last=out
        if n<n0: continue
        if out is not sent: raw=out.tobytes(); sent=out
        ff.stdin.write(raw)
    ff.stdin.close(); assert ff.wait()==0,'ffmpeg failed'
    os.replace(tmp,final); print('  wrote',final,round(os.path.getsize(final)/1e6,2),'MB')

def voices(E,T,starts,ends):
    """Check the turn boundaries. The two speakers differ in pitch, so every turn should measure like its own speaker."""
    import numpy as np
    sr=8000
    raw=subprocess.run(['ffmpeg','-loglevel','error','-i',f"{SRC}/{E['slug']}.mp3",'-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True).stdout
    x=np.frombuffer(raw,dtype=np.int16).astype(np.float32)
    def pitch(a,b):
        seg=x[int(a*sr):int(b*sr)]; out=[]
        for i in range(0,len(seg)-400,320):          # 50 ms windows
            w=seg[i:i+400]; w=w-w.mean()
            if float(w@w)<400*200.0**2: continue      # quiet
            ac=np.correlate(w,w,'full')[399:]; k=23+int(np.argmax(ac[23:115]))   # 70 to 350 Hz
            if ac[k]>0.5*ac[0]: out.append(sr/k)
        return float(np.median(out)) if len(out)>=5 else None
    p=[pitch(a,b) for a,b in zip(starts,ends)]
    med={k:st.median([v for (s,_),v in zip(T,p) if s==k and v]) for k in 'ZD'}
    mid=(med['Z']+med['D'])/2; hi='Z' if med['Z']>med['D'] else 'D'
    wrong=[(i,s,round(v)) for i,((s,_),v) in enumerate(zip(T,p)) if v and ((v>mid)!=(s==hi))]
    print(f"  voices: Z median {med['Z']:.0f} Hz, D median {med['D']:.0f} Hz, turns measured {sum(v is not None for v in p)} of {len(p)}, on the wrong side: {wrong or 'none'}")

def main(which,mode):
    os.makedirs(OUT,exist_ok=True)
    for E in EPISODES:
        if which!='all' and str(E['num'])!=which: continue
        print(f"Episode {E['num']}: {E['title']}")
        T,starts,ends,dur,when=align(E,print)
        sc,total=scenes(E,T,starts,ends,dur,when)
        wd=f"{WORK}/ep{E['num']}"; os.makedirs(wd,exist_ok=True)
        json.dump([(f,n,sp) for f,n,sp in sc],open(f"{OUT}/ep{E['num']}-scenes.json",'w'))
        json.dump({'starts':starts,'dur':dur},open(f"{OUT}/ep{E['num']}-timing.json",'w'))
        print(f"  {len(sc)} scenes, {total} frames, shortest scene {min(n for _,n,_ in sc)/FPS:.2f}s")
        if mode=='voices': voices(E,T,starts,ends)
        if mode in ('plan','voices'): continue
        if mode=='sheet':   # every teach slide with all its bullets, six to a page, for a quick look before rendering
            last={}
            for _,_,sp in sc:
                if sp['kind']=='teach': last[sp['title']]=sp
                elif sp.get('pic'): last[sp['kind']+sp['q']]=sp   # answers that bring a drawing
            art.render_all(sorted({sp['pic'] for sp in last.values() if sp.get('pic')}))
            for p in range(0,len(last),6):
                page=Image.new('RGB',(W,H//3*2),(0,0,0))
                for j,sp in enumerate(list(last.values())[p:p+6]):
                    draw(sp,f"{wd}/sheet.png"); page.paste(Image.open(f"{wd}/sheet.png").resize((W//3,H//3),Image.LANCZOS),(j%3*(W//3),j//3*(H//3)))
                page.save(f"{OUT}/sheet-ep{E['num']}-{p//6}.png"); print('  sheet',f"{OUT}/sheet-ep{E['num']}-{p//6}.png")
            continue
        if mode.startswith('frames'):
            for idx in [int(x) for x in mode.split(':')[1].split(',')]:
                draw(sc[idx][2],f"{OUT}/preview-ep{E['num']}-{idx:03d}.png"); print('  preview',idx,sc[idx][2]['kind'],round(sc[idx][0]/FPS,1))
            continue
        if mode.startswith('clip'):   # clip:240-300 renders those seconds only, into the scratch folder
            a,b=(float(x) for x in mode.split(':')[1].split('-'))
            animate(E,sc,total,f"{OUT}/clip-ep{E['num']}.mp4",span=(a,b)); continue
        animate(E,sc,total,f"{SRC}/{E['slug']}.mp4")
if __name__=='__main__':
    main(sys.argv[1] if len(sys.argv)>1 else 'all', sys.argv[2] if len(sys.argv)>2 else 'plan')
