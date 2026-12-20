# Fond Apollo : voile sombre + flou léger derrière l'horloge, les apps et l'index A-Z.
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
W,H=1440,3120
im=Image.open("original.jpg").convert("RGB").resize((W,H),Image.LANCZOS)
im=im.filter(ImageFilter.UnsharpMask(2,60,2))
a=np.asarray(im).astype(np.float32)/255
y=np.linspace(0,1,H)[:,None]; x=np.linspace(0,1,W)[None,:]
def ss(e0,e1,v): t=np.clip((v-e0)/(e1-e0),0,1); return t*t*(3-2*t)
# zone gauche : horloge (y≈0.25) jusqu'à la dernière app (y≈0.75)
band=ss(0.19,0.27,y)*(1-ss(0.72,0.82,y))
left=band*(1-ss(0.30,0.78,x))
# index alphabétique à droite
right=ss(0.34,0.40,y)*(1-ss(0.90,0.96,y))*ss(0.80,0.97,x)
m=np.clip(np.maximum(left*0.9,right*0.7),0,1)[...,None]
blur=np.asarray(im.filter(ImageFilter.GaussianBlur(18))).astype(np.float32)/255
a=a*(1-0.55*m)+blur*(0.55*m)                      # flou "verre dépoli"
a=a**(1+0.6*m)                                     # compresse les hautes lumières
a=a*(1-0.72*m)                                     # voile noir
a=a*0.9                                            # léger assombrissement global
# vignette douce
vx=(x-0.5)*2; vy=(y-0.5)*2; a*= (1-0.25*np.clip(vx**2*0.5+vy**2*0.35,0,1))[...,None]
out=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
out=ImageEnhance.Contrast(out).enhance(1.04)
out.save("fond_apollo.jpg",quality=95)
# aperçu avant/après côte à côte
o=Image.open("original.jpg").resize((540,1170)); n=out.resize((540,1170))
p=Image.new("RGB",(1100,1170),(0,0,0)); p.paste(o,(0,0)); p.paste(n,(560,0)); p.save("avant_apres.jpg",quality=88)
