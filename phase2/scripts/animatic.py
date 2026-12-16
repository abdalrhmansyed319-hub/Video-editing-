#!/usr/bin/env python3
"""Phase 2 — animatic builder (rebuilt after sandbox reset).
432 frames @ 15 fps (28.80 s), 720x1280, cut grid from NAPOLEON_PROMPTS.md s4.
Pipes raw frames to ffmpeg (imageio-ffmpeg) with a synthesized percussive bed.
"""
import os, math, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import imageio_ffmpeg

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
import compose_finals as cf

W, H, FPS = 720, 1280, 15
OUTDIR = os.path.join(ROOT, 'phase2', 'final_frames')
FINAL = os.path.join(OUTDIR, 'final')
os.makedirs(OUTDIR, exist_ok=True)
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

def ease_out(t): t=max(0.0,min(1.0,t)); return 1-(1-t)**2
def ease_out3(t): t=max(0.0,min(1.0,t)); return 1-(1-t)**3
def ease_io(t): t=max(0.0,min(1.0,t)); return t*t*(3-2*t)

def zoom(im, s, cx=360, cy=640):
    if abs(s-1.0)<1e-4: return im
    w,h=im.size
    hw, hh = w/(2*s), h/(2*s)
    x0=max(0,min(w-2*hw, cx-hw)); y0=max(0,min(h-2*hh, cy-hh))
    box=(int(round(x0)), int(round(y0)), int(round(x0+2*hw)), int(round(y0+2*hh)))
    return im.crop(box).resize((W,H), Image.LANCZOS)

def shift(im, dx, dy):
    if abs(dx)<1e-3 and abs(dy)<1e-3: return im
    return ImageChops.offset(im, int(round(dx)), int(round(dy)))

def whip(im, dx, taps=7):
    a=np.asarray(im.convert('RGB'), dtype=np.float32)
    acc=np.zeros_like(a); k=0
    for i in range(taps):
        t=i/(taps-1)
        off=int(round(dx*(t-0.5)))
        acc+=np.roll(a, off, axis=1); k+=1
    acc/=k
    out=Image.fromarray(acc.clip(0,255).astype(np.uint8))
    return ImageChops.offset(out, int(round(dx)), 0)

def vsquash(im, frac, flash=0.0):
    band=max(6,int(H*frac)); y0=(H-band)//2
    out=im.crop((0,y0,W,y0+band)).resize((W,H), Image.BILINEAR)
    if flash>0:
        out=Image.blend(out, Image.new('RGB',(W,H),(245,240,225)), flash)
    return out

def marker_arc(img, box, progress, color=cf.MRKR, width=7, turns=1.30, start=-150):
    if progress<=0: return img
    x0,y0,x1,y1=box; cx=(x0+x1)/2; cy=(y0+y1)/2; rx=(x1-x0)/2; ry=(y1-y0)/2
    layer=Image.new('RGBA',(W*2,H*2),(0,0,0,0)); d=ImageDraw.Draw(layer)
    N=260; n=max(2,int(N*progress))
    pts=[]
    for i in range(n+1):
        t=i/N
        ang=math.radians(start)+t*2*math.pi*turns
        wob=1+0.018*math.sin(ang*2.3+0.7)+0.012*math.sin(ang*4.1)
        grow=1+0.045*max(0,(t-0.78)/0.22)
        pts.append(((cx+rx*wob*grow*math.cos(ang))*2, (cy+ry*wob*grow*math.sin(ang))*2))
    for i in range(len(pts)-1):
        d.line([pts[i],pts[i+1]], fill=cf.rgb(color)+(235,), width=width*4, joint='curve')
    layer=layer.resize((W,H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.6))
    img.alpha_composite(layer); return img

def glyph_centers(font, text, center):
    tot=font.getlength(text); x=center[0]-tot/2; out=[]
    for ch in text:
        gw=font.getlength(ch); out.append((x+gw/2, center[1])); x+=gw
    return out

