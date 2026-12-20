from dots import *
SYM=set()   # glyphes qui doivent être parfaitement symétriques gauche/droite
def sym(f): SYM.add(f.__name__); return f
def cloudshape(dy=0):
    return disk(0,-4+dy,7.5)|disk(-8,1+dy,5)|disk(8,1+dy,5)|box(-13,0+dy,13,7+dy,3)
# ------------------------------------------------------------------ communication
def phone():
    m=arc(9,-9,22,90,180,w=5)&~box(-15,-15,-5,-9)&~box(9,5,15,15)
    return m|box(-14,-14,-5,-6,2)|box(6,5,14,14,2)
def chat():
    return frame(-14,-12,14,7,3)|poly([(-10,6),(-4,6),(-12,13)])|box(-8,-4,-6,-2)|box(-1,-4,1,-2)|box(6,-4,8,-2)
def sms():
    return frame(-14,-12,14,7,3)|poly([(4,6),(10,6),(11,13)])|box(-9,-6,9,-4)|box(-9,-1,3,1)
def chatbolt():
    e=ell(0,-1,14,12)&~ell(0,-1,12,10)
    return e|poly([(-9,7),(-12,14),(-3,10)])|path([(-8,3),(-3,-3),(2,1),(8,-5)])
@sym
def mail(): return frame(-14,-10,14,10,1)|path([(-12,-8),(0,2),(12,-8)])
@sym
def inbox(): return frame(-13,-12,13,12,2)|path([(-13,2),(-6,2),(-4,6),(4,6),(6,2),(13,2)])
@sym
def headset():
    return arc(0,2,13,180,360)|box(-14,0,-8,11,2)|box(8,0,14,11,2)|path([(11,11),(11,13),(4,13)])&~box(-15,0,-8,12)
def video(): return frame(-14,-9,4,9,2)|poly([(6,0),(14,-7),(14,7)])
@sym
def person(): return disk(0,-7,5.5)|(disk(0,15,12)&(Y<13.5))
@sym
def people():
    mid=disk(0,-5,4.5)|(disk(0,13,9)&(Y<13.5))
    hal=disk(0,-5,6.5)|disk(0,13,11)
    side=disk(-9,-8,3.5)|disk(9,-8,3.5)|((disk(-9,9,6.5)|disk(9,9,6.5))&(Y<13.5))
    return mid|(side&~hal)
# ------------------------------------------------------------------ web / IA
@sym
def globe():
    o=disk(0,0,14)
    return ring(0,0,14)|(ell(0,0,6,14)&~ell(0,0,4,12))|box(-14,-1,14,1)|((box(-14,-8,14,-6)|box(-14,6,14,8))&o)
@sym
def planet():
    band=ell(0,0,15,5.5)&~ell(0,0,13,3.5)
    return (disk(0,0,8)&~((ell(0,0,17,7.5)&~ell(0,0,11,1.5))&(Y>0)))|(band&~(disk(0,0,10)&(Y<0)))
def earth():
    return ring(0,0,14)|poly([(-9,-8),(-4,-10),(-3,-5),(-6,-2),(-4,3),(-6,8),(-9,4),(-10,-2)])|poly([(2,-9),(8,-8),(10,-2),(7,0),(9,6),(4,9),(3,3),(1,-2)])
def search(): return ring(-3,-3,10)|seg((5,5),(12,12),1.5)
@sym
def asterisk():
    m=Z()
    for a in (90,30,150,210,270,330): m|=seg((0,0),(13*math.cos(math.radians(a)),13*math.sin(math.radians(a))),1.3)
    return m
@sym
def star4(): return poly([(0,-14),(3,-3),(14,0),(3,3),(0,14),(-3,3),(-14,0),(-3,-3)])
def terminal(): return frame(-14,-12,14,12,2)|box(-14,-12,14,-7)|path([(-9,-3),(-4,1),(-9,5)])|box(-1,5,7,7)
# ------------------------------------------------------------------ système
@sym
def calendar():
    m=frame(-13,-11,13,13,2)|box(-13,-11,13,-5,2)|box(-8,-14,-6,-8)|box(6,-14,8,-8)
    for x in (-6,0,6):
        for y in (0,6): m|=box(x-1,y-1,x+1,y+1)
    return m
@sym
def cal31():
    m=frame(-13,-11,13,13,2)|box(-13,-11,13,-6,2)|box(-8,-14,-6,-9)|box(6,-14,8,-9)
    return m|textrow("31",-4)
