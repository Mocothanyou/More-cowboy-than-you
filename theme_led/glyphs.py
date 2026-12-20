# Pictogrammes vectoriels pour le pack LED — repère -50..50, dessinés en blanc sur un masque.
from PIL import ImageDraw, ImageFont
import math
class G:
    def __init__(s,d,N,S):
        s.d=d; s.c=N/2; s.f=N/2/58.0; s.lw=8.5
    def p(s,x,y): return (s.c+x*s.f,s.c+y*s.f)
    def b(s,x0,y0,x1,y1): return [s.c+x0*s.f,s.c+y0*s.f,s.c+x1*s.f,s.c+y1*s.f]
    def W(s,w=None): return int((w or s.lw)*s.f)
    def line(s,pts,w=None,joint="curve"): s.d.line([s.p(*q) for q in pts],fill=255,width=s.W(w),joint=joint)
    def cap(s,pts,w=None):  # ligne avec bouts ronds
        w=w or s.lw; s.line(pts,w)
        for q in (pts[0],pts[-1]): s.dot(q[0],q[1],w/2)
    def poly(s,pts,fill=True,w=None):
        if fill: s.d.polygon([s.p(*q) for q in pts],fill=255)
        else: s.line(list(pts)+[pts[0],pts[1]],w)
    def rect(s,x0,y0,x1,y1,r=0,fill=False,w=None):
        if fill: s.d.rounded_rectangle(s.b(x0,y0,x1,y1),radius=r*s.f,fill=255)
        else: s.d.rounded_rectangle(s.b(x0,y0,x1,y1),radius=r*s.f,outline=255,width=s.W(w))
    def ell(s,x0,y0,x1,y1,fill=False,w=None):
        if fill: s.d.ellipse(s.b(x0,y0,x1,y1),fill=255)
        else: s.d.ellipse(s.b(x0,y0,x1,y1),outline=255,width=s.W(w))
    def circ(s,x,y,r,fill=False,w=None): s.ell(x-r,y-r,x+r,y+r,fill,w)
    def dot(s,x,y,r): s.ell(x-r,y-r,x+r,y+r,True)
    def arc(s,x,y,r,a0,a1,w=None): s.d.arc(s.b(x-r,y-r,x+r,y+r),a0,a1,fill=255,width=s.W(w))
    def clear(s,shape,*a):  # efface (noir)
        if shape=="ell": s.d.ellipse(s.b(*a),fill=0)
        if shape=="rect": s.d.rectangle(s.b(*a),fill=0)
        if shape=="poly": s.d.polygon([s.p(*q) for q in a],fill=0)
    def text(s,t,size=None,maxw=96,maxh=60,font="osw"):
        path={"osw":"../fonts/Oswald%5Bwght%5D.ttf","mono":"../fonts/IBMPlexMono-Bold.ttf"}[font]
        sz=200
        while True:
            ft=ImageFont.truetype(path,int(sz*s.f))
            if font=="osw": ft.set_variation_by_axes([700])
            bb=s.d.textbbox((0,0),t,font=ft)
            if (bb[2]-bb[0])<=maxw*s.f and (bb[3]-bb[1])<=maxh*s.f: break
            sz-=2
        s.d.text((s.c,s.c),t,font=ft,fill=255,anchor="mm")
# ------------------------------------------------------------------ pictogrammes
def phone(g):
    g.arc(26,-28,52,95,175,w=15)
    g.rect(-42,-44,-16,-17,r=7,fill=True); g.rect(10,9,37,35,r=7,fill=True)
def camera(g):
    g.rect(-44,-22,44,34,r=9); g.poly([(-20,-22),(-13,-34),(13,-34),(20,-22)])
    g.circ(0,6,17); g.dot(32,-11,4)
def aperture(g):
    g.circ(0,0,42)
    for k in range(6):
        a=math.radians(k*60); a2=math.radians(k*60+60)
        g.line([(15*math.cos(a),15*math.sin(a)),(42*math.cos(a+0.55),42*math.sin(a+0.55))],w=6)
def music(g):
    for x in (-24,22):
        g.ell(x-17,16,x+3,34,True); g.rect(x-1,-30,x+4,25,fill=True)
    g.poly([(-25,-32),(26,-42),(26,-28),(-25,-18)])
def chat(g):
    g.rect(-42,-36,42,18,r=12); g.line([(-22,17),(-30,38),(-4,17)],w=8.5,joint=None)
    for x in (-18,0,18): g.dot(x,-9,5)
def sms(g):
    g.rect(-42,-38,42,18,r=12); g.poly([(14,16),(32,38),(32,16)])
    g.cap([(-24,-18),(24,-18)],7); g.cap([(-24,-1),(8,-1)],7)
def chatbolt(g):
    g.ell(-44,-40,44,36); g.poly([(-30,30),(-40,46),(-14,34)])
    g.line([(-22,6),(-6,-10),(4,2),(22,-14)],w=8)
def terminal(g):
    g.rect(-46,-38,46,36,r=7); g.line([(-46,-22),(46,-22)],w=6)
    g.line([(-28,-6),(-12,6),(-28,18)],w=8,joint=None); g.cap([(0,20),(24,20)],8)
