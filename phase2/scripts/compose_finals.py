#!/usr/bin/env python3
"""Phase 2 — final frame compositor (rebuilt after sandbox reset).
Reads raw/ generated plates, composites typography + cards + marker, applies the
Bible finish stack (halftone 2.7px -33deg, weave, vignette). Writes final/*.png
Run: python3 phase2/scripts/compose_finals.py
"""
import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
FD   = os.path.join(HERE, 'fonts')
RAW  = os.path.join(ROOT, 'phase2', 'final_frames', 'raw')
OUT  = os.path.join(ROOT, 'phase2', 'final_frames', 'final')
W, H = 720, 1280

# ---------------- palette (Style Bible s3) ----------------
INK='#141213'; WHITE='#F1ECEB'; CARD='#EAE7DA'; CREAM='#EAE7DA'
SAGE='#ADB6AC'; SAGE2='#E2DFD4'; SUN='#CE985F'
CRIM='#8A1F23'; CRIM2='#3F1E1F'; HAR='#972E30'; MAROON='#6A3A38'; NAVY='#0F161E'
TYEL='#E8B866'; TRED='#D15E5F'; TBLUE='#BFBFD9'
GOLD='#8D663B'; GOLD2='#B08D58'; GOLD3='#5A3F26'
NIGHT='#0D1018'; WAVE1='#255FAB'; WAVE2='#122243'; WAVE3='#306ACF'; WAVE4='#20598F'
SWIRL='#657885'; MRKR='#C2303E'
GRAPH='#E5E7E7'; GRID='#B9D6D2'; AEV='#161566'; AEL='#8A8BD8'
YOUT='#1F1E06'; KEYL='#F6F0E0'
CCRED='#7E201E'; CCBLK='#150909'; CCC2='#C0BCA2'

def rgb(h):
    h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
def F(name,size): return ImageFont.truetype(os.path.join(FD,name), int(size))
def ANTON(s): return F('Anton-Regular.ttf', s)
def ARCH(s): return F('ArchivoBlack-Regular.ttf', s)
def ZILLA(s,bold=True): return F('ZillaSlab-Bold.ttf' if bold else 'ZillaSlab-Regular.ttf', s)
def CINZEL(s,bold=True): return F('Cinzel-Bold.ttf' if bold else 'Cinzel-Regular.ttf', s)
def RYE(s): return F('Rye-Regular.ttf', s)

def load(name):
    im=Image.open(os.path.join(RAW,name)).convert('RGB')
    return im.resize((W,H), Image.LANCZOS)

def save(im,name):
    os.makedirs(OUT, exist_ok=True)
    im.convert('RGB').save(os.path.join(OUT,name))
    print('saved', name)

# ---------------- finish stack ----------------
def halftone(im, period=2.7, angle=-33.0, amp=0.045):
    a=np.asarray(im,dtype=np.float32); h,w=a.shape[:2]
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    th=math.radians(angle)
    u=xx*math.cos(th)+yy*math.sin(th); v=-xx*math.sin(th)+yy*math.cos(th)
    scr=np.cos(2*np.pi*u/period)*np.cos(2*np.pi*v/period)
    out=a*(1.0+amp*scr[...,None])
    return Image.fromarray(np.clip(out,0,255).astype(np.uint8))