@sym
def clock(): return ring(0,0,14)|box(-1,-9,1,1)|box(-1,-1,7,1)
@sym
def gear():
    m=disk(0,0,10)&~disk(0,0,4)
    for a in range(0,360,45): m|=seg((0,0),(13*math.cos(math.radians(a)),13*math.sin(math.radians(a))),2.2)&~disk(0,0,9)
    return m
@sym
def calc():
    m=frame(-11,-14,11,14,2)|box(-7,-10,7,-6)
    for x in (-6,0,6):
        for y in (-1,4,9): m|=box(x-2,y-1,x+2,y+1)
    return m
def doc():
    return path([(-10,-14),(4,-14),(10,-8),(10,14),(-10,14)],closed=True)|path([(4,-14),(4,-8),(10,-8)])|box(-6,-3,6,-1)|box(-6,2,6,4)|box(-6,7,2,9)
@sym
def notepad():
    return frame(-11,-11,11,14,2)|box(-7,-14,-5,-8)|box(-1,-14,1,-8)|box(5,-14,7,-8)|box(-6,-3,6,-1)|box(-6,2,6,4)|box(-6,7,6,9)
def postit(): return path([(-12,-12),(12,-12),(12,4),(4,12),(-12,12)],closed=True)|path([(12,4),(4,4),(4,12)])
def folder(): return path([(-14,-11),(-5,-11),(-2,-8),(14,-8),(14,11),(-14,11)],closed=True)|path([(-14,-3),(14,-3)])
@sym
def server():
    m=Z()
    for y0 in (-13,-4,5): m|=frame(-13,y0,13,y0+8,1)|box(-10,y0+3,-8,y0+5)|box(-4,y0+3,10,y0+5)
    return m&~box(-6,-15,-4,15)|box(-10,-10,-8,-8)  # rangée de LED d'état
@sym
def cloud(): return cloudshape(2)
@sym
def cloudup():
    return cloudshape(2)&~poly([(0,-6),(6,1),(2,1),(2,10),(-2,10),(-2,1),(-6,1)])
@sym
def upload(): return box(-1,-8,1,6)|path([(-7,-5),(0,-12),(7,-5)])|path([(-12,3),(-12,12),(12,12),(12,3)])
@sym
def bell():
    sh=disk(0,-4,9)|box(-9,-4,9,8)|poly([(-9,6),(9,6),(13,10),(-13,10)])
    return (sh&~(disk(0,-4,7)|box(-7,-4,7,8)))|box(-13,8,13,10)|box(-2,11,2,14,1)|box(-1,-15,1,-12)
@sym
def bulb():
    return arc(0,-4,10,125,415)|box(-6,3,-4,8)|box(4,3,6,8)|box(-6,8,6,10)|box(-4,11,4,13)
@sym
def check(): return ring(0,0,14)|path([(-7,0),(-2,5),(8,-5)],1.1)
@sym
def lock():
    body=box(-11,-2,11,14,2)&~(disk(0,4,2.5)|box(-1,4,1,10))
    return body|arc(0,-4,8,180,360)|box(-8,-4,-6,-2)|box(6,-4,8,-2)
@sym
def key(): return ring(0,-7,7)|box(-1,0,1,14)|box(1,7,5,9)|box(1,11,4,13)
@sym
def fingerprint():
    m=Z()
    for r,leg in ((13,4),(9,9),(5,13)):
        m|=arc(0,2,r,180,360)|box(-r,2,-r+2,2+leg)|box(r-2,2,r,2+leg)
    return m|box(-1,0,1,14)
@sym
def shield(): return path([(-12,-10),(0,-14),(12,-10),(12,1),(0,13),(-12,1)],closed=True)
@sym
def shieldplus(): return shield()|box(-1,-8,1,6)|box(-6,-2,6,0)
@sym
def eye():
    a=disk(0,11,17.2)&disk(0,-11,17.2); b=disk(0,11,15.2)&disk(0,-11,15.2)
    return (a&~b)|disk(0,0,4.5)
@sym
def aperture():
    m=Z()
    for sx in (-1,1):
        for sy in (-1,1):
            m|=path([(sx*13,sy*6),(sx*13,sy*13),(sx*6,sy*13)])
    return m|ring(0,0,6)|disk(0,0,1)
@sym
def grid():
    m=Z()
    for x in (-9,0,9):
        for y in (-9,0,9): m|=box(x-3,y-3,x+3,y+3,1)
    return m
