from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
# Concept « Mission Control » – écran verrouillé. Coordonnées ÉCRAN (1189x2576) puis projection.
KX,OX,KY,OY=0.8442,-22.04,0.8427,0.53
IW,IH,S=1440,3120,3
BG=(20,20,18); PAPER=(236,229,211); INK=(27,26,23); ORG=(226,72,43); STEEL=(140,143,145); FAINT=(170,163,147)
img=Image.new("RGB",(IW*S,IH*S),BG); d=ImageDraw.Draw(img)
T=lambda x,y:((x-OX)/KX*S,(y-OY)/KY*S)
def R(x0,y0,x1,y1,**k):
    a=T(x0,y0); b=T(x1,y1); d.rectangle([a[0],a[1],b[0],b[1]],**k)
def E(cx,cy,r,**k):
    a=T(cx-r,cy-r); b=T(cx+r,cy+r); d.ellipse([a[0],a[1],b[0],b[1]],**k)
def F(path,size,w=None):
    f=ImageFont.truetype(path,int(size/KY*S))
    if w: f.set_variation_by_axes([w])
    return f
MONO="fonts/IBMPlexMono-Regular.ttf"; MONOB="fonts/IBMPlexMono-Bold.ttf"; OSW="fonts/Oswald%5Bwght%5D.ttf"
def txt(x,y,s,f,fill,anchor="ls"): d.text(T(x,y),s,font=f,fill=fill,anchor=anchor)
# --- feuille de listing (papier à bandes perforées)
X0,X1,Y0,Y1=70,1119,735,2255
R(X0,Y0,X1,Y1,fill=PAPER)
for x in (X0+22,X1-22):
    for y in range(Y0+24,Y1-10,40): E(x,y,8,fill=BG)
for x in (X0+46,X1-46):
    for y in range(Y0,Y1,14): R(x-0.6,y,x+0.6,y+7,fill=FAINT)
CL,CR=X0+78,X1-78
# en-tête
txt(CL,Y0+62,"MISSION ELAPSED TIME",F(OSW,38,600),INK)
txt(CR,Y0+60,"FORM MC-90",F(MONO,19),STEEL,"rs")
R(CL,Y0+80,CR,Y0+84,fill=INK)
txt(CL,Y0+160,"WEEK 1404",F(MONOB,66),INK)
txt(CR,Y0+158,"/ 4680",F(MONO,34),STEEL,"rs")
txt(CL,Y0+200,"T+27Y 00W   ·   30.0 % COMPLETE",F(MONO,20),INK)
R(CL,Y0+222,CR,Y0+224,fill=INK)
# grille : 1 rangée = 1 année
GY0,GY1=Y0+262,Y1-140
YEARS,WEEKS,LIVED=90,52,27*52
p=(GY1-GY0)/(YEARS-1+0.7+8*0.6); b=p*0.7; dg=p*0.6
gw=(WEEKS-1)*p+b; gx0=(CL+CR)/2-gw/2+22
lab=F(MONO,17)
for yr in range(YEARS):
    y=GY0+yr*p+(yr//10)*dg
    if yr%10==0: txt(gx0-18,y+b,f"{yr:02d}",lab,STEEL,"rs")
    for w in range(WEEKS):
        i=yr*WEEKS+w; x=gx0+w*p
        if i<LIVED: R(x,y,x+b,y+b,fill=INK)
        elif i==LIVED: R(x-1,y-1,x+b+1,y+b+1,fill=ORG)
        else:
            a=T(x,y); c=T(x+b,y+b); d.rectangle([a[0],a[1],c[0],c[1]],outline=(150,144,130),width=int(1.0*S))
txt(gx0+gw+18,GY0+(LIVED//WEEKS)*p+(27//10)*dg+b,"< NOW",F(MONOB,17),ORG,"ls")
# pied
R(CL,Y1-112,CR,Y1-110,fill=INK)
txt(CL,Y1-58,"ALL SYSTEMS GO.",F(OSW,40,600),ORG)
txt(CR,Y1-60,"REV.27 · SHEET 01/01",F(MONO,18),STEEL,"rs")
out=img.resize((IW,IH),Image.LANCZOS); out.save("/home/user/More-cowboy-than-you/theme_mission_control/lockscreen.jpg",quality=95,subsampling=0)
# simulation
sc=Image.open('/root/.claude/uploads/38fc33f8-2d18-578b-b857-2786bdd3501d/14bfbe9b-image.jpg').convert('RGB').resize((1189,2576))
proj=out.transform((1189,2576),Image.AFFINE,(1/KX,0,-OX/KX,0,1/KY,-OY/KY),resample=Image.BICUBIC)
g=sc.convert('L'); G=np.asarray(g)
solid=g.point(lambda v:255 if v>150 else 0).filter(ImageFilter.MinFilter(23)).filter(ImageFilter.MaxFilter(27))
M=(np.asarray(solid)>0)&(G>140); M[:110]=True; M[2280:]=True
M[632:700,300:900]|=G[632:700,300:900]>120; M[138:196,570:618]|=G[138:196,570:618]>215
proj.paste(sc,(0,0),Image.fromarray((M*255).astype('uint8'))); proj.save("mc/lock_preview.jpg",quality=90)
