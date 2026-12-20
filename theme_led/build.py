import sys, re, unicodedata, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import glyphs as GL
S=4; N=192*S
def k(v): return v*S
M={ # libellé -> glyphe (nom de fonction) ou "T:texte"
"Agenda":"calendar","AGOV Access":"key","Airbnb":"suitcase","anibis":"tag","Appareil photo":"camera",
"Arlo Secure":"eye","Assura":"shieldplus","Astuces":"bulb","Atelier":"wrench","Authenticator":"lock",
"AutoCAD":"T:CAD","Bixby":"T:BX","BlueSecur":"garage","Blur Photo":"blur","Browser":"planet",
"Calculatrice":"calc","Calendrier":"cal31","Camera Assistant":"aperture","Canva":"brush","ChatGPT":"terminal",
"Chrome":"globe","Claude":"asterisk","Cloud":"cloud","Contacts":"person","debiX+":"T:D+","Discord":"headset",
"Docs":"doc","Dott":"scooter","Drive":"drive","DS file":"server","E-Banking":"bank","Edge":"T:E",
"ElevenLabs":"T:11","Endless Paper":"infinity","Enregistreur vocal":"mic","ESTA":"plane","Expert RAW":"T:RAW",
"Facebook":"T:f","Find":"target","Firefox":"flame","Fish Audio":"fish","Ford":"car","Freepik":"T:FP",
"Galaxus":"cart","Galerie":"picture","Gaming Hub":"joystick","Gemini":"star4","GeoGuessr":"compass",
"Global Goals":"leaf","Gmail":"mail","Google Earth":"earth","Google One":"T:1","Google":"search",
"Google Actualités":"news","Google TV":"tvplay","Grok":"T:GROK","GuitarTuna":"fork","HBO Max":"T:HBO",
"Health":"heart","Hevy":"dumbbell","Home":"housewifi","Horloge":"clock","Inpreview":"grid","Instagram":"polaroid",
"KEXP":"radio","LED Icons":"T:LED","Lime":"bike","LinkedIn":"T:in","M365 Copilot":"T:365","Make it Meme":"smile",
"Maps":"pin","MEATER":"thermo","Meet":"video","Members":"people","Mes fichiers":"folder","Messages":"sms",
"Messenger":"chatbolt","MeteoSwiss":"rain","Miamz":"cutlery","Mini Piano Lite":"piano","MISSION CTRL":"rocket",
"Mobile CFF":"train","Muse":"T:MUSE","MusicLab":"eq","My Swisscom":"signal","Météo":"weather","net+":"sim",
"Netflix":"film","News":"rss","Niagara Launcher":"drop","NordVPN":"shield","Notes Keep":"postit","Notes":"notepad",
"Odoo":"T:odoo","one":"card","OneDrive":"cloudup","Outlook":"inbox","Paramètres":"gear","Parkingpay":"T:P",
"ParkMobile":"T:P·M","PayPal":"T:PP","PDF to JPG Converter":"pdf","PENUP":"pencil","Perplexity":"T:PPLX",
"Petit BamBou":"moon","Photos":"pinwheel","PimPay":"T:PIM","Pinterest":"pushpin","Planificateur":"kanban",
"Play Livres":"book","Play Store":"bagplay","PodsBattery":"battery","PREQUEL":"T:PQ","Quitzilla":"nocig",
"Raiffeisen TWINT":"T:TW","RAR":"T:RAR","Reminder":"bell","Reverb":"amp","Revolut":"T:R","Robotaxi":"taxi",
"Saily":"T:eSIM","Samsung Pass":"fingerprint","Samsung Shop":"T:SS","SCRL":"T:SCRL","Shazam":"radar",
"Shop":"truck","Smart Switch":"swap","SmartThings":"nodes","Sonos":"speaker","Spotify":"music","Store":"box",
"Strava":"peaks","Studio création":"palette","Studio":"clapper","Suunto":"watchround","SwissTransfer":"upload",
"Tabs":"guitar","Temu":"T:TEMU","Thomann":"T:T","To Do":"check","Traduction":"translate","tricount":"triangle",
"Tripo AI":"cube","Try Galaxy":"T:TRY","TV":"tv","Téléphone":"phone","Uber Eats":"burger","Uber":"T:UBER",
"UBS Banking":"T:UBS","Vitres C":"window","VivaVidéo":"T:VIVA","Wallet":"wallet","WAZA-AIR":"headphones",
"Waze":"T:WZ","Wearable":"watch","WeNeed":"list_","WhatsApp":"chat","Whicons":"T:WI","YouTube":"play","Yuka":"apple",
}
def mask(spec):
    m=Image.new("L",(N,N),0); d=ImageDraw.Draw(m); g=GL.G(d,N,S)
    if spec.startswith("T:"):
        t=spec[2:]; n=len(t)
        g.text(t,maxw=96 if n>2 else 80,maxh=64 if n<=3 else 46)
    else: getattr(GL,spec)(g)
    return m
def led(m):
    a=np.asarray(m.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(k(1.2))))
    dots=Image.new("L",(N,N),0); d=ImageDraw.Draw(dots); step=k(5); r=k(1.8)
    for y in range(int(step//2),N,int(step)):
        for x in range(int(step//2),N,int(step)):
            if a[y,x]>100: d.ellipse([x-r,y-r,x+r,y+r],fill=255)
    out=Image.new("RGBA",(N,N),(0,0,0,0))
    g=dots.filter(ImageFilter.GaussianBlur(k(8))).point(lambda v:min(255,int(v*1.3)))
    for col,mm in (((255,140,40),g),((255,226,180),dots)):
        l=Image.new("RGBA",(N,N),col+(0,)); l.putalpha(mm); out=Image.alpha_composite(out,l)
    return out.resize((256,256),Image.LANCZOS)
def slug(s):
    s=unicodedata.normalize("NFKD",s).encode("ascii","ignore").decode().lower()
    return "led_"+re.sub(r"[^a-z0-9]+","_",s).strip("_")
apps=[l.split(" | ") for l in open("apps.txt",encoding="utf-8").read().splitlines() if l.strip()]
def sheet(items,fn,cell=150,cols=10,raw=False):
    rows=(len(items)+cols-1)//cols; W=Image.new("RGB",(cols*cell,rows*(cell+22)),(8,8,8)); d=ImageDraw.Draw(W)
    ft=ImageFont.truetype("../fonts/IBMPlexMono-Regular.ttf",12)
    for i,(lab,img) in enumerate(items):
        x=(i%cols)*cell; y=(i//cols)*(cell+22)
        im=img.convert("RGBA").resize((cell-20,cell-20),Image.LANCZOS)
        W.paste(im,(x+10,y+6),im); d.text((x+cell/2,y+cell+4),lab[:20],fill=(170,170,170),font=ft,anchor="mm")
    W.save(fn)
if __name__=="__main__":
    mode=sys.argv[1]
    miss=[a for a,_ in apps if a not in M]; assert not miss, miss
    if mode=="masks":
        sheet([(a,mask(M[a]).resize((192,192))) for a,_ in apps],"masks.png",cell=120,cols=14)
    else:
        import os; os.makedirs("icons",exist_ok=True); items=[]; cache={}
        for a,_ in apps:
            sp=M[a]
            if sp not in cache: cache[sp]=led(mask(sp))
            cache[sp].save("icons/%s.png"%slug(a)); items.append((a,cache[sp]))
        sheet(items,"sheet.png",cell=150,cols=12)
