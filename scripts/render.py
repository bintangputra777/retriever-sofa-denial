#!/usr/bin/env python3
"""Golden retriever in exploded sofa fluff, denying everything. Editorial cartoon."""
import math, os, random
from PIL import Image, ImageDraw, ImageFont
S=2; W=1024*S
img=Image.new('RGB',(W,W),(250,236,205)); d=ImageDraw.Draw(img,'RGBA')
def sc(v): return int(v*S)
def box(x,y,x2,y2): return [sc(x),sc(y),sc(x2),sc(y2)]
def ell(x,y,x2,y2,**k): d.ellipse(box(x,y,x2,y2),**k)
def rrect(x,y,x2,y2,r,**k): d.rounded_rectangle(box(x,y,x2,y2),radius=sc(r),**k)
def line(pts,**k):
    if 'width' in k: k['width']=sc(k['width'])
    d.line([(sc(x),sc(y)) for x,y in pts],**k)
def poly(pts,**k): d.polygon([(sc(x),sc(y)) for x,y in pts],**k)
def arc(x,y,x2,y2,a,b,**k):
    if 'width' in k: k['width']=sc(k['width'])
    d.arc(box(x,y,x2,y2),a,b,**k)
def font(sz): return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',sc(sz))
def text(x,y,s,sz,fill,anchor='mm'): d.text((sc(x),sc(y)),s,font=font(sz),fill=fill,anchor=anchor)
random.seed(23)

# living-room wall warm cream, floor
for y in range(1024):
    t=y/1024
    d.line([(0,sc(y)),(W,sc(y))],fill=(int(252-20*t),int(238-35*t),int(208-45*t)) if y<790 else (176,116,72))
