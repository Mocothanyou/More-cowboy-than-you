from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, random
S=4; N=192*S; W=lambda v:int(v*S); C=N/2
OSW="fonts/Oswald%5Bwght%5D.ttf"; MONO="fonts/IBMPlexMono-Bold.ttf"; MONOR="fonts/IBMPlexMono-Regular.ttf"
def F(p,sz,w=None):
    f=ImageFont.truetype(p,W(sz))
    if w: f.set_variation_by_axes([w])
    return f
def new(): im=Image.new("RGBA",(N,N),(0,0,0,0)); return im,ImageDraw.Draw(im)
# ---------- pictogrammes génériques (boîte ~100 unités, k = px par unité) ----------
def g_phone(d,cx,cy,k,col,lw):
    r=52*k; ax,ay=cx+22*k,cy-30*k
    d.arc([ax-r,ay-r,ax+r,ay+r],92,178,fill=col,width=int(lw*1.6))
    d.rounded_rectangle([cx-40*k,cy-44*k,cx-14*k,cy-18*k],radius=7*k,fill=col)
    d.rounded_rectangle([cx+8*k,cy+8*k,cx+34*k,cy+34*k],radius=7*k,fill=col)
def g_cam(d,cx,cy,k,col,lw):
    d.rounded_rectangle([cx-42*k,cy-22*k,cx+42*k,cy+32*k],radius=8*k,outline=col,width=lw)
    d.line([cx-18*k,cy-22*k,cx-12*k,cy-34*k,cx+12*k,cy-34*k,cx+18*k,cy-22*k],fill=col,width=lw)
    d.ellipse([cx-17*k,cy-12*k,cx+17*k,cy+22*k],outline=col,width=lw)
def g_music(d,cx,cy,k,col,lw):
    for x in (-22,22):
        d.ellipse([cx+(x-14)*k,cy+18*k,cx+(x+2)*k,cy+32*k],fill=col)
        d.rectangle([cx+(x-1)*k,cy-30*k,cx+(x+2)*k,cy+26*k],fill=col)
    d.polygon([(cx-23*k,cy-30*k),(cx+24*k,cy-38*k),(cx+24*k,cy-28*k),(cx-23*k,cy-20*k)],fill=col)
def g_chat(d,cx,cy,k,col,lw):
    d.rounded_rectangle([cx-40*k,cy-32*k,cx+40*k,cy+18*k],radius=10*k,outline=col,width=lw)
    d.line([cx-22*k,cy+18*k,cx-28*k,cy+36*k,cx-4*k,cy+18*k],fill=col,width=lw)
    for x in (-18,0,18): d.ellipse([cx+(x-5)*k,cy-12*k,cx+(x+5)*k,cy-2*k],fill=col)
GLY=[g_phone,g_cam,g_music,g_chat]
LAB=["TEL","CAM","AUDIO","COMM"]; NUM=["01","02","03","04"]
# ---------- A. Patch de mission brodé ----------
def A(i):
    im,d=new(); NAVY=(20,34,84); RED=(196,40,40); GOLD=(232,184,72); WH=(245,240,228)
    d.ellipse([W(4),W(4),N-W(4),N-W(4)],fill=RED)
    d.ellipse([W(22),W(22),N-W(22),N-W(22)],fill=NAVY)
    for a in range(0,360,5):  # points de broderie
        t=math.radians(a); r=N/2-W(13)
        d.line([C+r*math.cos(t),C+r*math.sin(t),C+r*math.cos(t+0.05),C+r*math.sin(t+0.05)],fill=GOLD,width=W(3))
    d.ellipse([W(4),W(4),N-W(4),N-W(4)],outline=(110,20,20),width=W(3))
    for (x,y,r) in [(C-W(48),C-W(42),5),(C+W(52),C-W(30),4),(C+W(40),C+W(52),3)]:
        star(d,x,y,W(r),GOLD)
    GLY[i](d,C,C,W(0.85),WH,W(7))
    return im