@sym
def window(): return frame(-12,-13,12,13,1)|box(-1,-13,1,13)|box(-12,-1,12,1)
@sym
def nodes():
    P=[(0,-10),(-10,8),(10,8)]
    m=Z()
    for p in P: m|=seg((0,1),p)|disk(p[0],p[1],3.5)
    return m|disk(0,1,2.5)
def swap():
    return box(-12,-7,8,-5)|poly([(7,-11),(13,-6),(7,-1)])|box(-8,5,12,7)|poly([(-7,1),(-13,6),(-7,11)])
@sym
def battery():
    return frame(-13,-7,11,7,2)|box(11,-3,14,3)|box(-10,-4,2,4)
@sym
def signal():
    m=Z()
    for x0,h in ((-13,7),(-6,13),(1,19),(8,26)): m|=box(x0,13-h,x0+5,13)
    return m
@sym
def sim():
    return path([(-10,-14),(4,-14),(10,-8),(10,14),(-10,14)],closed=True)|box(-5,-3,5,8,1)
@sym
def housewifi():
    return path([(-14,0),(0,-13),(14,0)])|path([(-10,-3),(-10,13),(10,13),(10,-3)])|box(-1,8,1,10)|arc(0,9,6,225,315)|arc(0,9,10,230,310)
@sym
def garage():
    return path([(-13,13),(-13,-4),(0,-13),(13,-4),(13,13)])|box(-8,0,8,2)|box(-8,4,8,6)|box(-8,8,8,10)|box(-8,12,8,14)
# ------------------------------------------------------------------ médias
@sym
def play(): return frame(-14,-10,14,10,4)|poly([(-4,-5),(-4,5),(5,0)])
@sym
def tv(): return frame(-14,-9,14,10,2)|seg((-6,-14),(0,-9))|seg((6,-14),(0,-9))|box(-9,10,-7,13)|box(7,10,9,13)
@sym
def tvplay(): return frame(-14,-11,14,8,2)|box(-6,11,-0,13)|box(0,11,6,13)|poly([(-3,-6),(-3,4),(5,-1)])
@sym
def film():
    m=box(-10,-14,10,14)
    for y in (-10,-5,0,5,10): m&=~box(-9,y-1,-7,y+1); m&=~box(7,y-1,9,y+1)
    return m&~box(-5,-12,5,-1)&~box(-5,1,5,12)
def clapper():
    m=box(-13,-3,13,13,1)|box(-13,-12,13,-6)
    for x in (-9,-2,5): m&=~poly([(x,-12),(x+3,-12),(x+1,-6),(x-2,-6)])
    return m
@sym
def picture():
    return frame(-14,-11,14,11,2)|poly([(-10,8),(-3,-1),(2,4),(5,1),(10,8)])|box(4,-7,8,-3,1)
def pinwheel():  # Photos : pile de photos
    return path([(-10,-9),(-10,-13),(14,-13),(14,9),(10,9)])|frame(-14,-9,10,13,1)|poly([(-11,10),(-5,2),(-1,6),(2,3),(7,10)])|box(3,-5,5,-3)
@sym
def polaroid(): return frame(-13,-13,13,13,4)|ring(0,0,6)|box(7,-9,9,-7)
@sym
def camera():
    return frame(-14,-7,14,12,2)|poly([(-6,-12),(6,-12),(8,-7),(-8,-7)])|ring(0,2.5,6.5)|disk(0,2.5,2)
@sym
def blur():
    m=disk(0,0,3.5)
    for p in mirror_pts([(7.5,0.5),(0.5,7.5),(5.5,5.5)]): m|=box(p[0]-1,p[1]-1,p[0]+1,p[1]+1)
    for p in mirror_pts([(12.5,0.5),(0.5,12.5),(11.5,5.5),(5.5,11.5),(8.5,8.5)]): m|=disk(p[0],p[1],0.2)
    return m
@sym
def music():
    return ell(-8,9,4,3)|ell(8,6,4,3)|box(-5,-10,-3,9)|box(11,-13,13,6)|poly([(-5,-10),(13,-14),(13,-10),(-5,-6)])
@sym
def radar():
    return disk(0,0,2.5)|arc(0,0,7,135,225)|arc(0,0,7,315,45)|arc(0,0,12,135,225)|arc(0,0,12,315,45)
@sym
def eq():
    m=Z()
    for x,h in ((-12,4),(-6,8),(0,12),(6,8),(12,4)): m|=box(x-1,-h,x+1,h,1)
    return m
