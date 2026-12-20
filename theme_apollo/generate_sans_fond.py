from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import numpy as np, random, math, importlib.util
spec=importlib.util.spec_from_file_location("ab","apollo_board.py")
# on réutilise seulement les fonctions de pictogrammes
src=open("apollo_board.py").read(); src=src[:src.index("# ---------- A.")]
ns={}; exec(src,ns)
S=4; N=192*S; W=lambda v:int(v*S); C=N/2
GLY=ns["GLY"]
def mask(i,k=1.15,lw=8):
    m=Image.new("L",(N,N),0); d=ImageDraw.Draw(m); GLY[i](d,C,C,W(k),255,W(lw)); return m
def colorize(m,col):
    im=Image.new("RGBA",(N,N),col+(0,)); im.putalpha(m); return im
def glow(m,col,r,strength=1.0):
    b=m.filter(ImageFilter.GaussianBlur(W(r))).point(lambda v:min(255,int(v*strength)))
    return colorize(b,col)
def comp(*layers):
    out=Image.new("RGBA",(N,N),(0,0,0,0))
    for l in layers: out=Image.alpha_composite(out,l)
    return out
def mul(m,a): return ImageChops.multiply(m,a)
# 1. Phosphore ambre (vieux moniteur)
def s1(i):
    m=mask(i); AMB=(255,168,58)
    sl=Image.new("L",(N,N),255); d=ImageDraw.Draw(sl)
    for y in range(0,N,W(3)): d.line([0,y,N,y],fill=120,width=W(1))
    core=mul(m,sl)
    return comp(glow(m,(255,120,20),14,0.9),glow(m,AMB,5,1.2),colorize(core,(255,214,150)))