def weave(im, amp=0.012, period=6.0):
    a=np.asarray(im,dtype=np.float32); h,w=a.shape[:2]
    rng=np.random.default_rng(seed=w*31+h)
    n=rng.normal(0,1,(h,w)).astype(np.float32)
    n=Image.fromarray(((n-n.min())/(n.max()-n.min())*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
    n=(np.asarray(n,dtype=np.float32)/255.0-0.5)*2.0
    out=a*(1.0+amp*n[...,None])
    return Image.fromarray(np.clip(out,0,255).astype(np.uint8))

def vignette(im, strength=0.30, inner=0.55, color=(12,11,12)):
    a=np.asarray(im,dtype=np.float32); h,w=a.shape[:2]
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    cx,cy=w/2.0,h/2.0
    r=np.sqrt(((xx-cx)/(w*0.5))**2+((yy-cy)/(h*0.5))**2)/math.sqrt(2.0)
    t=np.clip((r-inner)/(1.0-inner),0,1)**1.6*strength
    col=np.array(color,dtype=np.float32)
    out=a*(1.0-t[...,None])+col[None,None,:]*t[...,None]
    return Image.fromarray(np.clip(out,0,255).astype(np.uint8))

def finish(im, vig=0.30):
    im=halftone(im); im=weave(im); im=vignette(im, strength=vig)
    return im

# ---------------- small utilities ----------------
def soft_shadow(layer, blur=9, alpha=0.5, off=(6,8)):
    a=layer.split()[3]
    sh=Image.new('RGBA', layer.size, (8,6,5,0))
    sh.putalpha(a.point(lambda v: int(v*alpha)))
    canvas=Image.new('RGBA',(layer.width+abs(off[0])+8, layer.height+abs(off[1])+8),(0,0,0,0))
    canvas.alpha_composite(sh, (max(off[0],0), max(off[1],0)))
    canvas=canvas.filter(ImageFilter.GaussianBlur(blur))
    return canvas

def paste_with_shadow(im, layer, x, y, blur=10, alpha=0.5, off=(7,9)):
    sh=soft_shadow(layer, blur, alpha, off)
    im.alpha_composite(sh, (int(x)-max(off[0],0), int(y)-max(off[1],0)))
    im.alpha_composite(layer, (int(x),int(y)))

def drop_type(img, xy, text, font, fill, anchor='mm', shadow=(4,5,(14,12,10)), stroke=0, stroke_fill=None):
    d=ImageDraw.Draw(img)
    if shadow:
        d.text((xy[0]+shadow[0], xy[1]+shadow[1]), text, font=font, fill=shadow[2], anchor=anchor, stroke_width=stroke, stroke_fill=shadow[2])
    d.text(xy, text, font=font, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=stroke_fill)

def edge_text(d, w, h, word, font, fill, pad=22, step=None):
    step=step or int(font.size*0.95)
    for side,x in ((0,pad),(1,w-pad)):
        y=(int(h-font.size*0.5)-step*len(word))/2
        for ch in word:
            d.text((x,y), ch, font=font, fill=fill, anchor='mm'); y+=step

# ---------------- figure cut-out ----------------
_FIG={}
def fig():
    if 'f' in _FIG: return _FIG['f']
    im=Image.open(os.path.join(RAW,'napoleon_sheet.png')).convert('RGB')
    a=np.asarray(im,dtype=np.float32)
    bg=np.median(a[:20,:20].reshape(-1,3),axis=0)
    d=np.abs(a-bg).sum(2)
    m=(d>42)
    rows=m.sum(1)
    ys=np.where(rows>3)[0]
    segs=[]; s=ys[0]; p=ys[0]
    for y in ys[1:]:
        if y>p+4: segs.append((int(s),int(p))); s=y
        p=y
    segs.append((int(s),int(p)))
    big=[sg for sg in segs if sg[1]-sg[0]>200]
    y0,y1=sorted(big)[0]                      # top figure (front view)
    sub=m[y0:y1+1]
    xs=np.where(sub.any(0))[0]
    x0,x1=int(xs.min()),int(xs.max())
    crop=im.crop((x0,y0,x1+1,y1+1)).convert('RGB')
    cm=m[y0:y1+1, x0:x1+1]
    bm=Image.fromarray((cm*255).astype(np.uint8),'L')
    bw=(bm.point(lambda v: 255 if v>128 else 0))
    # flood-fill the outside so light interior areas stay opaque
    fillimg=bw.copy()
    for corner in ((0,0),(fillimg.width-1,0),(0,fillimg.height-1),(fillimg.width-1,fillimg.height-1)):
        if fillimg.getpixel(corner)==0: ImageDraw.floodfill(fillimg, corner, 128)
    arr=np.asarray(fillimg)
    alpha=np.where(arr==128, 0, 255).astype(np.uint8)
    al=Image.fromarray(alpha,'L').filter(ImageFilter.GaussianBlur(0.5))
    out=crop.convert('RGBA'); out.putalpha(al)
    bb=out.getbbox(); out=out.crop(bb)
    _FIG['f']=out
    return out

def napoleon_sized(height):
    f=fig(); w=int(f.width*height/f.height)
    return f.resize((w,int(height)), Image.LANCZOS)

def keylined(layer, color=KEYL, grow=4):
    a=layer.split()[3]
    m=a.filter(ImageFilter.MaxFilter(grow*2+1))
    base=Image.new('RGBA', layer.size, rgb(color)+(0,))
    base.putalpha(m)
    base.alpha_composite(layer)
    return base

# ---------------- paper / cards ----------------
def paper_fill(w,h,base=CARD,seed=1):
    rng=np.random.default_rng(seed)
    a=np.ones((h,w,3),dtype=np.float32)*np.array(rgb(base),dtype=np.float32)
    n=rng.normal(0,1,(h//2,w//2)).astype(np.float32)
    n=np.asarray(Image.fromarray(((n-n.min())/(n.max()-n.min())*255).astype(np.uint8)).resize((w,h),Image.BILINEAR),dtype=np.float32)/255.0-0.5
    a*= (1.0+0.05*n[...,None])
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA')

def draw_jester(d, cx, cy, s=1.0):
    body=rgb('#B23232'); body2=rgb('#2F7A5A'); skin=rgb('#E7C49B'); ink=rgb('#191411'); gold=rgb('#D8B24A')
    # legs
    for sx in (-1,1):
        d.polygon([(cx+sx*10*s,cy+52*s),(cx+sx*4*s,cy+52*s),(cx+sx*2*s,cy+96*s),(cx+sx*16*s,cy+104*s),(cx+sx*20*s,cy+96*s)], fill=body2 if sx<0 else body)
        d.ellipse([cx+sx*8*s-14*s, cy+100*s, cx+sx*8*s+14*s, cy+112*s], fill=ink)
    # body
    d.polygon([(cx-26*s,cy-10*s),(cx+26*s,cy-10*s),(cx+34*s,cy+54*s),(cx-34*s,cy+54*s)], fill=body)
    for i in range(4):
        for j in range(3):
            x=cx-30*s+i*18*s+(9*s if j%2 else 0); y=cy-2*s+j*18*s
            d.polygon([(x,y-9*s),(x+9*s,y),(x,y+9*s),(x-9*s,y)], fill=gold if (i+j)%2 else body2)
    # arms
    d.line([(cx-28*s,cy-4*s),(cx-56*s,cy+16*s)], fill=body2, width=int(11*s))
    d.line([(cx+28*s,cy-4*s),(cx+56*s,cy+16*s)], fill=body2, width=int(11*s))
    for sx in (-1,1): d.ellipse([cx+sx*56*s-8*s, cy+10*s, cx+sx*56*s+8*s, cy+24*s], fill=skin)
    # ruff
    for i in range(7):
        d.ellipse([cx-30*s+i*8.5*s, cy-24*s, cx-30*s+i*8.5*s+12*s, cy-8*s], fill=rgb('#F4EEDF'), outline=ink)
    # head
    d.ellipse([cx-18*s, cy-56*s, cx+18*s, cy-22*s], fill=skin, outline=ink, width=max(2,int(2*s)))
    d.ellipse([cx-9*s, cy-44*s, cx-4*s, cy-39*s], fill=ink); d.ellipse([cx+4*s, cy-44*s, cx+9*s, cy-39*s], fill=ink)
    d.arc([cx-7*s, cy-36*s, cx+7*s, cy-26*s], 20, 160, fill=ink, width=max(2,int(2*s)))
    # hat
    for sx,col in ((-1,body2),(0,body),(1,body2)):
        tipx=cx+sx*30*s; tipy=cy-88*s
        d.polygon([(cx+sx*6*s, cy-54*s),(cx+sx*16*s, cy-52*s),(tipx,tipy)], fill=col, outline=ink)
        d.ellipse([tipx-6*s, tipy-6*s, tipx+6*s, tipy+8*s], fill=gold, outline=ink)
    d.rectangle([cx-17*s, cy-58*s, cx+17*s, cy-50*s], fill=gold, outline=ink)

def draw_ribbon(d, cx, y, w, h, text, font, fill='#EFE6D2', ink='#231A14', edge='#231A14'):
    pts=[(cx-w/2,y),(cx+w/2,y),(cx+w/2+14,y+h/2),(cx+w/2,y+h),(cx-w/2,y+h),(cx-w/2-14,y+h/2)]
    d.polygon(pts, fill=rgb(fill), outline=rgb(edge))
    d.line(pts+[pts[0]], fill=rgb(edge), width=3)
    d.text((cx+1,y+h/2+1), text, font=font, fill=rgb(edge), anchor='mm')
    d.text((cx,y+h/2), text, font=font, fill=rgb(ink), anchor='mm')

def make_joker_card(w=252,h=436,ribbon="ENIGME",edge="NAPOLEON"):
    c=paper_fill(w,h,seed=11); d=ImageDraw.Draw(c)
    d.rectangle([5,5,w-6,h-6], outline=rgb('#261B14'), width=4)
    d.rectangle([14,14,w-15,h-15], outline=rgb('#261B14'), width=2)
    draw_jester(d, w/2, int(h*0.44), s=w/252.0*1.25)
    draw_ribbon(d, w/2, int(h*0.76), int(w*0.78), 44, ribbon, CINZEL(28), ink='#231A14')
    ef=CINZEL(17); d.text((28,h/2), "N", font=ef, fill=rgb('#231A14'), anchor='mm')
    edge_text(d, w, h, edge, ef, rgb('#231A14'), pad=27, step=15)
    return c

def make_standee_card(w=200,h=368,ribbon="EMPEREUR",edge="NAPOLEON"):
    c=paper_fill(w,h,seed=12); d=ImageDraw.Draw(c)
    d.rectangle([4,4,w-5,h-5], outline=rgb('#261B14'), width=4)
    d.rectangle([12,12,w-13,h-13], outline=rgb('#261B14'), width=2)
    f=napoleon_sized(int(h*0.62))
    c.alpha_composite(f, (int(w/2-f.width/2), int(h*0.09)))
    draw_ribbon(d, w/2, int(h*0.755), int(w*0.80), 40, ribbon, CINZEL(22), ink='#231A14')
    ef=CINZEL(15)
    edge_text(d, w, h, edge, ef, rgb('#231A14'), pad=22, step=13)
    return c

def make_tarot(title, field, numeral, emblem='crown', w=140, h=236):
    c=paper_fill(w,h,seed=hash(title)%999); d=ImageDraw.Draw(c)
    d.rectangle([4,4,w-5,h-5], outline=rgb('#2A1C14'), width=3)
    d.rectangle([16,34,w-17,h-64], fill=rgb(field), outline=rgb('#2A1C14'), width=3)
    d.text((w/2,20), numeral, font=CINZEL(17), fill=rgb('#2A1C14'), anchor='mm')
    d.text((w/2,h-30), title, font=CINZEL(15), fill=rgb('#2A1C14'), anchor='mm')
    cx,cy=w/2,(34+h-64)/2
    ink=rgb('#2A1C14'); gold=rgb('#E8D28A')
    if emblem=='crown':
        d.polygon([(cx-26,cy+16),(cx-30,cy-14),(cx-14,cy+2),(cx,cy-22),(cx+14,cy+2),(cx+30,cy-14),(cx+26,cy+16)], fill=gold, outline=ink)
        d.rectangle([cx-26,cy+14,cx+26,cy+22], fill=gold, outline=ink)
    elif emblem=='island':
        d.ellipse([cx-30,cy-4,cx+42,cy+24], fill=rgb('#255FAB'), outline=ink)
        d.polygon([(cx-16,cy+4),(cx-4,cy-16),(cx+8,cy+4)], fill=rgb('#6B614F'), outline=ink)
        d.line([(cx+18,cy+8),(cx+18,cy-24)], fill=ink, width=3)
        d.polygon([(cx+18,cy-24),(cx+40,cy-10),(cx+18,cy-6)], fill=rgb('#F4EEDF'), outline=ink)
    else:  # crossed swords
        for sx in (-1,1):
            d.line([(cx-sx*22,cy+22),(cx+sx*22,cy-22)], fill=ink, width=5)
            d.line([(cx-sx*14,cy+6),(cx-sx*6,cy+14)], fill=rgb('#B08D58'), width=4)
    return c

def marker_ellipse(img, box, color=MRKR, width=7, turns=1.30, start=-150):
    x0,y0,x1,y1=box; cx=(x0+x1)/2; cy=(y0+y1)/2; rx=(x1-x0)/2; ry=(y1-y0)/2
    layer=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(layer)
    N=260; pts=[]
    for i in range(N+1):
        t=i/N; ang=math.radians(start)+t*2*math.pi*turns
        wob=1+0.018*math.sin(ang*2.3+0.7)+0.012*math.sin(ang*4.1)
        grow=1+0.045*max(0,(t-0.78)/0.22)
        pts.append((cx+rx*wob*grow*math.cos(ang), cy+ry*wob*grow*math.sin(ang)))
    for i in range(len(pts)-1):
        d.line([pts[i],pts[i+1]], fill=rgb(color)+(235,), width=width, joint='curve')
    layer=layer.filter(ImageFilter.GaussianBlur(0.5))
    img.alpha_composite(layer); return img

# =====================================================================
def scene01():
    im=load('s01_bg.png').convert('RGBA')
    card=make_joker_card(252,436).rotate(17, expand=True, resample=Image.BICUBIC)
    paste_with_shadow(im, card, 258, 448, blur=13, alpha=0.42, off=(10,14))
    save(finish(im.convert('RGB'), 0.26), '01_enigma.png')

def scene02():
    im=load('s02_bedroom.png').convert('RGBA'); d=ImageDraw.Draw(im)
    card=make_standee_card(200,368).rotate(-2, expand=True, resample=Image.BICUBIC)
    cx,cy=360-card.width//2, 442
    for y in range(118, cy+8, 14):
        d.ellipse([360-6,y,360+6,y+14], outline=rgb('#4A3323'), width=3)
        d.arc([360-4,y+2,360+4,y+12], 200, 340, fill=rgb('#A9834F'), width=2)
    paste_with_shadow(im, card, cx, cy, blur=11, alpha=0.5, off=(7,10))
    save(finish(im.convert('RGB'), 0.26), '02_rise.png')

def scene03():
    im=load('s03_booth.png').convert('RGBA'); d=ImageDraw.Draw(im)
    f=RYE(50)
    while d.textlength("EMPIRE", font=f)>360 and f.size>24: f=RYE(f.size-2)
    drop_type(im,(360,388),"EMPIRE",f,rgb('#3A221E'),'mm',shadow=None)
    drop_type(im,(363,1006),"1 FRANC",CINZEL(32),rgb('#3A221E'),'mm',shadow=None)
    cards=[(make_tarot('EMPEROR',TYEL,'XI','crown'),   26, 1046, -6),
           (make_tarot('EXILE',TRED,'XVIII','island'), 290, 1040,  0),
           (make_tarot('WATERLOO',TBLUE,'XIX','swords'),554, 1046,  6)]
    for c,x,y,rot in cards:
        cc=c.rotate(rot, expand=True, resample=Image.BICUBIC)
        paste_with_shadow(im, cc, x, y, blur=9, alpha=0.5, off=(5,7))
    save(finish(im.convert('RGB'), 0.26), '03_price.png')

def scene04():
    im=load('s04_wall.png').convert('RGBA'); d=ImageDraw.Draw(im)
    f=ARCH(88)
    while d.textlength("BY HIS PAST", font=f)>616 and f.size>30: f=ARCH(f.size-2)
    drop_type(im,(360,722),"BY HIS PAST",f,rgb(WHITE),'mm',shadow=(5,6,rgb('#0D0D10')))
    im=marker_ellipse(im,(50,668,690,778),turns=1.30,start=-160)
    save(finish(im.convert('RGB'), 0.26), '04_past.png')

def scene05():
    im=load('s05_oval.png').convert('RGBA')
    save(finish(im.convert('RGB'), 0.26), '05_eyes.png')

def scene06():
    im=load('s06_waves.png').convert('RGBA'); d=ImageDraw.Draw(im)
    f=ZILLA(64)
    for txt,y in (("HE STILL",572),("BELIEVES",636)):
        x=116
        for ch in txt:
            gw=f.getlength(ch)
            if ch!=' ':
                d.text((x+3,y+4), ch, font=f, fill=rgb('#05060A'), anchor='lm')
                d.text((x,y), ch, font=f, fill=rgb(WHITE), anchor='lm')
            x+=gw
    save(finish(im.convert('RGB'), 0.26), '06_believes.png')

def scene07():
    im=load('s07_desk.png').convert('RGBA')
    a=np.asarray(im.convert('RGB'),dtype=np.float32)
    r,g,b=a[...,0],a[...,1],a[...,2]
    m=(r>110)&(r-g>45)&(r-b>45)
    # restrict strictly to the card band rectangle
    keep=np.zeros_like(m); keep[830:950, 400:670]=True
    m &= keep
    ys,xs=np.where(m)
    cx,cy=float(xs.mean()),float(ys.mean())
    print("S07 band centre", round(cx), round(cy), "x", xs.min(), xs.max(), "y", ys.min(), ys.max())
    X=np.stack([xs-cx, ys-cy],1).astype(np.float64)
    C=X.T@X/len(X); w,v=np.linalg.eigh(C); dvec=v[:,np.argmax(w)]
    ang=math.degrees(math.atan2(dvec[1], dvec[0]))
    if ang>90: ang-=180
    if ang<-90: ang+=180
    # paint the type rotated to the band angle
    layer=Image.new('RGBA',(W,H),(0,0,0,0)); dl=ImageDraw.Draw(layer)
    f=ARCH(30)
    dl.text((cx+2,cy+2), "NO RULE", font=f, fill=rgb('#241110'), anchor='mm')
    dl.text((cx,cy), "NO RULE", font=f, fill=rgb('#F4E9E4'), anchor='mm')
    layer=layer.rotate(ang, center=(cx,cy), resample=Image.BICUBIC)
    im.alpha_composite(layer)
    save(finish(im.convert('RGB'), 0.26), '07_desk.png')

def scene08():
    im=load('s08_crt.png').convert('RGBA')
    save(finish(im.convert('RGB'), 0.22), '08_memory.png')

def scene09():
    im=load('s09_smoke.png').convert('RGBA')
    save(finish(im.convert('RGB'), 0.24), '09_candle.png')

# ---------------- closing plates (procedural fallbacks; regenerated next pass) ----------------
def _sky_stars(im, n=150, seed=5, box=(0,0,W,840)):
    d=ImageDraw.Draw(im); rng=np.random.default_rng(seed)
    for _ in range(n):
        x=rng.uniform(box[0],box[2]); y=rng.uniform(box[1],box[3]); r=rng.uniform(0.8,2.0)
        c=int(rng.uniform(170,245)); d.ellipse([x-r,y-r,x+r,y+r], fill=(c,c,c,255))

def _cloud(d, cx, cy, s, seed=3):
    rng=np.random.default_rng(seed)
    for i in range(9):
        ex=rng.uniform(-70,70)*s; ey=rng.uniform(-14,14)*s
        rw=rng.uniform(28,56)*s; rh=rng.uniform(16,30)*s
        d.ellipse([cx+ex-rw,cy+ey-rh,cx+ex+rw,cy+ey+rh], fill=rgb('#B8B3AC')+(255,))

def _buildings(im, base_y, col, win_col, hmin, hmax, seed):
    d=ImageDraw.Draw(im); rng=np.random.default_rng(seed)
    x=-20
    while x<W+20:
        bw=rng.uniform(46,92); bh=rng.uniform(hmin,hmax)
        d.rectangle([x, base_y-bh, x+bw, base_y], fill=rgb(col))
        d.polygon([(x-6,base_y-bh),(x+bw/2, base_y-bh-rng.uniform(14,30)),(x+bw+6,base_y-bh)], fill=rgb(col))
        wy=base_y-bh+14
        while wy < base_y-18:
            wx=x+10
            while wx < x+bw-12:
                if rng.uniform()<0.55: d.rectangle([wx,wy,wx+8,wy+13], fill=rgb(win_col))
                wx+=17
            wy+=24
        x+=bw+rng.uniform(-4,6)

def s10_base():
    im=Image.new('RGBA',(W,H),rgb('#0A0A0A')+(255,))
    _sky_stars(im, 170, 7, (0,0,W,860))
    d=ImageDraw.Draw(im)
    for cx,cy,s,sd in ((105,205,1.0,1),(600,180,1.15,2),(120,330,0.9,4),(620,360,0.8,5),(360,150,0.6,6)):
        _cloud(d,cx,cy,s,sd)
    _buildings(im, 1280, '#4E4034', '#3A3028', 120, 210, 21)
    _buildings(im, 1280, '#6E5F4F', '#E8C46A', 70, 150, 22)
    out=im.convert('RGB')
    out=halftone(out, amp=0.03)
    return out

def scene10():
    im=s10_base().convert('RGBA')
    f=keylined(napoleon_sized(610), KEYL, 4)
    fx=(W-f.width)//2+6; fy=330
    paste_with_shadow(im, f, fx, fy, blur=12, alpha=0.5, off=(9,10))
    save(finish(im.convert('RGB'), 0.26), '10_island.png')

def s11_base():
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    r=np.sqrt((xx-360)**2+((yy-560)*1.15)**2)/520.0
    t=np.clip(r,0,1)**1.4
    c0=np.array(rgb('#815013'),dtype=np.float32); c1=np.array(rgb('#1F1202'),dtype=np.float32)
    img=c0[None,None,:]*(1-t[...,None])+c1[None,None,:]*t[...,None]
    im=Image.fromarray(np.clip(img,0,255).astype(np.uint8)).convert('RGBA')
    d=ImageDraw.Draw(im)
    for lx in (152,568):
        glow=Image.new('RGBA',(W,H),(0,0,0,0)); gd=ImageDraw.Draw(glow)
        gd.ellipse([lx-96,150-96,lx+96,150+96], fill=(255,190,90,70))
        im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(38)))
        d=ImageDraw.Draw(im)
        for y in range(0,120,12): d.ellipse([lx-3,y,lx+3,y+12], outline=rgb('#1A120A'), width=2)
        d.rounded_rectangle([lx-30,92,lx+30,212], radius=10, fill=rgb('#AF822F'), outline=rgb('#140D06'), width=5)
        d.rectangle([lx-30,92,lx+30,110], fill=rgb('#140D06')); d.rectangle([lx-30,196,lx+30,214], fill=rgb('#140D06'))
        for bx in (-14,0,14): d.line([(lx+bx,96),(lx+bx,210)], fill=rgb('#140D06'), width=4)
        d.polygon([(lx-38,92),(lx,58),(lx+38,92)], fill=rgb('#140D06'))
        d.ellipse([lx-8,44,lx+8,62], outline=rgb('#140D06'), width=4)
    hz=794; cols=9; rows=9
    def X(col,y): return 360+(col/4.6)*(360+760*(y-hz)/(H-hz))
    ys=[hz+(H-hz)*((r_/rows)**1.85) for r_ in range(rows+1)]
    pal=[CCRED,CCBLK,CCC2]
    for r_ in range(rows):
        y0,y1=ys[r_],ys[r_+1]
        for c_ in range(-4,5):
            x0a,x1a=X(c_-0.5,y0),X(c_+0.5,y0); x0b,x1b=X(c_-0.5,y1),X(c_+0.5,y1)
            d.polygon([(x0a,y0),(x1a,y0),(x1b,y1),(x0b,y1)], fill=rgb(pal[(c_+r_)%3]))
    return im.convert('RGB')

def scene11():
    im=s11_base().convert('RGBA'); d=ImageDraw.Draw(im)
    d.text((360+5,520+6),"NAPOLEON", font=ANTON(168), fill=rgb('#0B0703'), anchor='mm')
    d.text((360,520),"NAPOLEON", font=ANTON(168), fill=rgb('#E2E2E3'), anchor='mm')
    f=keylined(napoleon_sized(600), KEYL, 4)
    fx=(W-f.width)//2; fy=318
    sh=Image.new('RGBA',(W,H),(0,0,0,0))
    ImageDraw.Draw(sh).ellipse([fx+40,fy+600-24,fx+f.width-40,fy+600+28], fill=(8,4,2,150))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    paste_with_shadow(im, f, fx, fy, blur=9, alpha=0.45, off=(5,6))
    d=ImageDraw.Draw(im)
    for txt,yy_ in (("DIED OF",958),("BOREDOM",1012)):
        d.text((360+3,yy_+4), txt, font=ARCH(46), fill=rgb('#0B0703'), anchor='mm')
        d.text((360,yy_), txt, font=ARCH(46), fill=rgb(CARD), anchor='mm')
    save(finish(im.convert('RGB'), 0.26), '11_reveal.png')

def _graph_paper(px=36):
    im=Image.new('RGBA',(W,H),rgb(GRAPH)+(255,)); d=ImageDraw.Draw(im)
    for x in range(0,W+1,px): d.line([(x,0),(x,H)], fill=rgb(GRID), width=1)
    for y in range(0,H+1,px): d.line([(0,y),(W,y)], fill=rgb(GRID), width=1)
    for x in range(0,W+1,px*5): d.line([(x,0),(x,H)], fill=rgb('#9DBDB8'), width=2)
    for y in range(0,H+1,px*5): d.line([(0,y),(W,y)], fill=rgb('#9DBDB8'), width=2)
    return im

def _calculator(w=230,h=320):
    c=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(c)
    d.rounded_rectangle([0,0,w-1,h-1], radius=18, fill=rgb('#2B2B2E'), outline=rgb('#111113'), width=4)
    d.rounded_rectangle([20,22,w-21,86], radius=6, fill=rgb('#C9C7A8'), outline=rgb('#111113'), width=3)
    cols=['#313134','#313134','#313134','#4A4A4E']
    for r_ in range(4):
        for c_ in range(4):
            x=18+c_*50; y=104+r_*50
            d.rounded_rectangle([x,y,x+42,y+40], radius=7, fill=rgb(cols[c_]), outline=rgb('#151517'), width=2)
            if r_<3 and c_<3:
                d.rectangle([x+12,y+14,x+24,y+20], fill=rgb('#D8D6C4'))
    return c

def s12a_base():
    im=_graph_paper()
    calc=_calculator().rotate(13, expand=True, resample=Image.BICUBIC)
    paste_with_shadow(im, calc, 8, 928, blur=12, alpha=0.45, off=(8,10))
    t1=make_tarot('EXILE',TRED,'XVIII','island',150,250).rotate(-14, expand=True, resample=Image.BICUBIC)
    paste_with_shadow(im, t1, 222, 28, blur=10, alpha=0.4, off=(6,8))
    t2=make_tarot('EMPEROR',TYEL,'XI','crown',150,250).rotate(10, expand=True, resample=Image.BICUBIC)
    paste_with_shadow(im, t2, 512, 932, blur=10, alpha=0.4, off=(6,8))
    jk=make_joker_card(150,262).rotate(-24, expand=True, resample=Image.BICUBIC)
    paste_with_shadow(im, jk, -70, 692, blur=10, alpha=0.4, off=(6,8))
    return im.convert('RGB')

def scene12a():
    im=s12a_base().convert('RGBA'); d=ImageDraw.Draw(im)
    f=ARCH(84)
    while d.textlength("THREE REASONS", font=f) > 660 and f.size>40: f=ARCH(f.size-2)
    d.text((360+5,534+6), "THREE REASONS", font=f, fill=rgb('#2A2A2A'), anchor='mm', stroke_width=3, stroke_fill=rgb('#2A2A2A'))
    d.text((360,534), "THREE REASONS", font=f, fill=rgb('#F9F8FA'), anchor='mm', stroke_width=3, stroke_fill=rgb('#2A2A2A'))
    for i,(ch,cap) in enumerate((("I","ISLAND"),("B","BOREDOM"),("H","HABITS"))):
        x=136+i*164; y=636
        d.rounded_rectangle([x,y,x+134,y+112], radius=11, fill=rgb(AEV), outline=rgb('#0E0D3A'), width=4)
        d.text((x+67,y+46), ch, font=ARCH(58), fill=rgb(AEL), anchor='mm')
        d.text((x+67,y+90), cap, font=ARCH(15), fill=rgb(AEL), anchor='mm')
    im=marker_ellipse(im,(104,616,616,768),turns=1.3,start=-140)
    save(finish(im.convert('RGB'), 0.14), '12a_flatlay.png')

def s12b_base():
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    dist=np.sqrt((xx-360)**2+(yy-640)**2)
    t=np.clip(dist/560.0,0,1)**2.1
    core=np.array(rgb('#E8E60F'),dtype=np.float32); edge=np.array(rgb('#575405'),dtype=np.float32)
    img=core[None,None,:]*(1-t[...,None])+edge[None,None,:]*t[...,None]
    return Image.fromarray(np.clip(img,0,255).astype(np.uint8))

def scene12b():
    im=s12b_base().convert('RGBA'); d=ImageDraw.Draw(im)
    def fit(fn, text, maxw, start):
        sz=start
        while sz>10:
            ff=fn(sz)
            if d.textlength(text, font=ff)<=maxw: return ff
            sz-=2
        return fn(10)
    f1=fit(ARCH,"WHYHEWASMISERABLE",660,70)
    d.text((360+3,636+4),"WHYHEWASMISERABLE",font=f1,fill=rgb(YOUT),anchor='mm',stroke_width=3,stroke_fill=rgb(YOUT))
    d.text((360,636),"WHYHEWASMISERABLE",font=f1,fill=rgb('#EDE9DC'),anchor='mm',stroke_width=3,stroke_fill=rgb(YOUT))
    f2=fit(ARCH,"• COM",660,56)
    d.text((360+3,716+4),"• COM",font=f2,fill=rgb(YOUT),anchor='mm',stroke_width=3,stroke_fill=rgb(YOUT))
    d.text((360,716),"• COM",font=f2,fill=rgb('#EDE9DC'),anchor='mm',stroke_width=3,stroke_fill=rgb(YOUT))
    im=vignette(im.convert('RGB'), strength=0.22, inner=0.66, color=(60,58,4))
    save(weave(halftone(im, amp=0.012), amp=0.008), '12_yellow_endcard.png')

if __name__=='__main__':
    os.makedirs(OUT, exist_ok=True)
    for fn in [scene01, scene02, scene03, scene04, scene05, scene06, scene07, scene08, scene09, scene10, scene11, scene12a, scene12b]:
        try: fn()
        except Exception as e:
            import traceback; print('FAILED', fn.__name__, e); traceback.print_exc()