def draw_pop(d, text, font, center, fill, shadow=(5,6,(11,7,3)), n_show=None, prev_show=0, big=None, stroke=0, stroke_fill=None):
    n=len(text) if n_show is None else n_show
    cs=glyph_centers(font, text, center)
    for i,ch in enumerate(text[:n]):
        if ch==' ': continue
        f = big if (big is not None and i>=prev_show) else font
        if shadow:
            d.text((cs[i][0]+shadow[0], cs[i][1]+shadow[1]), ch, font=f, fill=shadow[2], anchor='mm', stroke_width=stroke, stroke_fill=shadow[2])
        d.text(cs[i], ch, font=f, fill=fill, anchor='mm', stroke_width=stroke, stroke_fill=stroke_fill)

# ---------------- cached bases ----------------
_cache={}
def finished(name, vig=0.28):
    k=('fin',name,vig)
    if k not in _cache: _cache[k]=cf.finish(cf.load(name), vig).convert('RGBA')
    return _cache[k].copy()

def base10():
    if 'b10' not in _cache: _cache['b10']=cf.finish(cf.s10_base(), 0.26).convert('RGBA')
    return _cache['b10'].copy()
def base11():
    if 'b11' not in _cache: _cache['b11']=cf.finish(cf.s11_base().convert('RGB'), 0.26).convert('RGBA')
    return _cache['b11'].copy()
def base12a():
    if 'b12a' not in _cache: _cache['b12a']=cf.finish(cf.s12a_base().convert('RGB'), 0.14).convert('RGBA')
    return _cache['b12a'].copy()
def base12b():
    if 'b12b' not in _cache:
        im=cf.vignette(cf.s12b_base().convert('RGB'), strength=0.22, inner=0.66, color=(60,58,4))
        im=cf.weave(cf.halftone(im, amp=0.012), amp=0.008)
        _cache['b12b']=im.convert('RGBA')
    return _cache['b12b'].copy()

CARD_JOKER = cf.make_joker_card(252,436,"ENIGME","NAPOLEON")
CARD_STAND = cf.make_standee_card(200,368,"EMPEREUR","NAPOLEON")
TAROTS = [ cf.make_tarot('EMPEROR',cf.TYEL,'XI','crown',140,236),
           cf.make_tarot('EXILE',cf.TRED,'XVIII','island',140,236),
           cf.make_tarot('WATERLOO',cf.TBLUE,'XIX','swords',140,236) ]

def standee_layer(height=600):
    k=('standee',height)
    if k not in _cache:
        _cache[k]=cf.keylined(cf.napoleon_sized(height), '#F6F0E0', 4)
    return _cache[k]

def paste_shadow(im, layer, x, y, blur=10, alpha=0.5, off=(7,9)):
    sh=cf.soft_shadow(layer, blur, alpha, off)
    im.alpha_composite(sh, (int(x)-max(off[0],0), int(y)-max(off[1],0)))
    im.alpha_composite(layer, (int(x),int(y)))

# ---------------- scenes ----------------
def scene01(k, n):
    im=finished('s01_bg.png', 0.26)
    angs=[46,32,23,14.5,18.2,17]
    pos=[(120,90),(196,240),(238,368),(262,462),(256,442),(258,448)]
    ang=angs[min(k,len(angs)-1)]; px,py=pos[min(k,len(pos)-1)]
    card=CARD_JOKER.rotate(ang, expand=True, resample=Image.BICUBIC)
    paste_shadow(im, card, px, py, blur=13, alpha=0.42, off=(10,14))
    out=im.convert('RGB')
    if k>=n-5:
        t=(k-(n-5)+1)/5.0
        out=zoom(out, 1.0+3.0*(t**2.2), 365, 300)
    return out