def gear(g):
    for k in range(8):
        a=math.radians(k*45); g.line([(30*math.cos(a),30*math.sin(a)),(45*math.cos(a),45*math.sin(a))],w=14)
    g.circ(0,0,31,True); g.clear("ell",-13,-13,13,13)
def globe(g):
    g.circ(0,0,43); g.ell(-17,-43,17,43,w=6); g.line([(-43,0),(43,0)],w=6)
    g.arc(0,-62,44,58,122,w=6); g.arc(0,62,44,238,302,w=6)
def planet(g):
    g.circ(0,0,26,True)
    g.d.ellipse(g.b(-52,-14,52,14),outline=255,width=g.W(6))
    g.clear("rect",-27,-6,27,6); g.circ(0,0,26,True)
    g.clear("poly",(-60,10),(60,-12),(60,-4),(-60,18)); g.line([(-48,9),(-27,6)],6); g.line([(27,-6),(48,-9)],6)
def earth(g):
    g.circ(0,0,43)
    g.poly([(-30,-22),(-12,-30),(-4,-18),(-16,-6),(-10,8),(-22,14),(-32,0)])
    g.poly([(6,-6),(26,-14),(34,2),(22,22),(10,28),(8,12)])
def mail(g):
    g.rect(-46,-30,46,32,r=6); g.line([(-42,-24),(0,6),(42,-24)],w=8,joint=None)
def inbox(g):
    g.rect(-44,-38,44,38,r=7); g.line([(-44,8),(-18,8),(-12,20),(12,20),(18,8),(44,8)],w=8,joint=None)
def pin(g):
    g.d.pieslice(g.b(-32,-48,32,16),180,360,fill=255); g.poly([(-31.5,-16),(31.5,-16),(0,46)])
    g.d.pieslice(g.b(-32,-48,32,16),0,180,fill=255); g.clear("ell",-12,-28,12,-4)
def play(g):
    g.rect(-48,-34,48,34,r=16); g.poly([(-12,-17),(-12,17),(19,0)])
def drive(g):
    g.poly([(-16,-38),(16,-38),(48,18),(32,42),(-32,42),(-48,18)],fill=False)
    g.line([(-14,-34),(18,20)],w=7); g.line([(-44,18),(44,18)],w=7)
def video(g):
    g.rect(-48,-28,16,30,r=9); g.poly([(22,0),(48,-22),(48,24)])
def picture(g):
    g.rect(-46,-36,46,36,r=6); g.poly([(-36,28),(-10,-6),(8,14),(20,2),(38,28)]); g.dot(22,-16,7)
def pinwheel(g):
    for k in range(4):
        g.d.pieslice(g.b(-40,-40,40,40),k*90,k*90+90,fill=255) if False else None
        a=k*90; g.d.pieslice(g.b(-44+(22 if k in(0,3) else 0)-(0),-44,44,44),a,a+90,fill=0) if False else None
    for k,(dx,dy) in enumerate([(0,-22),(22,0),(0,22),(-22,0)]):
        g.d.pieslice(g.b(dx-22,dy-22,dx+22,dy+22),180+90*k,360+90*k,fill=255)
def clock(g):
    g.circ(0,0,43); g.line([(0,-27),(0,0),(20,13)],w=8,joint=None); g.dot(0,0,6)
def weather(g):  # soleil + nuage
    g.circ(10,-16,16)
    for k in range(8):
        a=math.radians(k*45-90)
        if k in (3,4,5): continue
        g.cap([(10+25*math.cos(a),-16+25*math.sin(a)),(10+34*math.cos(a),-16+34*math.sin(a))],6)
    g.clear("ell",-40,-14,22,40)
    g.ell(-36,-6,4,34,True); g.ell(-14,-14,24,24,True); g.rect(-46,10,40,40,r=15,fill=True)
def rain(g):
    g.ell(-38,-36,2,4,True); g.ell(-14,-44,30,0,True); g.rect(-46,-18,42,10,r=13,fill=True)
    for x in (-24,0,24): g.cap([(x+4,22),(x-4,40)],7)
def search(g):
    g.circ(-8,-8,30,w=10); g.cap([(14,14),(40,40)],14)
def calendar(g):
    g.rect(-44,-32,44,42,r=6); g.rect(-44,-32,44,-12,r=6,fill=True)
    for x in (-22,22): g.cap([(x,-44),(x,-26)],8)
    for (x,y) in [(-24,6),(0,6),(24,6),(-24,26),(0,26)]: g.rect(x-6,y-6,x+6,y+6,r=2,fill=True)
def cal31(g):
    g.rect(-44,-32,44,42,r=6); g.rect(-44,-32,44,-12,r=6,fill=True)
    for x in (-22,22): g.cap([(x,-44),(x,-26)],8)
    g.d.text(g.p(0,16),"31",font=_osw(g,40),fill=255,anchor="mm")
def _osw(g,sz,w=700):
    ft=ImageFont.truetype("../fonts/Oswald%5Bwght%5D.ttf",int(sz*g.f)); ft.set_variation_by_axes([w]); return ft
