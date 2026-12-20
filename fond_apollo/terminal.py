# Fond Apollo + écran terminal intégré derrière l'horloge et les apps.
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
W,H=1440,3120; F="/tmp/claude-0/s/364684110278/scratchpad/fonts/"
bg=Image.open("original.jpg").convert("RGB").resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2))
bg=Image.eval(bg,lambda v:int(v*0.9))
# --- géométrie (px du fond d'écran, mesurée sur la capture)
BX0,BY0,BX1,BY1=96,690,1236,2444     # boîtier
SX0,SY0,SX1,SY1=128,722,1204,2412    # écran
SS=2
ALPHA=int(255*0.44)  # opacité du verre
def S(*v): return [int(x*SS) for x in v]
# ombre portée du boîtier
sh=Image.new("L",(W,H),0); ImageDraw.Draw(sh).rounded_rectangle([BX0+10,BY0+18,BX1+10,BY1+26],40,fill=190)
sh=sh.filter(ImageFilter.GaussianBlur(28)); bg=Image.composite(Image.new("RGB",(W,H),(0,0,0)),bg,sh)
fm=Image.new('L',(W,H),0); ImageDraw.Draw(fm).rounded_rectangle([SX0,SY0,SX1,SY1],24,fill=255)
bg=Image.composite(bg.filter(ImageFilter.GaussianBlur(6)),bg,fm)
# --- boîtier peint (couleur des consoles), avec biseau
L=Image.new("RGBA",(W*SS,H*SS),(0,0,0,0)); d=ImageDraw.Draw(L)
d.rounded_rectangle(S(BX0,BY0,BX1,BY1),40*SS,fill=(118,128,120,255))
d.rounded_rectangle(S(BX0,BY0,BX1,BY1),40*SS,outline=(160,170,160,255),width=3*SS)
d.rounded_rectangle(S(BX0+6,BY0+6,BX1-6,BY1-6),34*SS,outline=(92,100,94,255),width=2*SS)
# vis aux 4 coins
for x,y in ((BX0+18,BY0+18),(BX1-18,BY0+18),(BX0+18,BY1-18),(BX1-18,BY1-18)):
    d.ellipse(S(x-8,y-8,x+8,y+8),fill=(88,95,90,255),outline=(170,178,170,255),width=2*SS)
    d.line(S(x-5,y+3,x+5,y-3),fill=(55,60,57,255),width=2*SS)