@sym
def speaker(): return frame(-10,-14,10,14,3)|ring(0,4,6)|disk(0,4,1.5)|disk(0,-7,2)
def radio():
    return frame(-14,-6,14,13,2)|seg((-8,-6),(10,-14))|ring(-6,4,5)|box(2,0,10,2)|box(2,5,10,7)
@sym
def headphones(): return arc(0,2,13,180,360)|box(-14,1,-8,12,2)|box(8,1,14,12,2)
@sym
def mic(): return box(-5,-14,5,2,5)|arc(0,-2,10,0,180)|box(-1,8,1,12)|box(-6,12,6,14)
@sym
def piano():
    m=frame(-14,-12,14,12,1)
    for x in (-7,0,7): m|=box(x-1,2,x+1,12)|box(x-3,-12,x+3,2)
    return m
@sym
def guitar():
    body=disk(0,-1,5.5)|disk(0,7,7)
    return (body&~disk(0,2,2)&~box(-4,8,4,10))|box(-1,-12,1,-5)|box(-2,-15,2,-11,1)
@sym
def fork(): return box(-6,-14,-4,0)|box(4,-14,6,0)|arc(0,0,6,0,180)|box(-1,5,1,14)
@sym
def amp():
    m=frame(-14,-13,14,13,2)|ring(0,3,7)|disk(0,3,2)
    for x in (-10,-5,0,5,10): m|=box(x-1,-10,x+1,-8)
    return m
# ------------------------------------------------------------------ commerce / argent
@sym
def bagplay(): return (box(-12,-5,12,13,2)&~poly([(-3,0),(-3,9),(5,4.5)]))|arc(0,-5,7,180,360)
@sym
def box_():
    return path([(0,-14),(13,-7),(13,7),(0,14),(-13,7),(-13,-7)],closed=True)|path([(-13,-7),(0,0),(13,-7)])|path([(0,0),(0,14)])
@sym
def cube(): return box_()|poly([(0,-14),(13,-7),(0,0),(-13,-7)])
def cart():
    return path([(-14,-12),(-10,-12),(-6,6),(10,6),(13,-6),(-8,-6)])|disk(-4,11,2)|disk(8,11,2)
def truck():
    wh=disk(-8,10,3)|disk(8,10,3)
    body=frame(-14,-10,3,7,1)|path([(3,-4),(9,-4),(13,1),(13,7),(3,7)])
    return (body&~(disk(-8,10,4.6)|disk(8,10,4.6)))|wh
@sym
def tag(): return path([(-13,-13),(0,-13),(13,0),(0,13),(-13,0)],closed=True)|ring(-7,-7,3)
@sym
def card(): return frame(-14,-10,14,10,2)|box(-14,-6,14,-2)|box(-10,3,-4,6)
def wallet():
    return (frame(-13,-9,13,12,2)&~box(5,-1,13,5))|path([(-11,-9),(8,-13),(10,-9)])|(box(5,-1,14,5,1)&~box(8,1,10,3))
@sym
def bank():
    m=poly([(0,-14),(14,-6),(-14,-6)])|box(-14,10,14,13)
    for x in (-9,-3,3,9): m|=box(x-1,-4,x+1,8)
    return m
@sym
def suitcase(): return frame(-13,-7,13,12,2)|frame(-5,-12,5,-5,1)|box(-7,-7,-5,12)|box(5,-7,7,12)
# ------------------------------------------------------------------ transport
@sym
def plane():
    return poly([(0,-14),(2,-12),(2,-4),(13,3),(13,6),(2,2),(2,9),(6,12),(6,14),(0,12),(-6,14),(-6,12),(-2,9),(-2,2),(-13,6),(-13,3),(-2,-4),(-2,-12)])
@sym
def car():
    b=box(-14,-1,14,8,2)&~(disk(-9,3,2)|disk(9,3,2)|box(-4,3,4,5))
    return b|path([(-10,-1),(-7,-10),(7,-10),(10,-1)])|box(-12,8,-8,12)|box(8,8,12,12)
@sym
def taxi(): return car()|box(-4,-15,4,-12)
@sym
def train():
    return frame(-10,-14,10,7,3)|box(-7,-11,7,-3)|box(-7,1,-5,3)|box(5,1,7,3)|seg((-6,9),(-10,14))|seg((6,9),(10,14))