def bagplay(g):
    g.poly([(-40,-14),(40,-14),(34,44),(-34,44)],fill=False); g.arc(0,-14,20,180,360,w=8)
    g.poly([(-9,4),(-9,30),(14,17)])
def box(g):
    g.poly([(0,-44),(42,-24),(42,24),(0,44),(-42,24),(-42,-24)],fill=False)
    g.line([(-42,-24),(0,-4),(42,-24)],w=7,joint=None); g.line([(0,-4),(0,44)],w=7)
def cart(g):
    g.line([(-48,-36),(-34,-36),(-22,18),(30,18),(40,-20),(-28,-20)],w=8,joint=None)
    g.dot(-16,34,7); g.dot(24,34,7)
def truck(g):
    g.rect(-48,-28,10,22,r=4); g.poly([(10,-12),(32,-12),(46,6),(46,22),(10,22)],fill=False,w=8)
    g.circ(-26,28,10,True); g.circ(28,28,10,True); g.clear("ell",-30,24,-22,32); g.clear("ell",24,24,32,32)
def tag(g):
    g.poly([(-44,-44),(4,-44),(46,-2),(-2,46),(-44,4)],fill=False); g.dot(-24,-24,7)
def polaroid(g):
    g.rect(-42,-42,42,42,r=15); g.circ(0,0,18); g.dot(25,-25,5)
def radar(g):
    g.dot(0,0,8)
    for r in (22,38):
        g.arc(0,0,r,210,330,w=8); g.arc(0,0,r,30,150,w=8)
def person(g):
    g.circ(0,-24,18,True); g.d.pieslice(g.b(-40,2,40,82),180,360,fill=255)
def people(g):
    g.circ(-14,-20,15,True); g.d.pieslice(g.b(-46,0,18,64),180,360,fill=255)
    g.circ(22,-14,12,True); g.d.pieslice(g.b(2,2,48,52),180,360,fill=255)
    g.clear("poly",(14,6),(20,6),(20,40),(14,40)); 
def calc(g):
    g.rect(-34,-46,34,46,r=8); g.rect(-22,-34,22,-14,r=3,fill=True)
    for y in (4,26):
        for x in (-16,0,16): g.rect(x-5,y-5,x+5,y+5,r=2,fill=True)
def doc(g):
    g.poly([(-34,-46),(16,-46),(34,-28),(34,46),(-34,46)],fill=False)
    for y,x1 in ((-14,20),(4,20),(22,6)): g.cap([(-18,y),(x1,y)],7)
def notepad(g):
    g.rect(-34,-38,34,46,r=6)
    for x in (-18,0,18): g.cap([(x,-46),(x,-30)],7)
    for y in (-8,10,28): g.cap([(-18,y),(18,y)],6)
def postit(g):
    g.poly([(-40,-40),(40,-40),(40,14),(14,40),(-40,40)],fill=False); g.line([(40,14),(14,14),(14,40)],w=7,joint=None)
def pencil(g):
    g.poly([(26,-44),(44,-26),(-22,40),(-44,44),(-40,22)],fill=False,w=8); g.line([(14,-32),(32,-14)],w=7)
def brush(g):
    g.line([(40,-40),(-2,6)],w=11); g.poly([(-6,0),(6,12),(-8,30),(-30,40),(-38,36),(-26,20)])
def palette(g):
    g.d.ellipse(g.b(-46,-40,46,40),fill=255); g.clear("ell",10,6,34,30)
    for (x,y) in [(-22,-14),(0,-24),(20,-14),(-24,10)]: g.clear("ell",x-7,y-7,x+7,y+7)
def folder(g):
    g.poly([(-46,-34),(-14,-34),(-6,-24),(46,-24),(46,36),(-46,36)],fill=False); g.line([(-46,-10),(46,-10)],w=7)
def server(g):
    for y in (-40,-8,24):
        g.rect(-42,y,42,y+24,r=5); g.dot(-26,y+12,4); g.cap([(4,y+12),(28,y+12)],5)
def card(g):
    g.rect(-48,-32,48,34,r=7); g.rect(-48,-18,48,-6,fill=True); g.rect(-34,14,-8,22,r=2,fill=True)
def wallet(g):
    g.rect(-46,-30,46,38,r=8); g.line([(-40,-30),(28,-44),(32,-30)],w=7,joint=None)
    g.rect(14,-4,48,16,r=5,fill=True); g.clear("ell",22,1,32,11)
def bank(g):
    g.poly([(0,-46),(48,-20),(-48,-20)])
    for x in (-34,-12,12,34): g.rect(x-5,-12,x+5,28,fill=True)
    g.rect(-48,32,48,42,fill=True)
def chart(g):
    g.line([(-44,-42),(-44,40),(44,40)],w=7,joint=None)
    g.line([(-32,22),(-12,-2),(6,12),(36,-26)],w=8); g.poly([(42,-36),(44,-16),(26,-24)])
def mic(g):
    g.rect(-15,-46,15,10,r=15,fill=True); g.arc(0,-6,30,0,180,w=8); g.cap([(0,26),(0,44)],8); g.cap([(-16,44),(16,44)],8)