def scene02(k, n):
    im=finished('s02_bedroom.png', 0.26)
    dy=(-430)*(1-ease_out3(min(1,k/13)))
    if k>13: dy=8*math.sin((k-13)*0.9)*math.exp(-(k-13)*0.25)
    ang=-2+10*(1-ease_out3(min(1,k/13)))
    card=CARD_STAND.rotate(ang, expand=True, resample=Image.BICUBIC)
    cx=int(360-card.width//2); cy=int(442+dy)
    d=ImageDraw.Draw(im)
    for j in range(14):
        y=118+j*14
        if y < cy+10:
            d.ellipse([360-6,y,360+6,y+14], outline=(74,51,35,255), width=3)
            d.arc([360-4,y+2,360+4,y+12], 200, 340, fill=(169,131,79,255), width=2)
    paste_shadow(im, card, cx, cy, blur=11, alpha=0.5, off=(7,10))
    out=im.convert('RGB')
    if k<2: out=zoom(out, 1.14-0.06*k, 360, 420)
    return out

def scene03(k, n):
    im=finished('s03_booth.png', 0.26); d=ImageDraw.Draw(im)
    f=cf.RYE(50)
    while d.textlength("EMPIRE", font=f)>360 and f.size>24: f=cf.RYE(f.size-2)
    cf.drop_type(im, (360,388), "EMPIRE", f, cf.rgb('#3A221E'), 'mm', shadow=None)
    cf.drop_type(im, (363,1006), "1 FRANC", cf.CINZEL(32), cf.rgb('#3A221E'), 'mm', shadow=None)
    final=[(26,1046,-6),(290,1040,0),(554,1046,6)]
    starts=[16,20,25]
    for j,(c,(x,y,rot)) in enumerate(zip(TAROTS, final)):
        if k < starts[j]: continue
        e=ease_out(min(1,(k-starts[j]+1)/4))
        yy=y+300*(1-e)
        cc=c.rotate(rot, expand=True, resample=Image.BICUBIC)
        paste_shadow(im, cc, x, int(yy), blur=9, alpha=0.5, off=(5,7))
    push=1+0.06*(k/(n-1))
    return zoom(im.convert('RGB'), push, 360, 640)

def scene04(k, n):
    im=finished('s04_wall.png', 0.26)
    dx=-0.015*W*(k/(n-1)); im=shift(im, dx, 0)
    if k>=7:
        e=ease_out3(min(1,(k-7+1)/3)); sc=1+0.07*(1-e)
        cf.drop_type(im, (360,722), "BY HIS PAST", cf.ARCH(int(88*sc)), cf.rgb(cf.WHITE), 'mm', shadow=(5,6,cf.rgb('#0D0D10')))
    if k>=13:
        prog=min(1.0,(k-13+1)/7)
        im=marker_arc(im, (50,668,690,778), prog, turns=1.30, start=-160)
    out=im.convert('RGB')
    if k>=n-3:
        wl=[90,260,620][k-(n-3)]
        out=whip(out, -wl, taps=5+2*(k-(n-3)))
    return out

def scene05(k, n):
    im=Image.open(os.path.join(FINAL,'05_eyes.png')).convert('RGBA')
    if k<10:
        t=ease_io(k/9.0); s=3.2-(3.2-1.0)*t
        cy=560+(640-560)*t
        im=zoom(im, s, 350, cy)
    else:
        s2=1.0+0.015*((k-10)/(n-11))
        im=zoom(im, s2, 360, 640)
    return im.convert('RGB')

def scene06(k, n):
    im=finished('s06_waves.png', 0.26); d=ImageDraw.Draw(im)
    f=cf.ZILLA(64); idx=0
    for txt,y in (("HE STILL",572),("BELIEVES",636)):
        x=116
        for ch in txt:
            gw=f.getlength(ch)
            if ch!=' ':
                appear=idx/1.3
                if k>=appear:
                    age=k-appear; t=min(1.0, age/4.0)
                    g=int(185+70*t)
                    d.text((x+3,y+4), ch, font=f, fill=cf.rgb('#05060A'), anchor='lm')
                    d.text((x,y), ch, font=f, fill=(g,g,g), anchor='lm')
                idx+=1
            x+=gw
    return im.convert('RGB')

def scene07(k, n):
    out=Image.open(os.path.join(FINAL,'07_desk.png')).convert('RGB')
    if k>=n-3:
        out=vsquash(out, [0.30,0.12,0.045][k-(n-3)], flash=[0.0,0.05,0.18][k-(n-3)])
    return out

def scene08(k, n):
    im=Image.open(os.path.join(FINAL,'08_memory.png')).convert('RGB')
    if k<3:
        im=vsquash(im, [0.10,0.42,0.86][k], flash=[0.35,0.15,0.04][k])
        im=shift(im, [-3, 2, -1][k], 0)
    return zoom(im, 1.0+0.02*(k/(n-1)), 360, 640)

def scene09(k, n):
    im=Image.open(os.path.join(FINAL,'09_candle.png')).convert('RGB')
    return zoom(im, 1.0+0.02*(k/(n-1)), 360, 640)

def scene10(k, n):
    im=base10()
    f=standee_layer(610)
    fx=(W-f.width)//2+6; fy=330
    paste_shadow(im, f, fx, fy, blur=12, alpha=0.5, off=(9,10))
    out=im.convert('RGB')
    if k<9:
        s=1.08-0.08*ease_out3(k/8); return zoom(out, s, 360, 700)
    s=1.0+0.05*((k-9)/(n-10)); out=zoom(out, s, 360, 640)
    if k>=n-2: out=whip(out, [220,520][k-(n-2)], taps=7+2*(k-(n-2)))
    return out

def scene11(k, n):
    im=base11(); d=ImageDraw.Draw(im)
    f=cf.ANTON(168)
    nshow=[2,3,5,6,8][min(k,4)]
    prev=[0,2,3,5,6][min(k,4)]
    big=cf.ANTON(int(168*1.15)) if k<5 else None
    draw_pop(d, "NAPOLEON", f, (360,520), cf.rgb('#E2E2E3'), shadow=(5,6,cf.rgb('#0B0703')), n_show=nshow, prev_show=prev, big=big)
    fg=standee_layer(600)
    fx=(W-fg.width)//2; fy=318
    sh=Image.new('RGBA',(W,H),(0,0,0,0))
    ImageDraw.Draw(sh).ellipse([fx+40,fy+600-24,fx+fg.width-40,fy+600+28], fill=(8,4,2,150))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    paste_shadow(im, fg, fx, fy, blur=9, alpha=0.45, off=(5,6))
    d=ImageDraw.Draw(im)
    if k>=17:
        e=ease_out3(min(1,(k-17+1)/4)); dx=int(260*(1-e))
        for txt,yy in (("DIED OF",958),("BOREDOM",1012)):
            d.text((360+dx+3,yy+4), txt, font=cf.ARCH(46), fill=cf.rgb('#0B0703'), anchor='mm')
            d.text((360+dx,yy), txt, font=cf.ARCH(46), fill=cf.rgb(cf.CARD), anchor='mm')
    out=zoom(im.convert('RGB'), 1.0+0.04*(k/(n-1)), 360, 640)
    if k>=n-3: out=whip(out, [160,380,760][k-(n-3)], taps=5+2*(k-(n-3)))
    return out

def scene12a(k, n):
    im=base12a(); d=ImageDraw.Draw(im)
    f=cf.ARCH(84)
    while d.textlength("THREE REASONS", font=f) > 660 and f.size>40: f=cf.ARCH(f.size-2)
    if k>=1:
        nshow=[3,6,9,11,13][min(k-1,4)]
        prev=[0,3,6,9,11][min(k-1,4)]
        big=cf.ARCH(int(f.size*1.15)) if k<6 else None
        draw_pop(d, "THREE REASONS", f, (360,534), cf.rgb('#F9F8FA'), shadow=(5,6,cf.rgb('#2A2A2A')), n_show=nshow, prev_show=prev, big=big, stroke=3, stroke_fill=cf.rgb('#2A2A2A'))
    tiles=[("I","ISLAND"),("B","BOREDOM"),("H","HABITS")]
    for i,(ch,cap) in enumerate(tiles):
        st=[10,13,15][i]
        if k<st: continue
        e=ease_out3(min(1,(k-st+1)/2)); sc=1.0+0.15*(1-e)
        x=136+i*164; y=636; w=134; h=112
        tw,th=int(w*sc), int(h*sc)
        tx=x-(tw-w)//2; ty=y-(th-h)//2
        d.rounded_rectangle([tx,ty,tx+tw,ty+th], radius=max(6,int(11*sc)), fill=cf.rgb(cf.AEV), outline=cf.rgb('#0E0D3A'), width=4)
        d.text((x+67,y+46), ch, font=cf.ARCH(int(58*sc)), fill=cf.rgb(cf.AEL), anchor='mm')
        if sc<1.02: d.text((x+67,y+90), cap, font=cf.ARCH(15), fill=cf.rgb(cf.AEL), anchor='mm')
    if k>=35:
        prog=min(1.0,(k-35+1)/3)
        im=marker_arc(im, (104,616,616,768), prog, turns=1.3, start=-140)
    out=zoom(im.convert('RGB'), 1.0+0.012*(k/(n-1)), 360, 640)
    if k>=n-3:
        wl=[220,520,980][k-(n-3)]
        out=whip(out, wl, taps=6+3*(k-(n-3)))
        if k==n-1: out=Image.blend(out, Image.new('RGB',(W,H),(250,246,225)), 0.35)
    return out

def scene12b(k, n):
    im=base12b(); d=ImageDraw.Draw(im)
    def fit(fn, text, maxw, start):
        sz=start
        while sz>10:
            ff=fn(sz)
            if d.textlength(text, font=ff)<=maxw: return ff
            sz-=2
        return fn(10)
    f1=fit(cf.ARCH,"WHYHEWASMISERABLE",660,70)
    e=ease_out3(min(1,(k+1)/2)); sc=1.0+0.05*(1-e)
    cf.drop_type(im, (360,636), "WHYHEWASMISERABLE", cf.ARCH(int(f1.size*sc)), cf.rgb('#EDE9DC'), 'mm', shadow=(3,4,cf.rgb(cf.YOUT)), stroke=3, stroke_fill=cf.rgb(cf.YOUT))
    f2=fit(cf.ARCH,"• COM",660,56)
    if k>=18:
        e=ease_out3(min(1,(k-18+1)/4)); dx=int(320*(1-e))
        cf.drop_type(im, (360+dx,716), "• COM", f2, cf.rgb('#EDE9DC'), 'mm', shadow=(3,4,cf.rgb(cf.YOUT)), stroke=3, stroke_fill=cf.rgb(cf.YOUT))
    return im.convert('RGB')

# cut grid — edit sheet s4 (frames are 0-based, [start, end))
SEG = [ (0,   26,  scene01),
        (26,  60,  scene02),
        (60,  109, scene03),
        (109, 142, scene04),
        (142, 169, scene05),
        (169, 219, scene06),
        (219, 259, scene07),
        (259, 274, scene08),
        (274, 289, scene09),
        (289, 322, scene10),
        (322, 354, scene11),
        (354, 400, scene12a),
        (400, 432, scene12b) ]
TOTAL = SEG[-1][1]
assert TOTAL == 432, TOTAL
CUTS = [s for s,_,_ in SEG[1:]]

# ---------------- audio ----------------
SR=44100
def make_audio(path):
    total=TOTAL/FPS
    N=int(total*SR)
    out=np.zeros((N,2), dtype=np.float32)
    rng=np.random.default_rng(7)
    def add(buf, start):
        i=int(start*SR); j=min(N, i+len(buf))
        if i>=N: return
        if buf.ndim==1: buf=np.stack([buf,buf],axis=1)
        out[i:j]+=buf[:j-i]
    def kick(dur=0.22, f0=120, f1=44, amp=0.9):
        t=np.arange(int(dur*SR))/SR
        f=f1+(f0-f1)*np.exp(-t*28)
        ph=2*np.pi*np.cumsum(f)/SR
        return (np.sin(ph)*np.exp(-t*16)*amp).astype(np.float32)
    def noise(dur, amp=0.5, decay=60, hp=False):
        n=int(dur*SR); x=rng.normal(0,1,n).astype(np.float32)
        x*=np.exp(-np.arange(n)/SR*decay)
        if hp: x=np.diff(x, append=0)
        return x*amp/max(np.abs(x).max(),1e-9)
    def whoosh(dur=0.35, amp=0.5):
        n=int(dur*SR); t=np.arange(n)/n
        x=rng.normal(0,1,n).astype(np.float32)
        x=np.convolve(x, np.ones(8)/8, 'same')-np.convolve(x, np.ones(64)/64, 'same')
        env=np.sin(np.pi*t)**2
        return (x*env*amp/max(np.abs(x).max(),1e-9)).astype(np.float32)
    def bell(dur=0.8, f=660, amp=0.3):
        t=np.arange(int(dur*SR))/SR
        return (np.sin(2*np.pi*f*t)*np.exp(-t*5)*amp + np.sin(2*np.pi*f*2.01*t)*np.exp(-t*8)*amp*0.4).astype(np.float32)
    def bass(dur, f=73.42, amp=0.25):
        t=np.arange(int(dur*SR))/SR
        env=np.minimum(1,t*30)*np.exp(-t*1.2)
        return ((np.sin(2*np.pi*f*t)+0.35*np.sin(2*np.pi*f*2*t))*env*amp).astype(np.float32)

    BPM=146; beat=60/BPM
    mem0, mem1 = 17.27, 19.27
    t=0.0; step=0; pat_k=[1,0,0,1,0,0,1,0]; pat_h=[1,0,1,0,1,0,1,0]
    while t < total-0.1:
        in_mem = (mem0 <= t < mem1-0.15)
        if not in_mem:
            if pat_k[step%8]: add(kick(), t)
            if pat_h[step%8]: add(noise(0.05, 0.16, 120, hp=True), t+beat/2)
            if step%8==4: add(noise(0.12, 0.30, 40), t)
            if step%2==0: add(bass(beat*0.95, 73.42 if (step//2)%2==0 else 87.31, 0.20), t)
        t+=beat/2; step+=1
    for c in CUTS:
        add(whoosh(0.30, 0.30), max(0,c-0.18))
        add(kick(0.22, 130, 40, 0.7), c)
    add(kick(0.30, 150, 38, 1.0), 21.47); add(whoosh(0.45, 0.55), 21.30)
    add(kick(0.34, 160, 36, 1.1), 26.667); add(whoosh(0.5, 0.65), 26.50)
    add(noise(1.15, 0.05, 0.0)*np.linspace(1,0.6,int(1.15*SR)), mem0)
    add(noise(0.06, 0.4, 90), mem0)
    tt=np.arange(int(2.0*SR))/SR
    w=(np.sin(2*np.pi*110*tt)*np.sin(2*np.pi*0.23*tt)*0.12).astype(np.float32)
    add(w, mem0)
    add(bell(1.0, 220, 0.25), 18.27)
    for f,a in [(146.83,0.18),(174.61,0.15),(220.0,0.12)]:
        add(bass(total-26.667-0.1, f, a), 26.667)
    out=out/max(np.abs(out).max(),1e-6)
    rms=np.sqrt(np.mean(out**2)); target=10**(-16.2/20)
    out=out*(target/rms)*1.22
    knee=0.55; ceiling=0.84
    over=np.abs(out)>knee
    out[over]=np.sign(out[over])*(knee+(ceiling-knee)*np.tanh((np.abs(out[over])-knee)/(ceiling-knee)))
    rms2=np.sqrt(np.mean(out**2)); out*=min(target/max(rms2,1e-6), 1.0)
    peak=np.abs(out).max()
    pcm=(np.clip(out,-1,1)*32767).astype(np.int16)
    w=wave.open(path,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(pcm.tobytes()); w.close()
    print("audio:", path, "dur", round(N/SR,2), "rms dB", round(float(20*np.log10(max(np.sqrt(np.mean(out**2)),1e-9))),1), "peak dB", round(float(20*np.log10(max(peak,1e-9))),1))

def main():
    wav=os.path.join(OUTDIR,'animatic_audio.wav')
    make_audio(wav)
    out_mp4=os.path.join(OUTDIR,'WHY_WAS_NAPOLEON_MISERABLE_animatic.mp4')
    cmd=[FFMPEG,'-y','-hide_banner','-loglevel','error',
         '-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
         '-i',wav,
         '-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',
         '-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart', out_mp4]
    p=subprocess.Popen(cmd, stdin=subprocess.PIPE)
    idx=0
    for (s,e,fn) in SEG:
        n=e-s
        for k in range(n):
            im=fn(k,n)
            if im.size!=(W,H): im=im.resize((W,H), Image.LANCZOS)
            p.stdin.write(im.convert('RGB').tobytes())
            idx+=1
        print(f"scene {fn.__name__}: frames {s}-{e-1} done")
    p.stdin.close(); rc=p.wait()
    print("ffmpeg rc:", rc, "frames:", idx, "->", out_mp4, os.path.getsize(out_mp4)//1024, "KB")

if __name__=='__main__':
    main()