# écran : verre sombre
d.rounded_rectangle(S(SX0-4,SY0-4,SX1+4,SY1+4),28*SS,fill=(0,0,0,0),outline=(40,44,41,255),width=5*SS)
d.rounded_rectangle(S(SX0,SY0,SX1,SY1),24*SS,fill=(0,0,0,0))
d.rounded_rectangle(S(SX0,SY0,SX1,SY1),24*SS,fill=(6,9,8,ALPHA))
L=L.resize((W,H),Image.LANCZOS)
# texture du verre : lignes de balayage + trame de points ambre très discrète + lueur interne
scr=np.zeros((H,W,4),np.float32)
yy,xx=np.mgrid[0:H,0:W]
inside=(xx>=SX0)&(xx<=SX1)&(yy>=SY0)&(yy<=SY1)
scan=((yy%4)==0)&inside
scr[scan]=[0,0,0,0.35]
dots=((yy%24)==12)&((xx%24)==12)&inside
scr[dots]=[255,150,50,0.10]
sc=Image.fromarray((scr*[1,1,1,255]).astype(np.uint8),"RGBA")
L=Image.alpha_composite(L,sc)
# lueur phosphore ambre au centre de l'écran (très douce)
g=Image.new("L",(W,H),0); ImageDraw.Draw(g).rounded_rectangle([SX0+120,SY0+200,SX1-200,SY1-200],80,fill=16)
g=g.filter(ImageFilter.GaussianBlur(160)); glow=Image.new("RGBA",(W,H),(255,140,40,0)); glow.putalpha(g)
m=Image.new("L",(W,H),0); ImageDraw.Draw(m).rounded_rectangle([SX0,SY0,SX1,SY1],24,fill=255)
glow.putalpha(ImageChops.multiply(g,m)); L=Image.alpha_composite(L,glow)
# vignette du tube (bords plus sombres)
v=Image.new("L",(W,H),0); ImageDraw.Draw(v).rounded_rectangle([SX0,SY0,SX1,SY1],24,fill=110)
ImageDraw.Draw(v).rounded_rectangle([SX0+40,SY0+40,SX1-40,SY1-40],40,fill=0)
v=ImageChops.multiply(v.filter(ImageFilter.GaussianBlur(30)),m); vi=Image.new("RGBA",(W,H),(0,0,0,0)); vi.putalpha(v)
L=Image.alpha_composite(L,vi)
# reflet du verre en haut à gauche
r=Image.new("L",(W,H),0); ImageDraw.Draw(r).polygon([(SX0,SY0),(SX0+620,SY0),(SX0,SY0+520)],fill=16)
r=ImageChops.multiply(r.filter(ImageFilter.GaussianBlur(60)),m); re=Image.new("RGBA",(W,H),(255,255,255,0)); re.putalpha(r)
L=Image.alpha_composite(L,re)
# --- textes de l'interface (ambre, discrets, hors des zones de l'horloge et des libellés)
d=ImageDraw.Draw(L); AMB=(255,170,80); DIM=(255,150,60,95); TXT=(255,170,80,150)
f=ImageFont.truetype(F+"IBMPlexMono-Medium.ttf",24); fs=ImageFont.truetype(F+"IBMPlexMono-Regular.ttf",20)
d.text((SX0+40,SY0+26),"MCC-H  //  FLIGHT CONSOLE 07",font=f,fill=TXT)
d.text((SX1-40,SY0+26),"[ NOMINAL ]",font=f,fill=TXT,anchor="ra")
d.line([SX0+40,SY0+66,SX1-40,SY0+66],fill=DIM,width=2)
# séparateur entre l'horloge et les apps
yS=1128
for x in range(SX0+40,SX1-40,18): d.line([x,yS,x+9,yS],fill=DIM,width=2)
d.text((SX1-40,yS-30),"SYS / APPS",font=fs,fill=DIM,anchor="ra")
# colonne de télémétrie à droite des libellés (zone libre)
tel=["GUIDO  01","FIDO   02","RETRO  03","EECOM  04","CAPCOM 05","SURGEON 06"]
for i,t in enumerate(tel):
    y=1205+i*192
    d.text((SX1-40,y),t,font=fs,fill=DIM,anchor="ra")
    for k in range(6): d.rectangle([SX1-40-6*20+k*20,y+34,SX1-40-6*20+k*20+12,y+40],fill=(255,150,60,40+ (25 if (k+i)%3 else 70)))
# pied de l'écran
d.line([SX0+40,SY1-66,SX1-40,SY1-66],fill=DIM,width=2)
d.text((SX0+40,SY1-54),"> AWAIT INPUT _",font=f,fill=TXT)
d.text((SX1-40,SY1-54),"BUS A  28.4V",font=f,fill=TXT,anchor="ra")
# plaque gravée sous l'écran
out=Image.alpha_composite(bg.convert("RGBA"),L).convert("RGB")
# légère ombre derrière l'index A-Z à droite
a=np.asarray(out).astype(np.float32)
x=np.linspace(0,1,W)[None,:]; y=np.linspace(0,1,H)[:,None]
def ss(e0,e1,v): t=np.clip((v-e0)/(e1-e0),0,1); return t*t*(3-2*t)
rm=(ss(0.34,0.39,y)*(1-ss(0.88,0.93,y))*ss(0.86,0.97,x))[...,None]
a*=1-0.55*rm
Image.fromarray(a.clip(0,255).astype(np.uint8)).save("fond_apollo_terminal.jpg",quality=95)