def heart(g):
    g.ell(-44,-36,2,10,True); g.ell(-2,-36,44,10,True); g.poly([(-42,-4),(42,-4),(0,40)])
def key(g):
    g.circ(-22,-14,20,w=9); g.cap([(-8,0),(38,40)],9); g.cap([(22,26),(30,18)],8); g.cap([(30,34),(38,26)],8)
def house(g):
    g.poly([(0,-44),(46,-4),(34,-4),(34,42),(-34,42),(-34,-4),(-46,-4)],fill=False,w=8)
    g.rect(-10,14,10,42,fill=True)
def housewifi(g):
    g.poly([(0,-46),(46,-8),(34,-8),(34,42),(-34,42),(-34,-8),(-46,-8)],fill=False,w=8)
    g.dot(0,30,5); g.arc(0,30,14,215,325,w=6); g.arc(0,30,25,220,320,w=6)
def garage(g):
    g.poly([(0,-44),(48,-16),(48,44),(-48,44),(-48,-16)],fill=False,w=8)
    for y in (2,16,30): g.line([(-30,y),(30,y)],w=6)
def suitcase(g):
    g.rect(-46,-22,46,40,r=8); g.rect(-16,-40,16,-22,r=6)
    g.line([(-22,-22),(-22,40)],w=6); g.line([(22,-22),(22,40)],w=6)
def eye(g):
    g.d.chord(g.b(-50,-34,50,46),200,340,fill=255); g.d.chord(g.b(-50,-46,50,34),20,160,fill=255)
    g.clear("ell",-30,-20,30,20) if False else None
    g.d.ellipse(g.b(-48,-24,48,24),fill=255); g.clear("ell",-40,-18,40,18); g.circ(0,0,14,True)
def shield(g):
    g.poly([(0,-46),(40,-32),(36,10),(0,46),(-36,10),(-40,-32)],fill=False,w=8)
def shieldplus(g):
    shield(g); g.cap([(0,-18),(0,18)],8); g.cap([(-18,0),(18,0)],8)
def shieldmount(g):
    shield(g); g.poly([(-24,16),(-6,-12),(4,4),(12,-6),(26,16)])
def lock(g):
    g.rect(-34,-6,34,44,r=8,fill=True); g.arc(0,-6,22,180,360,w=9)
    g.line([(-22,-6),(-22,-12)],w=9); g.line([(22,-6),(22,-12)],w=9); g.clear("ell",-6,8,6,20); g.clear("rect",-3,14,3,30)
def fingerprint(g):
    for r in (10,20,30,40):
        g.arc(0,8,r,200,340,w=5)
        g.arc(0,8,r,-10,30 if r>15 else 60,w=5)
    g.cap([(0,8),(0,30)],5)
def bulb(g):
    g.circ(0,-12,28); g.rect(-13,18,13,30,r=3,fill=True); g.cap([(-8,38),(8,38)],7)
    g.cap([(-10,-14),(0,-24)],6)
def wrench(g):
    g.cap([(-36,36),(14,-14)],13); g.circ(22,-22,20,True); g.clear("poly",(22,-22),(48,-40),(40,-48))
    g.clear("ell",16,-28,28,-16)
def bell(g):
    g.d.chord(g.b(-34,-40,34,28),180,360,fill=255); g.rect(-34,-8,34,22,fill=True); g.poly([(-34,20),(34,20),(44,30),(-44,30)])
    g.dot(0,38,8); g.clear("ell",-24,-30,24,18); g.rect(-24,-6,24,22,fill=False,w=1) if False else None
    g.clear("rect",-25,-6,25,20)
def check(g):
    g.circ(0,0,43); g.line([(-22,0),(-6,16),(24,-16)],w=10,joint=None)
def checklist(g):
    for i,y in enumerate((-30,0,30)):
        g.line([(-44,y),(-36,y+8),(-24,y-8)],w=6,joint=None); g.cap([(-10,y),(42,y)],7)
def kanban(g):
    g.rect(-46,-40,46,40,r=6)
    g.rect(-36,-30,-14,14,r=3,fill=True); g.rect(-10,-30,12,-2,r=3,fill=True); g.rect(16,-30,36,28,r=3,fill=True)
def book(g):
    g.poly([(0,-30),(-46,-42),(-46,32),(0,44),(46,32),(46,-42)],fill=False,w=7); g.line([(0,-30),(0,44)],w=7)
def news(g):
    g.rect(-46,-38,40,40,r=5); g.rect(-34,-26,-4,4,fill=True)
    for y in (-24,-10,4): g.cap([(6,y),(28,y)],5)
    for y in (18,30): g.cap([(-34,y),(28,y)],5)
def rss(g):
    g.dot(-30,30,9); g.arc(-36,36,36,270,360,w=10); g.arc(-36,36,62,270,360,w=10)
def tv(g):
    g.rect(-48,-34,48,28,r=8); g.cap([(-20,42),(20,42)],7); g.cap([(-16,-46),(0,-34)],5); g.cap([(16,-46),(0,-34)],5)
