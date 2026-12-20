from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import math
# Style « écran de machine » : panneau sombre vert-noir, trait cyan lumineux, coins HUD, lignes de balayage
S=4; N=192*S; W=lambda v:int(v*S)
CY=(92,240,214); CYD=(40,120,110); PANEL0=(10,24,24); PANEL1=(16,38,37); AMB=(255,176,64); RED=(255,84,84)
mono=ImageFont.truetype("fonts/IBMPlexMono-Medium.ttf",W(15))
def tile(code):
    im=Image.new("RGBA",(N,N),(0,0,0,0)); m=Image.new("L",(N,N),0)
    ImageDraw.Draw(m).rounded_rectangle([W(6),W(6),N-W(6),N-W(6)],radius=W(34),fill=255)
    # dégradé vertical du panneau
    g=Image.new("RGB",(N,N)); gd=ImageDraw.Draw(g)
    for y in range(N):
        t=y/N; gd.line([0,y,N,y],fill=tuple(int(PANEL1[i]*(1-t)+PANEL0[i]*t) for i in range(3)))
    # lignes de balayage
    for y in range(0,N,W(4)): gd.line([0,y,N,y],fill=(6,16,16),width=W(1))
    im.paste(g,(0,0),m)
    d=ImageDraw.Draw(im)
    d.rounded_rectangle([W(6),W(6),N-W(6),N-W(6)],radius=W(34),outline=CYD,width=W(2))
    # coins HUD
    L,o=W(18),W(24)
    for (x,y,sx,sy) in [(o,o,1,1),(N-o,o,-1,1),(o,N-o,1,-1),(N-o,N-o,-1,-1)]:
        d.line([x,y,x+sx*L,y],fill=CY,width=W(3)); d.line([x,y,x,y+sy*L],fill=CY,width=W(3))
    d.text((N/2,N-W(38)),code,font=mono,fill=CYD,anchor="mm")
    return im
def glow(layer):
    b=layer.filter(ImageFilter.GaussianBlur(W(6)))
    return b
def finish(base,glyph):
    g=glow(glyph)
    out=Image.alpha_composite(base,g); out=Image.alpha_composite(out,g); out=Image.alpha_composite(out,glyph)
    return out.resize((192,192),Image.LANCZOS)
def layer(): 
    im=Image.new("RGBA",(N,N),(0,0,0,0)); return im,ImageDraw.Draw(im)
c=N/2; cy=c-W(10); lw=W(6)
def phone():
    g,d=layer(); cx,ccy,r=c+W(22),cy-W(30),W(50)
    d.arc([cx-r,ccy-r,cx+r,ccy+r],92,178,fill=CY,width=W(14))
    d.rounded_rectangle([c-W(40),cy-W(44),c-W(14),cy-W(18)],radius=W(7),fill=CY)
    d.rounded_rectangle([c+W(8),cy+W(8),c+W(34),cy+W(34)],radius=W(7),fill=CY)
    return finish(tile("TEL.01"),g)
def camera():
    g,d=layer()
    d.rounded_rectangle([c-W(42),cy-W(24),c+W(42),cy+W(30)],radius=W(8),outline=CY,width=lw)
    d.line([c-W(18),cy-W(24),c-W(12),cy-W(34),c+W(12),cy-W(34),c+W(18),cy-W(24)],fill=CY,width=lw)
    d.ellipse([c-W(17),cy-W(14),c+W(17),cy+W(20)],outline=CY,width=lw)
    d.ellipse([c+W(26),cy-W(16),c+W(34),cy-W(8)],fill=AMB)
    return finish(tile("CAM.02"),g)
def audio():
    g,d=layer()
    pts=[(c-W(44)+i*W(2), cy+math.sin(i/5)*W(26)*math.exp(-((i-44)/26)**2)) for i in range(45)]
    pts=[(c-W(44)+i*W(2), cy+math.sin(i*0.55)*W(30)*math.exp(-((i-22)/12)**2)) for i in range(45)]
    d.line(pts,fill=CY,width=lw,joint="curve")
    d.line([c-W(48),cy+W(40),c+W(48),cy+W(40)],fill=CYD,width=W(2))
    for k in range(-4,5): d.line([c+k*W(11),cy+W(36),c+k*W(11),cy+W(44)],fill=CYD,width=W(2))
    return finish(tile("AUD.03"),g)
def comms():
    g,d=layer()
    d.rounded_rectangle([c-W(40),cy-W(34),c+W(40),cy+W(18)],radius=W(10),outline=CY,width=lw)
    d.line([c-W(22),cy+W(18),c-W(28),cy+W(36),c-W(4),cy+W(18)],fill=CY,width=lw)
    for x in (-18,0,18): d.ellipse([c+W(x)-W(5),cy-W(13),c+W(x)+W(5),cy-W(3)],fill=CY)
    d.ellipse([c+W(30),cy-W(42),c+W(42),cy-W(30)],fill=AMB)
    return finish(tile("COM.04"),g)
def term():
    g,d=layer()
    d.rounded_rectangle([c-W(44),cy-W(36),c+W(44),cy+W(34)],radius=W(6),outline=CY,width=lw)
    d.line([c-W(44),cy-W(20),c+W(44),cy-W(20)],fill=CY,width=W(3))
    for x in (-36,-28,-20): d.ellipse([c+W(x)-W(2.5),cy-W(30),c+W(x)+W(2.5),cy-W(25)],fill=CY)
    d.line([c-W(30),cy-W(6),c-W(16),cy+W(6),c-W(30),cy+W(18)],fill=CY,width=lw)
    d.line([c-W(8),cy+W(18),c+W(18),cy+W(18)],fill=AMB,width=lw)
    return finish(tile("CPU.05"),g)
icons={"telephone":phone(),"appareil_photo":camera(),"musique":audio(),"messages":comms(),"assistant":term()}
out="/home/user/More-cowboy-than-you/theme_terminal"
for n,im in icons.items(): im.save(f"{out}/{n}.png")
# aperçu : dock sur fond sombre
sheet=Image.new("RGB",(1080,360),(5,10,10)); sd=ImageDraw.Draw(sheet)
lab=ImageFont.truetype("fonts/IBMPlexMono-Regular.ttf",19)
for y in range(0,360,3): sd.line([0,y,1080,y],fill=(7,14,14))
for i,(n,im) in enumerate(icons.items()):
    x=40+i*206; sheet.paste(im.resize((176,176),Image.LANCZOS),(x,60),im.resize((176,176),Image.LANCZOS))
    sd.text((x+88,278),["PHONE","CAMERA","AUDIO","COMMS","TERMINAL"][i],font=lab,fill=(92,240,214),anchor="mm")
sheet.save(f"{out}/apercu_icones.png")