def bike():
    w=ring(-8,7,6.5)|ring(8,7,6.5)
    fr=path([(-8,7),(-2,-3),(5,-3),(8,7)])|path([(-2,-3),(1,7),(-8,7)])|path([(1,7),(5,-3)])
    return w|fr|box(-5,-6,0,-4)|seg((5,-3),(4,-7))|box(2,-8,7,-6)
def scooter():
    return ring(-10,10,4)|ring(10,10,4)|box(-10,9,10,11)|seg((10,10),(6,-12))|box(2,-13,10,-11)
@sym
def rocket():
    b=poly([(0,-14),(5,-8),(5,6),(-5,6),(-5,-8)])&~disk(0,-4,2)
    return b|poly([(-5,0),(-10,7),(-10,9),(-5,6)])|poly([(5,0),(10,7),(10,9),(5,6)])|poly([(-3,8),(3,8),(0,14)])
@sym
def pin(): return (disk(0,-4,10)|poly([(-8.7,1),(8.7,1),(0,14)]))&~disk(0,-4,4)
@sym
def compass(): return ring(0,0,14)|(poly([(0,-11),(4,0),(0,11),(-4,0)])&~disk(0,0,1))
@sym
def target(): return ring(0,0,13)|ring(0,0,8)|disk(0,0,3)|box(-1,-15,1,-11)|box(-1,11,1,15)|box(-15,-1,-11,1)|box(11,-1,15,1)
# ------------------------------------------------------------------ santé / sport / nourriture
@sym
def heart(): return disk(-6,-4,7)|disk(6,-4,7)|poly([(-12.6,-1),(12.6,-1),(0,12.5)])
@sym
def dumbbell(): return box(-14,-4,-12,4)|box(-11,-8,-7,8,1)|box(12,-4,14,4)|box(7,-8,11,8,1)|box(-7,-1,7,1)
def peaks(): return path([(-14,12),(-4,-8),(3,4),(7,-2),(14,12)],closed=True)
@sym
def watch(): return box(-6,-14,6,-10)|box(-6,10,6,14)|frame(-9,-11,9,11,3)|box(-1,-7,1,1)|box(-1,-1,5,1)
@sym
def watchround(): return box(-6,-14,6,-10)|box(-6,10,6,14)|ring(0,0,11)|box(-1,-7,1,1)|box(-1,-1,5,1)
def thermo(): return frame(-3,-14,3,6,3)|box(-1,-7,1,6)|disk(0,8,5.5)|box(5,-11,9,-9)|box(5,-6,8,-4)
@sym
def apple():
    return ((disk(-4,3,9)|disk(4,3,9))&~disk(0,-7,2.5))|box(-1,-13,1,-6)|poly([(1,-10),(7,-14),(9,-12),(3,-9)])
@sym
def moon(): return disk(-1,0,13)&~disk(5,-4,11)
@sym
def burger():
    return (disk(0,-1,13)&(Y<-4))|path([(-12,-1),(-8,-3),(-4,-1),(0,-3),(4,-1),(8,-3),(12,-1)])|box(-13,2,13,6,2)|box(-13,9,13,13,2)
def cutlery():
    f=box(-15,-13,-13,-5)|box(-11,-13,-9,-5)|box(-15,-6,-9,-2,1)|box(-13,-3,-11,13)
    k=poly([(9,-13),(10,-13),(15,-7),(15,1),(9,1)])|box(11,1,13,13)
    return f|k|ring(0,0,7)
def fish(): return (ell(-3,0,10,7)&~disk(-8,-2,1))|poly([(5,0),(14,-7),(14,7)])
@sym
def leaf():  # Global Goals : roue segmentée
    m=ring(0,0,14,w=4)
    for a in range(0,360,30): m&=~seg((0,0),(16*math.cos(math.radians(a+15)),16*math.sin(math.radians(a+15))),0.55)
    return m
@sym
def nocig():
    sl=seg((-9,-9),(9,9))
    cig=(box(-10,-2,6,2)|box(8,-2,10,2))&~seg((-9,-9),(9,9),2.4)
    return ring(0,0,14)|sl|cig
@sym
def drop(): return disk(0,4,9)|poly([(-7.8,-0.5),(0,-14),(7.8,-0.5)])
@sym
def flame():
    out=disk(0,5,9)|poly([(-8.3,2),(0,-14),(8.3,2)]); inn=disk(0,5,7)|poly([(-6.3,3),(0,-10),(6.3,3)])
    return (out&~inn)|disk(0,8,3)|poly([(-2.6,7),(0,1),(2.6,7)])