def film(g):
    g.rect(-36,-46,36,46,r=4,fill=True)
    for y in (-36,-20,-4,12,28): g.clear("rect",-31,y,-24,y+8); g.clear("rect",24,y,31,y+8)
    g.clear("rect",-18,-38,18,-4); g.clear("rect",-18,4,18,38)
def clapper(g):
    g.rect(-44,-10,44,40,r=4,fill=True)
    g.poly([(-46,-18),(40,-40),(44,-26),(-42,-4)])
    for x in (-24,0,24): g.clear("poly",(x,-30+x*0.25),(x+8,-32+x*0.25),(x+2,-14+x*0.25),(x-6,-12+x*0.25))
def gamepad(g):
    g.rect(-48,-22,48,24,r=20); g.rect(-38,-14,-6,26,r=6,fill=False)
    g.clear("ell",-38,-14,38,16); g.rect(-48,-22,48,24,r=20)
    g.cap([(-30,0),(-14,0)],6); g.cap([(-22,-8),(-22,8)],6); g.dot(18,-4,5); g.dot(30,6,5)
def joystick(g):
    g.rect(-44,14,44,40,r=8,fill=True); g.rect(-6,-14,6,16,fill=True); g.circ(0,-26,16,True); g.clear("ell",26,22,36,32)
def headset(g):
    g.arc(0,6,38,180,360,w=9); g.rect(-46,2,-24,36,r=8,fill=True); g.rect(24,2,46,36,r=8,fill=True)
    g.line([(34,36),(34,44),(6,46)],w=6,joint=None)
def headphones(g):
    g.arc(0,8,40,180,360,w=10); g.rect(-48,2,-26,42,r=9,fill=True); g.rect(26,2,48,42,r=9,fill=True)
def speaker(g):
    g.rect(-30,-46,30,46,r=10); g.circ(0,14,16); g.dot(0,14,5); g.dot(0,-28,6)
def radio(g):
    g.rect(-48,-18,48,40,r=8); g.cap([(-30,-20),(30,-44)],6); g.circ(-20,11,15); g.cap([(10,2),(34,2)],6); g.cap([(10,20),(34,20)],6)
def eq(g):
    for x,h in zip((-36,-18,0,18,36),(30,54,80,44,24)): g.rect(x-6,40-h,x+6,40,r=4,fill=True)
def piano(g):
    g.rect(-46,-38,46,38,r=4)
    for x in (-23,0,23): g.line([(x,-38),(x,38)],w=5)
    for x in (-34,-11,11,34): 
        if x in (-34,-11,34): g.rect(x-0,-38,x+0,6,fill=True)
    for x in (-23,0,23): g.rect(x-6,-38,x+6,6,fill=True)
def guitar(g):
    g.cap([(10,-10),(40,-40)],7); g.rect(34,-50,48,-36,r=3,fill=True)
    g.circ(-16,16,26,True); g.circ(4,-2,16,True); g.clear("ell",-14,4,2,20); g.cap([(-30,32),(-6,8)],3) if False else None
def fork(g):  # diapason
    g.line([(-14,-46),(-14,8)],w=9); g.line([(14,-46),(14,8)],w=9); g.arc(0,8,14,0,180,w=9); g.rect(-4,20,4,46,fill=True)
def amp(g):
    g.rect(-46,-40,46,40,r=6); g.circ(0,10,22); g.dot(0,10,7)
    for x in (-28,-14,0,14,28): g.dot(x,-26,4)
def dumbbell(g):
    g.rect(-46,-12,-38,12,r=3,fill=True); g.rect(-34,-24,-22,24,r=3,fill=True)
    g.rect(38,-12,46,12,r=3,fill=True); g.rect(22,-24,34,24,r=3,fill=True); g.rect(-22,-5,22,5,fill=True)
def peaks(g):
    g.poly([(-48,40),(-14,-30),(6,10),(20,-10),(48,40)],fill=False,w=8)
    g.poly([(-14,-30),(-22,-14),(-6,-14)])
def watch(g):
    g.rect(-16,-48,16,-28,r=3,fill=True); g.rect(-16,28,16,48,r=3,fill=True)
    g.rect(-30,-30,30,30,r=12); g.line([(0,-14),(0,0),(10,8)],w=6,joint=None)
def battery(g):
    g.rect(-40,-24,36,24,r=6); g.rect(38,-10,46,10,r=2,fill=True); g.rect(-30,-14,8,14,r=2,fill=True)
def plane(g):
    g.poly([(0,-48),(7,-38),(7,-10),(46,14),(46,22),(7,10),(6,32),(18,42),(18,46),(0,40),(-18,46),(-18,42),(-6,32),(-7,10),(-46,22),(-46,14),(-7,-10),(-7,-38)])
def car(g):
    g.poly([(-46,20),(-46,4),(-34,-2),(-22,-26),(22,-26),(34,-2),(46,4),(46,20)])
    g.clear("poly",(-26,-4),(-17,-20),(17,-20),(26,-4)); g.circ(-26,24,12,True); g.circ(26,24,12,True)
    g.clear("ell",-32,18,-20,30); g.clear("ell",20,18,32,30)