for x in range(-100,1150,180): line([(x,1024),(x+180,790)],fill=(140,88,52,150),width=5)
# framed picture tilted (collateral damage)
for (x,y,w,h,tilt) in [(90,80,250,190,-6),(720,70,230,175,7)]:
    poly([(x,y+tilt),(x+w,y-tilt),(x+w,y+h+tilt),(x,y+h-tilt)],fill=(255,250,238),outline=(120,80,50))
    ell(x+55,y+35,x+125,y+105,fill=(245,190,90))
    poly([(x+25,y+h-35),(x+w//2,y+70),(x+w-25,y+h-35)],fill=(110,170,140))
# wall clock
ell(445,55,580,190,fill=(255,250,238),outline=(120,80,50),width=sc(9))
line([(512,122),(512,82)],fill=(70,50,40),width=8); line([(512,122),(548,140)],fill=(70,50,40),width=8)
ell(502,112,522,132,fill=(70,50,40))
# rug
ell(60,800,965,1010,fill=(196,84,74)); ell(120,825,905,985,fill=(222,120,95)); ell(200,850,825,960,fill=(240,170,130))

# SOFA teal, huge, frame-filling
# back
rrect(70,330,955,720,70,fill=(38,128,132),outline=(24,92,98),width=sc(9))
# back cushions (left intact, right slumped)
rrect(105,365,455,640,48,fill=(52,150,152),outline=(24,92,98),width=sc(6))
poly([(575,380),(915,365),(930,635),(600,650)],fill=(52,150,152),outline=(24,92,98))
# button tufts
for x in [180,280,380,680,790,880]:
    for y in [450,550]: ell(x-9,y-9,x+9,y+9,fill=(24,92,98))
# arms
rrect(45,520,215,835,65,fill=(38,128,132),outline=(24,92,98),width=sc(9))
rrect(810,520,980,835,65,fill=(38,128,132),outline=(24,92,98),width=sc(9))
ell(60,500,205,590,fill=(64,168,168)); ell(825,500,970,590,fill=(64,168,168))
# seat base
rrect(180,650,850,845,40,fill=(44,140,144),outline=(24,92,98),width=sc(8))
# EXPLODED center cushion: torn shell left+right of dog, burst seam, springs
poly([(215,640),(430,615),(455,760),(250,800),(205,720)],fill=(90,190,188),outline=(24,92,98))
poly([(610,615),(825,640),(835,800),(590,765)],fill=(90,190,188),outline=(24,92,98))
# jagged torn edges (dark inner)
for pts in [[(430,615),(470,665),(440,700),(475,745),(455,760)],[(610,615),(575,665),(605,705),(570,745),(590,765)]]:
    line(pts,fill=(18,70,76),width=10)
# springs popping out
for cx,cy in [(300,660),(745,655),(390,745),(665,750)]:
    pts=[(cx-38+i*13,cy+((i%2)*26-13)) for i in range(7)]
    line(pts,fill=(90,100,115),width=7)
# fabric scraps flying
for x,y,a,c in [(215,430,20,(64,168,168)),(815,410,-25,(64,168,168)),(150,600,40,(52,150,152)),(880,590,-40,(52,150,152))]:
    poly([(x,y),(x+70,y+a),(x+45,y+55),(x-15,y+38)],fill=c,outline=(24,92,98))

# FLUFF explosion: big white cloud drifts behind/around dog
def fluff(cx,cy,r,alpha=255):
    for dx,dy,rr in [(-.7,.15,.55),(-.35,-.3,.65),(0,-.45,.75),(.4,-.3,.65),(.72,.12,.55),(0,.18,.8),(-.45,.35,.55),(.45,.35,.55)]:
        ell(cx+dx*r-rr*r,cy+dy*r-rr*r*.78,cx+dx*r+rr*r,cy+dy*r+rr*r*.78,fill=(255,255,255,alpha))
    arc(cx-r*.55,cy-r*.5,cx+r*.1,cy+r*.15,180,320,fill=(225,232,240,alpha),width=max(3,int(r*.07)))
fluff(250,620,105); fluff(780,610,112)
fluff(195,775,82); fluff(845,770,86)
# airborne fluff bits
for _ in range(60):
    x=random.gauss(512,300); y=random.gauss(480,210); r=random.uniform(7,26)
    if 40<x<985 and 180<y<820: fluff(x,y,r,235)

# DOG sitting proudly center, chin up, side-eye denial
gold=(232,168,84); gold2=(246,196,118); cream=(255,240,214); dark=(96,60,34)
# tail wagging out right with fluff stuck
arc(640,700,860,880,300,90,fill=gold,width=52)
arc(640,700,860,880,300,90,fill=gold2,width=30)
fluff(820,735,42)
# haunches / body sitting
ell(355,520,675,855,fill=gold,outline=dark,width=sc(7))
ell(420,600,615,850,fill=cream)
# chest fluff zigzag
for i in range(5):
    poly([(455+i*28,610),(483+i*28,610),(469+i*28,655)],fill=cream)
# front legs straight, paws planted in fluff (proud statue pose)
for x in [430,545]:
    rrect(x,690,x+62,845,26,fill=gold,outline=dark,width=sc(6))
    ell(x-14,828,x+78,878,fill=gold2,outline=dark,width=sc(6))
    for dx in [18,42]: line([(x+dx,842),(x+dx,866)],fill=dark,width=5)
# side paws
ell(330,800,450,868,fill=gold2,outline=dark,width=sc(6))
ell(590,800,710,868,fill=gold2,outline=dark,width=sc(6))
# collar red + tag
arc(405,500,630,640,15,165,fill=(214,64,58),width=30)
ell(492,600,542,655,fill=(255,205,80),outline=(190,145,40),width=sc(5))
text(517,628,'?',30,(150,105,25))
# head big, chin raised
ell(340,215,695,565,fill=gold,outline=dark,width=sc(8))
# ears long floppy, one flipped inside-out (guilty tell)
ell(262,285,405,555,fill=(198,128,58),outline=dark,width=sc(7))
ell(625,285,765,550,fill=(198,128,58),outline=dark,width=sc(7))
ell(662,320,740,500,fill=(255,205,190))  # flipped ear pink inner
for x in [320,350]:
    arc(x-25,360,x+35,520,90,250,fill=(160,98,44),width=7)
# muzzle cream, nose up
ell(425,395,615,545,fill=cream)
ell(472,382,565,452,fill=(58,42,42)); ell(490,392,525,418,fill=(255,255,255,200))
# smug closed-ish mouth, slight smirk to one side
arc(455,450,575,530,20,150,fill=dark,width=8)
line([(560,492),(592,478)],fill=dark,width=8)
# small chin fluff tuft, clear of the smirk
fluff(455,540,30)
# eyes: side-eye glancing left away from mess, half-lidded calm
for cx in [445,590]:
    ell(cx-46,300,cx+46,378,fill=(255,255,255),outline=dark,width=sc(5))
    ell(cx-42,316,cx+2,372,fill=(52,36,28))  # pupils hard left
    ell(cx-34,322,cx-18,340,fill=(255,255,255))
    # heavy calm lids
    ell(cx-48,292,cx+48,345,fill=gold)
    arc(cx-46,300,cx+46,378,180,360,fill=dark,width=7)
    line([(cx-44,338),(cx+44,338)],fill=dark,width=7)
# raised innocent brows
arc(398,268,492,318,205,335,fill=dark,width=10)
arc(543,268,637,318,205,335,fill=dark,width=10)
# forehead wrinkle of innocence
arc(470,255,565,300,200,340,fill=(198,128,58),width=7)
# fluff wig on head + fluff beard chunk
fluff(455,225,72); fluff(575,215,60); fluff(380,470,40)
# cheeks
ell(375,430,445,482,fill=(255,170,150,150)); ell(595,430,665,482,fill=(255,170,150,150))

# foreground fluff drifts around (not burying) the paws
fluff(255,900,92); fluff(775,905,95); fluff(512,945,105)
for _ in range(26):
    x=random.uniform(60,965); y=random.uniform(855,975); r=random.uniform(8,26); fluff(x,y,r,240)
# speech bubble: the denial
ell(690,150,985,300,fill=(255,255,255),outline=(70,50,40),width=sc(7))
poly([(745,285),(700,360),(800,292)],fill=(255,255,255),outline=(70,50,40))
ell(690,150,985,300,fill=(255,255,255))
text(838,205,'IT WAS',44,(70,50,40)); text(838,255,'LIKE THAT.',44,(214,64,58))
# paw prints in fluff leading away
for x,y in [(250,930),(360,955),(700,950),(815,925)]:
    ell(x-16,y-12,x+16,y+14,fill=(225,232,240))
    for dx in [-22,0,22]: ell(x+dx-8,y-30,x+dx+8,y-14,fill=(225,232,240))

img=img.resize((1024,1024),Image.LANCZOS)
os.makedirs(os.path.join(os.path.dirname(__file__),'..','assets'),exist_ok=True)
out=os.path.join(os.path.dirname(__file__),'..','assets','entry.png')
img.save(out,optimize=True); print(out,img.size,os.path.getsize(out))
