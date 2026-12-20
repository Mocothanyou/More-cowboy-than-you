# Moteur LED v4 : chaque icône est une matrice exacte de 32x32 LED.
# Coordonnées en "LED" : centre = (0,0), LED aux demi-entiers (-15.5 … 15.5), y vers le bas.
# Les formes sont des champs de distance évalués au centre des LED -> symétrie mathématiquement exacte.
import numpy as np, math
n=32; E=1e-6
c=np.arange(n)-15.5; X,Y=np.meshgrid(c,c)
def Z(): return np.zeros((n,n),bool)
def seg(a,b,w=1.0):
    ax,ay=a; bx,by=b; dx,dy=bx-ax,by-ay; L=dx*dx+dy*dy
    t=np.clip(((X-ax)*dx+(Y-ay)*dy)/L,0,1) if L else 0
    return np.hypot(X-ax-t*dx,Y-ay-t*dy)<=w+E
def path(pts,w=1.0,closed=False):
    m=Z(); P=list(pts)+([pts[0]] if closed else [])
    for a,b in zip(P,P[1:]): m|=seg(a,b,w)
    return m
def disk(cx,cy,r): return np.hypot(X-cx,Y-cy)<=r+E
def ring(cx,cy,r,w=2): d=np.hypot(X-cx,Y-cy); return (d<=r+E)&(d>r-w+E)
def ang(cx,cy,a0,a1):
    a=np.degrees(np.arctan2(Y-cy,X-cx))%360; a0%=360; a1%=360
    return ((a>=a0-E)&(a<=a1+E)) if a0<=a1 else ((a>=a0-E)|(a<=a1+E))
def arc(cx,cy,r,a0,a1,w=2): return ring(cx,cy,r,w)&ang(cx,cy,a0,a1)
def box(x0,y0,x1,y1,r=0):
    cx,cy=(x0+x1)/2,(y0+y1)/2; hx,hy=(x1-x0)/2,(y1-y0)/2
    qx=np.abs(X-cx)-(hx-r); qy=np.abs(Y-cy)-(hy-r)
    d=np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r
    return d<0
def frame(x0,y0,x1,y1,r=0,w=2): return box(x0,y0,x1,y1,r)&~box(x0+w,y0+w,x1-w,y1-w,max(r-w,0))
def ell(cx,cy,rx,ry): return ((X-cx)/rx)**2+((Y-cy)/ry)**2<=1+E
def poly(pts):
    m=Z(); P=list(pts)
    for (x0,y0),(x1,y1) in zip(P,P[1:]+P[:1]):
        cond=((y0>Y)!=(y1>Y))
        with np.errstate(divide='ignore',invalid='ignore'):
            xi=x0+(Y-y0)*(x1-x0)/((y1-y0) if y1!=y0 else 1e-12)
        m^=cond&(X<xi)
    return m|path(P,w=1e-3,closed=True)
def mirror_pts(q):  # points du quadrant -> symétrie 4 axes
    s=set()
    for x,y in q:
        for sx in (1,-1):
            for sy in (1,-1): s.add((sx*x,sy*y))
    return s
# ------------------------------------------------ police matricielle (2 LED par pixel)
F={
'A':[".XX.","X..X","X..X","XXXX","X..X","X..X","X..X"],
'B':["XXX.","X..X","X..X","XXX.","X..X","X..X","XXX."],
'C':[".XXX","X...","X...","X...","X...","X...",".XXX"],
'D':["XXX.","X..X","X..X","X..X","X..X","X..X","XXX."],
'E':["XXXX","X...","X...","XXX.","X...","X...","XXXX"],
'F':["XXXX","X...","X...","XXX.","X...","X...","X..."],
'G':[".XXX","X...","X...","X.XX","X..X","X..X",".XXX"],
'H':["X..X","X..X","X..X","XXXX","X..X","X..X","X..X"],
'I':["XXX",".X.",".X.",".X.",".X.",".X.","XXX"],
'K':["X..X","X..X","X.X.","XX..","X.X.","X..X","X..X"],
'L':["X...","X...","X...","X...","X...","X...","XXXX"],
'M':["X...X","XX.XX","X.X.X","X...X","X...X","X...X","X...X"],
'N':["X..X","XX.X","XX.X","X.XX","X.XX","X..X","X..X"],
'O':[".XX.","X..X","X..X","X..X","X..X","X..X",".XX."],
'P':["XXX.","X..X","X..X","XXX.","X...","X...","X..."],
'Q':[".XX.","X..X","X..X","X..X","X.XX",".XX.","...X"],
'R':["XXX.","X..X","X..X","XXX.","X.X.","X..X","X..X"],
'S':[".XXX","X...","X...",".XX.","...X","...X","XXX."],
'T':["XXXXX","..X..","..X..","..X..","..X..","..X..","..X.."],
'U':["X..X","X..X","X..X","X..X","X..X","X..X",".XX."],
'V':["X...X","X...X","X...X",".X.X.",".X.X.","..X..","..X.."],
'W':["X...X","X...X","X...X","X.X.X","X.X.X","XX.XX","X...X"],
'X':["X...X","X...X",".X.X.","..X..",".X.X.","X...X","X...X"],
'Y':["X...X","X...X",".X.X.","..X..","..X..","..X..","..X.."],
'Z':["XXXX","...X","...X","..X.",".X..","X...","XXXX"],
'1':[".X.","XX.",".X.",".X.",".X.",".X.","XXX"],
'3':["XXX.","...X","...X",".XX.","...X","...X","XXX."],
'5':["XXXX","X...","XXX.","...X","...X","...X","XXX."],
'6':[".XX.","X...","X...","XXX.","X..X","X..X",".XX."],
'+':[".....","..X..","..X..","XXXXX","..X..","..X..","....."],
}
def textrow(s,y0):
    m=Z(); gap=2 if sum(len(F[ch][0]) for ch in s)*2+2*(len(s)-1)<=30 else 1
    W=sum(len(F[ch][0]) for ch in s)*2+gap*(len(s)-1); x=-W//2
    for ch in s:
        g=F[ch]
        for r,row in enumerate(g):
            for k,v in enumerate(row):
                if v=="X": m|=box(x+2*k,y0+2*r,x+2*k+2,y0+2*r+2)
        x+=2*len(g[0])+gap
    return m
def text(s):
    if len(s)<=3: return textrow(s,-7)
    return textrow(s[:2],-15)|textrow(s[2:],1)