def star(d,x,y,r,col):
    pts=[]
    for k in range(10):
        a=math.radians(-90+k*36); rr=r if k%2==0 else r*0.45
        pts.append((x+rr*math.cos(a),y+rr*math.sin(a)))
    d.polygon(pts,fill=col)
# ---------- B. Voyant d'alarme du cockpit (annunciator) ----------
def B(i):
    im,d=new(); 
    d.rounded_rectangle([W(8),W(8),N-W(8),N-W(8)],radius=W(18),fill=(28,28,30))
    d.rounded_rectangle([W(8),W(8),N-W(8),N-W(8)],radius=W(18),outline=(70,70,72),width=W(3))
    lit=Image.new("RGBA",(N,N),(0,0,0,0)); ld=ImageDraw.Draw(lit)
    cols=[(255,196,72),(255,255,240),(255,196,72),(120,255,170)]
    col=cols[i]
    for k in range(30):
        t=k/30; c=tuple(int(col[j]*(0.55+0.45*(1-abs(t-0.4)))) for j in range(3))+(255,)
        ld.rectangle([W(30),W(40)+k*W(112)/30,N-W(30),W(40)+(k+1)*W(112)/30],fill=c)
    im=Image.alpha_composite(im,lit.filter(ImageFilter.GaussianBlur(W(10))));im=Image.alpha_composite(im,lit); d=ImageDraw.Draw(im)
    d.rectangle([W(30),W(40),N-W(30),W(152)],outline=(15,15,15),width=W(3))
    d.text((C,W(96)),LAB[i],font=F(OSW,44,700),fill=(40,22,10),anchor="mm")
    for (x,y) in [(W(20),W(20)),(N-W(20),W(20)),(W(20),N-W(20)),(N-W(20),N-W(20))]:
        d.ellipse([x-W(5),y-W(5),x+W(5),y+W(5)],fill=(90,90,92)); d.line([x-W(3),y,x+W(3),y],fill=(40,40,40),width=W(2))
    d.text((C,W(170)),"MASTER",font=F(MONOR,11),fill=(120,120,120),anchor="mm")
    return im
# ---------- C. Plaque de panneau gravée ----------
def C_(i):
    im,d=new(); PL=(118,122,124)
    d.rounded_rectangle([W(6),W(6),N-W(6),N-W(6)],radius=W(10),fill=PL)
    random.seed(i)
    for y in range(W(6),N-W(6),W(2)):   # brossé
        v=random.randint(-8,8); d.line([W(8),y,N-W(8),y],fill=(PL[0]+v,PL[1]+v,PL[2]+v))
    d.rounded_rectangle([W(6),W(6),N-W(6),N-W(6)],radius=W(10),outline=(70,72,74),width=W(3))
    for (x,y) in [(W(22),W(22)),(N-W(22),W(22)),(W(22),N-W(22)),(N-W(22),N-W(22))]:
        d.ellipse([x-W(7),y-W(7),x+W(7),y+W(7)],fill=(160,162,164),outline=(60,60,60),width=W(2))
        d.line([x-W(5),y+W(3),x+W(5),y-W(3)],fill=(60,60,60),width=W(2))
    d.text((C,W(36)),LAB[i],font=F(OSW,20,600),fill=(250,250,245),anchor="mm")
    GLY[i](d,C,C+W(8),W(0.78),(250,250,245),W(6))
    d.line([W(40),N-W(30),N-W(40),N-W(30)],fill=(250,250,245),width=W(2))
    return im