@sym
def smile(): return ring(0,0,14)|box(-6,-6,-4,-2)|box(4,-6,6,-2)|arc(0,0,9,20,160)
@sym
def joystick(): return box(-12,6,12,13,2)|box(-1,-4,1,6)|disk(0,-8,5)
@sym
def infinity(): return ring(-6.5,0,6.5)|ring(6.5,0,6.5)
@sym
def pushpin():
    return box(-6,-14,6,-11,1)|poly([(-4,-11),(4,-11),(4,-4),(9,1),(9,3),(-9,3),(-9,1),(-4,-4)])|box(-1,3,1,14)
def kanban(): return box(-13,-12,-7,10,1)|box(-3,-12,3,2,1)|box(7,-12,13,6,1)
@sym
def book():
    return path([(0,-9),(-6,-12),(-14,-12),(-14,10),(-6,10),(0,13),(6,10),(14,10),(14,-12),(6,-12)],closed=True)|path([(0,-9),(0,13)])
@sym
def news(): return frame(-14,-13,14,13,1)|box(-10,-9,-2,-1)|box(2,-9,10,-7)|box(2,-3,10,-1)|box(-10,3,10,5)|box(-10,7,10,9)
def rss(): return disk(-9,9,2.5)|arc(-12,12,12,270,360)|arc(-12,12,20,270,360)
@sym
def pencil(): return path([(-4,-14),(4,-14),(4,5),(0,14),(-4,5)],closed=True)|path([(-4,-9),(4,-9)])|path([(-4,5),(4,5)])
@sym
def nib():  # Canva
    return path([(0,14),(-9,1),(-7,-6),(7,-6),(9,1)],closed=True)|box(-1,4,1,14)|disk(0,1,1.5)|box(-6,-13,6,-9,1)
def palette():
    return disk(0,0,14)&~disk(6,7,3)&~disk(-6,-6,2)&~disk(1,-9,2)&~disk(8,-4,2)&~disk(-8,2,2)
def pdf():
    return path([(-10,-14),(4,-14),(10,-8),(10,14),(-10,14)],closed=True)|path([(4,-14),(4,-8),(10,-8)])|box(-1,-5,1,6)|path([(-5,2),(0,7),(5,2)])
def translate():
    return path([(-13,10),(-7,-8),(-1,10)])|path([(-10,4),(-4,4)])|path([(2,-8),(13,-8),(2,10),(13,10)])
@sym
def split():  # tricount
    m=ring(0,0,14)
    for a in (270,30,150): m|=seg((0,0),(13*math.cos(math.radians(a)),13*math.sin(math.radians(a))))
    return m
@sym
def wrench():
    return (disk(0,-8,7)&~box(-2,-16,2,-7))|box(-2,-3,2,14,2)
def weather():
    sun=ring(5,-4,5.5)
    for a in (180,225,270,315,0): sun|=seg((5+7.5*math.cos(math.radians(a)),-4+7.5*math.sin(math.radians(a))),(5+9.5*math.cos(math.radians(a)),-4+9.5*math.sin(math.radians(a))))
    cl=disk(-4,3,6)|disk(-10,6,4)|disk(3,6,4.5)|box(-14,6,7,12,3)
    grown=disk(-4,3,8)|disk(-10,6,6)|disk(3,6,6.5)|box(-16,4,9,14)
    return (sun&~grown)|cl
@sym
def rain():
    return (disk(0,-7,6.5)|disk(-8,-2,4.5)|disk(8,-2,4.5)|box(-12,-3,12,3,3))|box(-8,7,-6,12)|box(-1,7,1,12)|box(6,7,8,12)
@sym
def list_():
    m=Z()
    for y in (-9,0,9): m|=disk(-11,y,2)|box(-6,y-1,13,y+1)
    return m
@sym
def drive(): return path([(0,-13),(13,10),(-13,10)],closed=True)|path([(-6,-1),(6,-1)])|box(-13,12,13,14)
@sym
def guitar():
    body=disk(0,0,6)|disk(0,7,7.5)
    return (body&~disk(0,3,2)&~box(-4,9,4,11))|box(-1,-12,1,-5)|box(-2,-15,2,-11,1)
@sym
def drive(): return path([(0,-13),(13,11),(-13,11)],closed=True)|path([(-6.5,-1),(6.5,-1)])
@sym
def guitar():
    body=disk(0,-1,4.5)|disk(0,7,7.5)
    return (body&~disk(0,3,1.5)&~box(-4,9,4,11))|box(-1,-12,1,-5)|box(-2,-15,2,-11,1)