def taxi(g):
    car(g); g.rect(-12,-40,12,-30,r=2,fill=True)
def train(g):
    g.rect(-32,-46,32,26,r=12); g.rect(-22,-34,22,-10,r=3,fill=True); g.dot(-18,10,5); g.dot(18,10,5)
    g.line([(-18,30),(-30,46)],w=7); g.line([(18,30),(30,46)],w=7)
def bike(g):
    g.circ(-28,18,18,w=6); g.circ(28,18,18,w=6)
    g.line([(-28,18),(-6,-14),(20,-14),(28,18)],w=6,joint=None); g.line([(-6,-14),(4,18),(20,-14)],w=6,joint=None)
    g.cap([(-14,-26),(0,-26)],6); g.cap([(16,-26),(20,-14)],6)
def scooter(g):
    g.circ(-30,30,12,w=7); g.circ(30,30,12,w=7); g.line([(-30,30),(30,30)],w=7)
    g.line([(30,30),(18,-40)],w=7); g.cap([(8,-42),(28,-42)],7)
def rocket(g):
    g.poly([(0,-50),(18,-22),(18,24),(-18,24),(-18,-22)]); g.clear("ell",-8,-18,8,-2)
    g.poly([(-18,4),(-34,32),(-18,26)]); g.poly([(18,4),(34,32),(18,26)])
    g.poly([(-10,30),(10,30),(0,50)])
def target(g):
    g.circ(0,0,40,w=7); g.circ(0,0,22,w=7); g.dot(0,0,7)
    for (a,b) in [((0,-50),(0,-30)),((0,30),(0,50)),((-50,0),(-30,0)),((30,0),(50,0))]: g.line([a,b],w=6)
def compass(g):
    g.circ(0,0,44,w=7); g.poly([(0,-32),(10,0),(-10,0)]); g.poly([(0,32),(10,0),(-10,0)],fill=False,w=4); g.dot(0,0,4)
def flame(g):
    g.d.pieslice(g.b(-32,-14,32,46),0,180,fill=255)
    g.poly([(-32,16),(-26,-10),(-8,-28),(0,-48),(10,-20),(26,-14),(32,16)])
    g.clear("poly",(-8,36),(-12,22),(0,4),(12,22),(8,36))
def fish(g):
    g.d.ellipse(g.b(-40,-24,22,24),fill=255); g.poly([(14,0),(46,-24),(40,0),(46,24)]); g.clear("ell",-30,-8,-20,2)
def leaf(g):
    g.d.chord(g.b(-60,-40,40,60),270,360,fill=255) if False else None
    g.poly([(-40,40),(-34,0),(-10,-28),(40,-42),(30,6),(6,30)]); g.line([(-40,40),(18,-18)],w=4) if False else None
    g.d.line([g.p(-40,40),g.p(20,-20)],fill=0,width=g.W(4))
def apple(g):
    g.ell(-40,-22,4,42,True); g.ell(-4,-22,40,42,True); g.clear("ell",-6,-30,6,-18)
    g.poly([(0,-22),(4,-44),(10,-44),(6,-22)]); g.poly([(8,-34),(24,-46),(30,-38),(14,-30)])
def moon(g):
    g.circ(0,0,42,True); g.clear("ell",-6,-52,58,28)
def burger(g):
    g.d.chord(g.b(-44,-46,44,6),180,360,fill=255); g.rect(-46,-10,46,0,r=4,fill=True)
    g.line([(-44,8),(-30,14),(-16,8),(0,14),(16,8),(30,14),(44,8)],w=6); g.rect(-44,22,44,36,r=7,fill=True)
def cutlery(g):
    for x in (-34,-22,-10): g.cap([(x,-44),(x,-16)],5)
    g.d.chord(g.b(-36,-30,-8,-4),0,180,fill=255); g.cap([(-22,-10),(-22,44)],8)
    g.d.chord(g.b(6,-46,34,14),90,270,fill=255); g.rect(16,-46,30,10,r=8,fill=True); g.cap([(24,8),(24,44)],8)
def thermo(g):
    g.rect(-10,-46,10,18,r=10); g.circ(0,28,16,True); g.rect(-3,-30,3,24,fill=True)
    for y in (-30,-16,-2): g.cap([(16,y),(26,y)],5)
def smile(g):
    g.circ(0,0,43); g.dot(-15,-12,6); g.dot(15,-12,6); g.arc(0,2,24,20,160,w=8)
def grid(g):
    for y in (-32,0,32):
        for x in (-32,0,32): g.rect(x-13,y-13,x+13,y+13,r=3,fill=True)
def nodes(g):
    pts=[(0,-34),(-34,24),(34,24),(0,6)]
    for a in pts[:3]: g.line([a,pts[3]],w=6)
    for (x,y) in pts[:3]: g.circ(x,y,12,True)
    g.circ(0,6,9,True)
def swap(g):
    g.cap([(-38,-14),(32,-14)],8); g.poly([(26,-30),(46,-14),(26,2)])
    g.cap([(38,16),(-32,16)],8); g.poly([(-26,0),(-46,16),(-26,32)])
