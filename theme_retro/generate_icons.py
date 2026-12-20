from PIL import Image, ImageDraw
# Palette 16 couleurs façon années 90
K=(0,0,0,255); W=(255,255,255,255); LG=(192,192,192,255); DG=(128,128,128,255)
NV=(0,0,128,255); BL=(0,0,255,255); TL=(0,128,128,255); CY=(0,255,255,255)
YL=(255,255,0,255); OL=(128,128,0,255); GR=(0,128,0,255); LM=(0,255,0,255)
RD=(255,0,0,255); MR=(128,0,0,255); BG=(236,224,196,255); BGD=(200,184,150,255)
N=32
def canvas(): 
    im=Image.new("RGBA",(N,N),(0,0,0,0)); return im,ImageDraw.Draw(im)
def outline(im):
    px=im.load(); add=[]
    for y in range(N):
        for x in range(N):
            if px[x,y][3]==0 and any(0<=x+dx<N and 0<=y+dy<N and px[x+dx,y+dy][3]>0 and px[x+dx,y+dy]!=K for dx,dy in((1,0),(-1,0),(0,1),(0,-1))):
                add.append((x,y))
    for p in add: px[p]=K
    return im
def bevel(d,x0,y0,x1,y1,face,hi=W,sh=DG):
    d.rectangle([x0,y0,x1,y1],fill=face)
    d.line([x0,y0,x1,y0],fill=hi); d.line([x0,y0,x0,y1],fill=hi)
    d.line([x0,y1,x1,y1],fill=sh); d.line([x1,y0,x1,y1],fill=sh)

def phone():
    im,d=canvas()
    # socle
    d.polygon([(8,12),(23,12),(27,27),(4,27)],fill=BG)
    d.line([(8,12),(4,27)],fill=W)
    d.line([(4,27),(27,27)],fill=BGD); d.line([(23,12),(27,27)],fill=BGD)
    # cadran
    d.ellipse([10,16,21,25],fill=LG,outline=K)
    for (x,y) in [(13,18),(15,17),(17,18),(18,20),(17,22),(15,23),(13,22),(12,20)]: d.point((x,y),fill=K)
    d.rectangle([14,19,16,21],fill=W)
    # combiné
    d.rectangle([5,8,26,11],fill=BG); d.line([(5,8),(26,8)],fill=W); d.line([(5,11),(26,11)],fill=BGD)
    d.rectangle([3,9,8,13],fill=BG); d.rectangle([23,9,28,13],fill=BG)
    d.line([(3,13),(8,13)],fill=BGD); d.line([(23,13),(28,13)],fill=BGD)
    # fil
    for x in range(26,30,1): d.point((x+0,16+(x%2)),fill=K)
    return outline(im)

def camera():
    im,d=canvas()
    bevel(d,3,10,28,26,LG)
    d.rectangle([4,11,27,13],fill=DG); d.line([(4,11),(27,11)],fill=W)
    bevel(d,7,6,13,9,LG)                 # viseur
    d.rectangle([22,7,26,9],fill=YL)     # flash
    d.line([(22,7),(26,7)],fill=W)
    d.ellipse([10,12,22,24],fill=K)      # objectif
    d.ellipse([11,13,21,23],fill=DG)
    d.ellipse([13,15,19,21],fill=NV)
    d.ellipse([14,16,18,20],fill=BL)
    d.point((15,16),fill=W); d.point((14,17),fill=CY)
    d.rectangle([24,15,26,16],fill=RD)   # voyant
    im=outline(im)
    d=ImageDraw.Draw(im); d.point((24,15),fill=(255,160,160,255))
    return im

def cd():
    im,d=canvas()
    B=[1,7,23,29]
    d.ellipse(B,fill=LG)
    d.pieslice(B,200,250,fill=CY); d.pieslice(B,250,290,fill=(255,170,255,255))
    d.pieslice(B,20,60,fill=YL); d.pieslice(B,60,90,fill=(170,255,170,255))
    d.ellipse([3,9,21,27],outline=W)
    d.ellipse([8,14,16,22],fill=W); d.ellipse([10,16,14,20],fill=(0,0,0,0))
    d.ellipse([9,15,15,21],outline=DG)
    # note de musique
    d.rectangle([26,2,27,13],fill=YL); d.rectangle([28,2,30,3],fill=YL); d.rectangle([29,4,30,5],fill=YL)
    d.ellipse([22,11,27,15],fill=YL)
    return outline(im)

def chat():
    im,d=canvas()
    d.rounded_rectangle([3,5,28,21],radius=4,fill=W)
    d.polygon([(8,20),(14,20),(6,27)],fill=W)
    im=outline(im); d=ImageDraw.Draw(im)
    d.line([(5,20),(27,20)],fill=LG); d.line([(27,7),(27,19)],fill=LG)
    for x in (9,15,21): d.rectangle([x,12,x+2,14],fill=GR); d.point((x,12),fill=LM)
    # petit combiné vert en badge
    d.ellipse([20,20,30,30],fill=K); d.ellipse([21,21,29,29],fill=GR); d.ellipse([22,22,26,26],fill=LM)
    d.line([(23,27),(27,23)],fill=W); d.point((23,26),fill=W); d.point((26,23),fill=W)
    return im

def computer():
    im,d=canvas()
    bevel(d,4,3,27,21,BG,W,BGD)          # écran CRT
    d.rectangle([7,6,24,17],fill=K)
    d.rectangle([8,7,23,16],fill=(0,40,0,255))
    d.line([(9,9),(11,11),(9,13)],fill=LM)       # >
    d.rectangle([13,13,16,13],fill=LM)           # _
    d.point((22,8),fill=(80,140,80,255))
    d.rectangle([12,22,19,23],fill=BGD)          # pied
    bevel(d,6,24,25,28,BG,W,BGD)                 # clavier
    for x in range(8,24,2): d.point((x,26),fill=DG)
    d.rectangle([22,18,24,19],fill=LM)
    return outline(im)

icons={"telephone":phone(),"appareil_photo":camera(),"musique":cd(),"messages":chat(),"assistant":computer()}
import os; os.makedirs("w98",exist_ok=True)
SC=6
for n,im in icons.items(): im.resize((N*SC,N*SC),Image.NEAREST).save(f"w98/{n}.png")
# planche d'aperçu sur fond sarcelle façon bureau rétro
labels={"telephone":"Téléphone","appareil_photo":"Photo","musique":"Musique","messages":"Messages","assistant":"Assistant"}
from PIL import ImageFont
f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",22)
sheet=Image.new("RGB",(1080,420),TL[:3]); sd=ImageDraw.Draw(sheet)
for i,(n,im) in enumerate(icons.items()):
    x=40+i*205; big=im.resize((N*SC,N*SC),Image.NEAREST)
    sheet.paste(big,(x,60),big)
    tw=sd.textlength(labels[n],font=f); sd.text((x+96-tw/2,280),labels[n],font=f,fill=(255,255,255))
sheet.save("w98/apercu_dock.png")