# ---------- D. Ordinateur de bord : afficheur 7 segments vert ----------
SEG={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc'}
def seven(d,x,y,w,h,ch,on,off):
    t=w*0.18; L={'a':(x+t,y,x+w-t,y+t),'g':(x+t,y+h/2-t/2,x+w-t,y+h/2+t/2),'d':(x+t,y+h-t,x+w-t,y+h),
       'f':(x,y+t,x+t,y+h/2-t/2),'b':(x+w-t,y+t,x+w,y+h/2-t/2),'e':(x,y+h/2+t/2,x+t,y+h-t),'c':(x+w-t,y+h/2+t/2,x+w,y+h-t)}
    for s,r in L.items(): d.rectangle(r,fill=on if s in SEG[ch] else off)
def D(i):
    im,d=new()
    d.rounded_rectangle([W(6),W(6),N-W(6),N-W(6)],radius=W(12),fill=(52,54,52))
    d.rectangle([W(24),W(24),N-W(24),N-W(24)],fill=(14,18,14))
    g=Image.new("RGBA",(N,N),(0,0,0,0)); gd=ImageDraw.Draw(g)
    ON=(120,255,140,255); OFF=(26,40,28,255)
    gd.text((W(38),W(44)),"PROG",font=F(MONO,14),fill=ON,anchor="lm")
    for j,ch in enumerate(NUM[i]): seven(gd,W(44)+j*W(56),W(66),W(44),W(84),ch,ON,OFF)
    d.rectangle([W(36),W(160),N-W(36),W(163)],fill=(60,90,60))
    im=Image.alpha_composite(im,g.filter(ImageFilter.GaussianBlur(W(5)))); im=Image.alpha_composite(im,g)
    ImageDraw.Draw(im).text((C,W(174)),LAB[i],font=F(MONOR,12),fill=(150,160,150),anchor="mm")
    return im
# ---------- E. Plan technique (blueprint) ----------
def E(i):
    im,d=new(); BLU=(22,64,130); LN=(120,160,215)
    d.rounded_rectangle([W(6),W(6),N-W(6),N-W(6)],radius=W(16),fill=BLU)
    for v in range(W(6),N,W(16)): d.line([v,W(6),v,N-W(6)],fill=(40,84,150),width=W(1)); d.line([W(6),v,N-W(6),v],fill=(40,84,150),width=W(1))
    WH=(236,244,255)
    GLY[i](d,C,C-W(4),W(0.72),WH,W(4))
    d.line([W(42),N-W(34),N-W(42),N-W(34)],fill=LN,width=W(2))
    for x in (W(42),N-W(42)): d.line([x,N-W(40),x,N-W(28)],fill=LN,width=W(2))
    d.text((C,N-W(46)),f"FIG.{NUM[i]}",font=F(MONOR,12),fill=WH,anchor="mm")
    d.rounded_rectangle([W(6),W(6),N-W(6),N-W(6)],radius=W(16),outline=WH,width=W(2))
    return im
# ---------- F. Graphisme années 70 à bandes ----------
def F_(i):
    im,d=new(); cols=[(214,64,46),(232,140,40),(226,182,52),(36,120,120)]
    d.rounded_rectangle([W(6),W(6),N-W(6),N-W(6)],radius=W(40),fill=cols[i])
    m=Image.new("L",(N,N),0); ImageDraw.Draw(m).rounded_rectangle([W(6),W(6),N-W(6),N-W(6)],radius=W(40),fill=255)
    st=Image.new("RGBA",(N,N),(0,0,0,0)); sd=ImageDraw.Draw(st)
    for k,c in enumerate([(250,240,220),(30,26,24),(250,240,220)]):
        o=W(176)+k*W(13); sd.polygon([(0,o),(N,o-W(60)),(N,o-W(60)+W(8)),(0,o+W(8))],fill=c)
    im.paste(st,(0,0),Image.composite(st.split()[3],Image.new("L",(N,N),0),m))
    d=ImageDraw.Draw(im); GLY[i](d,C,C-W(22),W(0.66),(250,244,230),W(7))
    return im
# ---------- G. Carte perforée ----------
def G(i):
    im,d=new(); CR=(236,224,190); INK=(120,40,30)
    d.polygon([(W(10),W(36)),(W(36),W(10)),(N-W(10),W(10)),(N-W(10),N-W(10)),(W(10),N-W(10))],fill=CR)
    random.seed(10+i)
    for col in range(9):
        for row in range(10):
            x=W(26)+col*W(17); y=W(30)+row*W(15)
            if random.random()<0.22: d.rectangle([x,y,x+W(6),y+W(10)],fill=(30,30,30))
            else: d.text((x+W(3),y+W(5)),str(row%10),font=F(MONOR,8),fill=(190,170,130),anchor="mm")
    d.rectangle([W(44),W(50),N-W(44),N-W(50)],fill=CR)
    GLY[i](d,C,C,W(0.6),INK,W(6))
    return im
# ---------- H. Étiqueteuse en relief ----------
def H(i):
    im,d=new(); tapes=[(200,40,40),(30,30,30),(40,90,170),(40,130,70)]
    d.rounded_rectangle([W(6),W(6),N-W(6),N-W(6)],radius=W(30),fill=(232,226,214))
    GLY[i](d,C,C-W(26),W(0.55),(60,58,54),W(6))
    t=tapes[i]; y0,y1=W(118),W(158)
    d.rectangle([W(20),y0,N-W(20),y1],fill=t)
    d.line([W(20),y0+W(2),N-W(20),y0+W(2)],fill=tuple(min(255,c+50) for c in t),width=W(2))
    f=F(OSW,30,700); txt=LAB[i]; tw=d.textlength(txt,font=f)
    d.text((C+W(1.5),(y0+y1)/2+W(1.5)),txt,font=f,fill=tuple(int(c*0.5) for c in t),anchor="mm")
    d.text((C,(y0+y1)/2),txt,font=f,fill=(250,250,250),anchor="mm")
    return im
STYLES=[("A","PATCH DE MISSION","écusson brodé, étoiles dorées",A,(5,8,20)),
        ("B","VOYANTS DU COCKPIT","alertes lumineuses ambre",B,(12,12,12)),
        ("C","PLAQUES DE PANNEAU","alu brossé, vis, gravure",C_,(30,32,34)),
        ("D","ORDINATEUR DE BORD","afficheur 7 segments vert",D,(10,12,10)),
        ("E","PLAN TECHNIQUE","bleu d'ingénieur, cotes",E,(10,20,40)),
        ("F","ANNÉES 70","aplats et bandes rétro",F_,(24,20,18)),
        ("G","CARTE PERFORÉE","carte IBM, trous de code",G,(24,22,18)),
        ("H","ÉTIQUETEUSE","ruban en relief, lettres blanches",H,(30,28,26))]
ROW=300; WID=1080
board=Image.new("RGB",(WID,ROW*len(STYLES)+120),(14,14,14)); bd=ImageDraw.Draw(board)
bd.text((WID/2,62),"APOLLO — 8 DIRECTIONS",font=ImageFont.truetype(OSW,46).font_variant() if False else F(OSW,11,600),fill=(240,236,226),anchor="mm")
for r,(k,t,sub,fn,bg) in enumerate(STYLES):
    y=120+r*ROW; bd.rectangle([0,y,WID,y+ROW-6],fill=bg)
    bd.text((40,y+38),f"{k}  {t}",font=F(OSW,8,600),fill=(240,236,226),anchor="lm")
    bd.text((WID-40,y+38),sub,font=F(MONOR,5),fill=(160,156,148),anchor="rm")
    for i in range(4):
        ic=fn(i).resize((190,190),Image.LANCZOS)
        board.paste(ic,(80+i*240,y+80),ic)
        fn(i).resize((192,192),Image.LANCZOS).save(f"/home/user/More-cowboy-than-you/theme_apollo/{k}_{['telephone','appareil_photo','musique','messages'][i]}.png")
board.save("/home/user/More-cowboy-than-you/theme_apollo/planche_directions.png")
print("ok")