def upload(g):
    g.cap([(0,26),(0,-24)],9); g.poly([(-22,-16),(0,-44),(22,-16)]); g.cap([(-40,22),(-40,42),(40,42),(40,22)],8)
def cloud(g):
    g.ell(-40,-10,0,30,True); g.ell(-18,-28,28,18,True); g.rect(-46,4,46,30,r=13,fill=True)
def cloudup(g):
    cloud(g); g.clear("poly",(-10,30),(-10,4),(-22,4),(0,-16),(22,4),(10,4),(10,30))
def sim(g):
    g.poly([(-30,-46),(16,-46),(34,-28),(34,46),(-30,46)],fill=False,w=8); g.rect(-16,-10,18,28,r=4,fill=True)
def signal(g):
    for x,h in zip((-33,-11,11,33),(20,40,60,82)): g.rect(x-8,40-h,x+8,40,r=3,fill=True)
def infinity(g):
    for x in (-21,21): g.circ(x,0,20,w=9)
    g.clear("poly",(-4,-12),(4,-12),(4,12),(-4,12)); g.line([(-6,-8),(6,8)],w=9); g.line([(-6,8),(6,-8)],w=9)
def asterisk(g):
    for k in range(6):
        a=math.radians(k*60-90); g.cap([(0,0),(42*math.cos(a),42*math.sin(a))],11)
def star4(g):
    g.poly([(0,-48),(9,-9),(48,0),(9,9),(0,48),(-9,9),(-48,0),(-9,-9)])
def pushpin(g):
    g.poly([(-16,-46),(16,-46),(10,-40),(14,-6),(28,8),(-28,8),(-14,-6),(-10,-40)]); g.cap([(0,8),(0,46)],6)
def window(g):
    g.rect(-40,-44,40,44,r=4,w=8); g.line([(0,-44),(0,44)],w=7); g.line([(-40,0),(40,0)],w=7)
def cube(g):
    g.poly([(0,-46),(42,-24),(42,24),(0,46),(-42,24),(-42,-24)],fill=False,w=8)
    g.line([(-42,-24),(0,-2),(42,-24)],w=7,joint=None); g.line([(0,-2),(0,46)],w=7)
    g.poly([(0,-2),(42,-24),(42,24),(0,46)])
def nocig(g):
    g.rect(-40,-6,24,8,r=2,fill=True); g.rect(28,-6,40,8,r=2,fill=True)
    g.circ(0,0,46,w=8); g.line([(-32,-32),(32,32)],w=9)
def list_(g):
    for y in (-30,0,30): g.dot(-36,y,7); g.cap([(-18,y),(40,y)],8)
def drop(g):
    g.circ(0,14,30,True); g.poly([(-26,0),(0,-46),(26,0)])
def blur(g):
    for r,w in ((12,0),(26,6),(40,4)):
        if w==0: g.circ(0,0,r,True)
        else:
            for k in range(0,360,30 if r>30 else 45): g.dot(r*math.cos(math.radians(k)),r*math.sin(math.radians(k)),w)
def translate(g):
    g.rect(-48,-40,8,12,r=6,fill=True); g.d.text(g.p(-20,-14),"A",font=_osw(g,40),fill=0,anchor="mm")
    g.rect(-6,-12,48,42,r=6); g.d.text(g.p(21,15),"Z",font=_osw(g,34,600),fill=255,anchor="mm")
def triangle(g):
    g.poly([(0,-44),(46,38),(-46,38)],fill=False,w=9)
def pdf(g):
    g.poly([(-34,-46),(16,-46),(34,-28),(34,46),(-34,46)],fill=False); g.d.text(g.p(0,12),"PDF",font=_osw(g,26),fill=255,anchor="mm")
# ---- versions retravaillées
def radar(g):
    g.dot(0,0,9)
    for r in (24,42):
        g.arc(0,0,r,140,220,w=8); g.arc(0,0,r,-40,40,w=8)
def fingerprint(g):
    g.arc(0,4,40,200,340,w=6); g.arc(0,4,28,190,350,w=6)
    g.arc(0,4,28,10,60,w=6); g.arc(0,4,16,180,360,w=6)
    g.line([(-16,4),(-16,30)],w=6); g.line([(16,4),(16,40)],w=6); g.line([(0,-2),(0,44)],w=6)
    g.line([(-28,4),(-28,22)],w=6); g.line([(28,4),(28,26)],w=6)
def pinwheel(g):
    for (cx,cy,a) in [(-12,-18,180),(18,-12,270),(12,18,0),(-18,12,90)]:
        g.d.pieslice(g.b(cx-26,cy-26,cx+26,cy+26),a,a+180,fill=255)
    g.clear("ell",-6,-6,6,6)
def brush(g):
    g.cap([(42,-42),(4,-4)],10)
    g.d.chord(g.b(-40,-14,8,34),0,360,fill=255) if False else None
    g.poly([(-4,-10),(10,4),(-4,22),(-24,34),(-44,40),(-36,20),(-20,4)])
