from PIL import Image, ImageDraw, ImageFont
import math
S=4; N=192*S
PAPER=(236,229,211,255); INK=(27,26,23,255); ORG=(226,72,43,255); STEEL=(140,143,145,255); RING=(48,48,46,255); HI=(92,92,88,255)
mono=ImageFont.truetype("fonts/IBMPlexMono-Bold.ttf",int(15*S))
def base(code,accent=False):
    im=Image.new("RGBA",(N,N),(0,0,0,0)); d=ImageDraw.Draw(im); c=N/2
    def circ(r,**k): d.ellipse([c-r,c-r,c+r,c+r],**k)
    circ(92*S,fill=RING)                         # lunette
    circ(92*S,outline=HI,width=int(2*S))
    for k in range(60):                          # graduations
        a=math.radians(k*6); r0=86*S; r1=(80 if k%5==0 else 83)*S
        d.line([c+r0*math.sin(a),c-r0*math.cos(a),c+r1*math.sin(a),c-r1*math.cos(a)],fill=(150,150,145,255),width=int((2 if k%5==0 else 1)*S))
    circ(75*S,fill=PAPER)                        # face crème
    circ(75*S,outline=INK,width=int(2*S))
    # repère en haut
    d.polygon([(c-6*S,c-91*S),(c+6*S,c-91*S),(c,c-80*S)],fill=ORG if accent else PAPER)
    d.text((c,c+52*S),code,font=mono,fill=STEEL,anchor="mm")
    return im,d,c
W=lambda v:int(v*S)
def phone():
    im,d,c=base("TEL-01")
    cx,cy,r=c+24*S,c-30*S,52*S
    d.arc([cx-r,cy-r,cx+r,cy+r],95,175,fill=INK,width=W(14))
    d.rounded_rectangle([c-40*S,c-44*S,c-14*S,c-18*S],radius=W(7),fill=INK)  # écouteur
    d.rounded_rectangle([c+10*S,c+8*S,c+36*S,c+34*S],radius=W(7),fill=INK)   # micro
    return im
def camera():
    im,d,c=base("CAM-02")
    d.rounded_rectangle([c-40*S,c-24*S,c+40*S,c+26*S],radius=W(6),outline=INK,width=W(6))
    d.rectangle([c-16*S,c-34*S,c+6*S,c-24*S],fill=INK)
    d.ellipse([c-18*S,c-16*S,c+18*S,c+20*S],outline=INK,width=W(6))
    d.ellipse([c-6*S,c-4*S,c+6*S,c+8*S],fill=ORG)
    return im
def audio():
    im,d,c=base("AUD-03")
    hs=[10,22,38,26,44,30,16,24,8]
    for i,h in enumerate(hs):
        x=c+(i-4)*9*S
        d.rounded_rectangle([x-3*S,c-4*S-h*S/2,x+3*S,c-4*S+h*S/2],radius=W(3),fill=ORG if i==4 else INK)
    return im
def comms():
    im,d,c=base("COM-04")
    d.rounded_rectangle([c-38*S,c-34*S,c+38*S,c+14*S],radius=W(10),outline=INK,width=W(6))
    d.polygon([(c-22*S,c+11*S),(c-4*S,c+11*S),(c-26*S,c+30*S)],fill=INK)
    for i,x in enumerate((-16,0,16)): d.ellipse([c+x*S-5*S,c-15*S,c+x*S+5*S,c-5*S],fill=ORG if i==1 else INK)
    return im
def cpu():
    im,d,c=base("CPU-05",accent=True)
    d.rectangle([c-26*S,c-30*S,c+26*S,c+22*S],outline=INK,width=W(6))
    for k in range(4):
        o=(-18+k*12)*S
        for (x0,y0,x1,y1) in [(c+o,c-42*S,c+o,c-30*S),(c+o,c+22*S,c+o,c+34*S),(c-38*S,c+o-4*S,c-26*S,c+o-4*S),(c+26*S,c+o-4*S,c+38*S,c+o-4*S)]:
            d.line([x0,y0,x1,y1],fill=INK,width=W(4))
    d.text((c,c-4*S),">_",font=ImageFont.truetype("fonts/IBMPlexMono-Bold.ttf",W(26)),fill=ORG,anchor="mm")
    return im
icons={"telephone":phone(),"appareil_photo":camera(),"musique":audio(),"messages":comms(),"assistant":cpu()}
out="/home/user/More-cowboy-than-you/theme_mission_control"
for n,im in icons.items(): im.resize((192,192),Image.LANCZOS).save(f"{out}/{n}.png")
# planche d'aperçu
sheet=Image.new("RGB",(1080,380),(20,20,18)); sd=ImageDraw.Draw(sheet)
lab=ImageFont.truetype("fonts/IBMPlexMono-Regular.ttf",20)
names=["TÉLÉPHONE","PHOTO","MUSIQUE","MESSAGES","ASSISTANT"]
for i,(n,im) in enumerate(icons.items()):
    s=im.resize((176,176),Image.LANCZOS); x=26+i*210
    sheet.paste(s,(x,60),s); sd.text((x+88,280),names[i],font=lab,fill=(236,229,211),anchor="mm")
sheet.save(f"{out}/apercu_icones.png")