# 2. Tube néon
def s2(i):
    m=mask(i,1.1,7)
    edge=ImageChops.subtract(m.filter(ImageFilter.MaxFilter(W(3)//2*2+1)),m.filter(ImageFilter.MinFilter(W(3)//2*2+1)))
    tube=edge.filter(ImageFilter.MaxFilter(5))
    return comp(glow(tube,(255,40,120),18,1.6),glow(tube,(255,60,140),6,1.6),colorize(tube,(255,200,225)))
# 3. Chrome
def s3(i):
    m=mask(i,1.15,10)
    g=np.zeros((N,N,3)); y=np.linspace(0,1,N)[:,None]
    band=0.55+0.45*np.cos((y-0.45)*9)
    base=np.clip(band*np.array([235,238,242])+(1-band)*np.array([70,74,82]),0,255)
    g[:]=base
    em=np.asarray(m.filter(ImageFilter.EMBOSS)).astype(float)[:,:,None]-128
    g=np.clip(g+em*0.9,0,255).astype('uint8')
    im=Image.fromarray(g).convert("RGBA"); im.putalpha(m)
    sh=colorize(m.filter(ImageFilter.GaussianBlur(W(4))),(0,0,0))
    return comp(sh,im)
# 4. Oscilloscope vectoriel vert
def s4(i):
    m=mask(i,1.15,6)
    edge=ImageChops.subtract(m,m.filter(ImageFilter.MinFilter(W(1)//2*2+3)))
    G=(110,255,150)
    d=ImageDraw.Draw(edge)
    for (x,y) in [(C-W(70),C-W(70)),(C+W(70),C+W(70))]:
        d.line([x-W(6),y,x+W(6),y],fill=200,width=W(1)); d.line([x,y-W(6),x,y+W(6)],fill=200,width=W(1))
    return comp(glow(edge,(40,200,90),10,2.2),glow(edge,G,3,1.6),colorize(edge,(220,255,225)))
# 5. Matrice de points LED
def s5(i):
    m=np.asarray(mask(i,1.15,9).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(W(2))))
    dots=Image.new("L",(N,N),0); d=ImageDraw.Draw(dots); step=W(5)
    for y in range(step//2,N,step):
        for x in range(step//2,N,step):
            if m[y,x]>100: r=W(1.8); d.ellipse([x-r,y-r,x+r,y+r],fill=255)
    return comp(glow(dots,(255,140,40),8,1.3),colorize(dots,(255,226,180)))
# 6. Impression décalée (sérigraphie)
def s6(i):
    m=mask(i,1.15,9)
    r=ImageChops.offset(m,-W(5),W(3)); c=ImageChops.offset(m,W(5),-W(3))
    return comp(colorize(c,(40,190,200)),colorize(r,(235,64,52)),colorize(m,(242,232,212)))
# 7. Pochoir industriel
def s7(i):
    m=mask(i,1.15,11); d=ImageDraw.Draw(m)
    for y in range(int(C-W(60)),int(C+W(70)),W(26)): d.rectangle([0,y,N,y+W(4)],fill=0)
    random.seed(i); arr=np.asarray(m).copy()
    noise=(np.random.default_rng(i).random(arr.shape)<0.06)
    arr[noise]=0; m=Image.fromarray(arr).filter(ImageFilter.MedianFilter(3))
    return colorize(m,(236,226,204))
# 8. Soleil couchant rétro-futur (dégradé + lignes)
def s8(i):
    m=mask(i,1.15,10)
    bb=m.getbbox(); y=np.clip((np.arange(N)[:,None,None]-bb[1])/(bb[3]-bb[1]),0,1)
    top=np.array([255,206,84]); mid=np.array([255,96,72]); bot=np.array([200,40,140])
    g=np.where(y<0.5,top+(mid-top)*(y/0.5),mid+(bot-mid)*((y-0.5)/0.5))
    g=np.broadcast_to(g,(N,N,3)).astype('uint8')
    cut=Image.new("L",(N,N),255); d=ImageDraw.Draw(cut)
    for k,yy in enumerate(range(int((bb[1]+bb[3])/2),N,W(11))): d.rectangle([0,yy,N,yy+W(2+k)],fill=0)
    mm=mul(m,cut); im=Image.fromarray(np.ascontiguousarray(g)).convert("RGBA"); im.putalpha(mm)
    return comp(glow(mm,(255,80,90),12,0.8),im)
STY=[("1","PHOSPHORE AMBRE","vieux moniteur, lignes de balayage",s1),
     ("2","TUBE NÉON","enseigne rose dans la pluie",s2),
     ("3","CHROME","métal poli de capsule spatiale",s3),
     ("4","OSCILLOSCOPE","trait vectoriel vert, mire",s4),
     ("5","POINTS LED","matrice de voyants ambre",s5),
     ("6","SÉRIGRAPHIE","couleurs décalées, affiche rétro",s6),
     ("7","POCHOIR","marquage de caisse industrielle",s7),
     ("8","COUCHER DE SOLEIL","dégradé rétro-futur à lignes",s8)]
OSW="fonts/Oswald%5Bwght%5D.ttf"; MONOR="fonts/IBMPlexMono-Regular.ttf"
def F(p,sz,w=None):
    f=ImageFont.truetype(p,sz)
    if w: f.set_variation_by_axes([w])
    return f
ROW=290; WID=1080
board=Image.new("RGB",(WID,ROW*len(STY)+120),(10,10,12)); bd=ImageDraw.Draw(board)
# léger dégradé pour évoquer un fond d'écran
for y in range(board.height): bd.line([0,y,WID,y],fill=(10+int(8*math.sin(y/300)),10,14))
bd.text((WID/2,62),"BLADE RUNNER × APOLLO — PICTOGRAMMES SEULS",font=F(OSW,40,600),fill=(240,236,226),anchor="mm")
import os; out="/home/user/More-cowboy-than-you/theme_apollo/sans_fond"; os.makedirs(out,exist_ok=True)
names=['telephone','appareil_photo','musique','messages']
for r,(k,t,sub,fn) in enumerate(STY):
    y=120+r*ROW
    bd.line([40,y+4,WID-40,y+4],fill=(40,40,44))
    bd.text((40,y+38),f"{k}  {t}",font=F(OSW,32,600),fill=(240,236,226),anchor="lm")
    bd.text((WID-40,y+38),sub,font=F(MONOR,19),fill=(150,146,140),anchor="rm")
    for i in range(4):
        ic=fn(i); small=ic.resize((192,192),Image.LANCZOS)
        small.save(f"{out}/{k}_{names[i]}.png")
        board.paste(small,(84+i*240,y+76),small)
board.save("/home/user/More-cowboy-than-you/theme_apollo/planche_sans_fond.png"); print("ok")