def people(g):
    g.circ(-16,-22,15,True); g.d.pieslice(g.b(-46,0,14,60),180,360,fill=255)
    g.clear("poly",(14,-40),(50,-40),(50,40),(14,40)) if False else None
    g.circ(22,-18,12,True); g.d.chord(g.b(4,2,48,46),180,360,fill=255)
    g.clear("rect",10,-8,14,30); g.d.pieslice(g.b(-46,0,14,60),180,360,fill=255)
def watchround(g):
    g.rect(-14,-48,14,-28,r=3,fill=True); g.rect(-14,28,14,48,r=3,fill=True)
    g.circ(0,0,32,w=8); g.line([(0,-18),(0,0),(14,8)],w=6,joint=None)
def tvplay(g):
    g.rect(-48,-34,48,28,r=8); g.cap([(-20,42),(20,42)],7); g.poly([(-10,-18),(-10,12),(16,-3)])
def calendar(g):
    g.rect(-44,-32,44,42,r=6); g.rect(-44,-32,44,-12,r=6,fill=True)
    for x in (-22,22): g.cap([(x,-44),(x,-26)],8)
    for (x,y) in [(-22,8),(0,8),(22,8),(-22,28),(0,28)]: g.rect(x-5,y-4,x+5,y+4,fill=True)
def calc(g):
    g.rect(-34,-46,34,46,r=8); g.rect(-20,-32,20,-16,fill=True)
    for y in (4,28):
        for x in (-16,16): g.rect(x-6,y-6,x+6,y+6,fill=True)
def pdf(g):
    g.poly([(-34,-46),(16,-46),(34,-28),(34,46),(-34,46)],fill=False)
    g.cap([(0,-24),(0,20)],8); g.line([(-16,4),(0,22),(16,4)],w=8,joint=None)
def translate(g):
    g.rect(-48,-42,6,12,r=6,fill=True); g.d.text(g.p(-21,-15),"A",font=GL_osw(g,44),fill=0,anchor="mm")
    g.rect(-2,-6,48,44,r=6); g.d.text(g.p(23,19),"文" if False else "Z",font=GL_osw(g,38),fill=255,anchor="mm")
def GL_osw(g,sz): return _osw(g,sz)
def piano(g):
    g.rect(-46,-38,46,38,r=4)
    for x in (-15,15): g.line([(x,0),(x,38)],w=6)
    for x in (-15,15): g.rect(x-8,-38,x+8,2,fill=True)
def lock(g):
    g.arc(0,-8,22,180,360,w=10); g.line([(-22,-8),(-22,2)],w=10); g.line([(22,-8),(22,2)],w=10)
    g.rect(-36,0,36,46,r=6,fill=True); g.clear("ell",-8,12,8,28); g.clear("rect",-4,22,4,36)
def kanban(g):
    for x,h in ((-30,70),(0,44),(30,58)): g.rect(x-11,-40,x+11,-40+h,r=4,fill=True)
def film(g):
    g.rect(-38,-46,38,46,r=4,fill=True)
    for y in (-38,-16,6,28): g.clear("rect",-32,y,-24,y+10); g.clear("rect",24,y,32,y+10)
    g.clear("rect",-16,-38,16,-4); g.clear("rect",-16,4,16,38)
def bagplay(g):
    g.rect(-40,-14,40,44,r=6,fill=True); g.arc(0,-14,20,180,360,w=8); g.clear("poly",(-10,2),(-10,32),(16,17))
def news(g):
    g.rect(-46,-40,46,40,r=5); g.rect(-32,-26,-2,4,fill=True)
    for y in (-22,0): g.cap([(10,y),(32,y)],7)
    g.cap([(-32,24),(32,24)],7)
def translate(g):
    g.line([(-46,28),(-29,-28),(-12,28)],w=8,joint=None); g.line([(-38,10),(-20,10)],w=7)
    g.line([(8,-28),(44,-28),(8,28),(44,28)],w=8,joint=None)
    g.cap([(-40,42),(40,42)],5); g.cap([(-40,-42),(40,-42)],5)
def pinwheel(g):  # pile de photos
    g.poly([(-30,-44),(40,-30),(44,-20),(-28,-34)])
    g.rect(-46,-24,38,40,r=6)
    g.poly([(-36,32),(-14,4),(2,20),(14,8),(30,32)]); g.dot(16,-8,6)
def brush(g):
    g.cap([(44,-44),(14,-14)],9)
    g.poly([(18,-24),(24,-18),(6,2),(-2,-6)])
    g.poly([(-2,-6),(6,2),(2,14),(-14,30),(-44,44),(-32,16),(-14,2)])
def pinwheel(g):
    g.line([(-34,-30),(-34,-44),(46,-44),(46,26),(36,26)],w=6,joint=None)
    g.rect(-46,-28,34,40,r=5)
    g.poly([(-38,34),(-16,6),(-2,22),(10,10),(28,34)]); g.dot(14,-10,6)
def brush(g):
    g.cap([(44,-44),(16,-16)],9)
    g.poly([(20,-26),(26,-20),(8,2),(-2,-8)])
    g.poly([(-2,-8),(8,2),(6,16),(-10,32),(-46,46),(-34,14),(-18,-2)])
