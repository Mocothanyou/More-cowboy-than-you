import sys,re,unicodedata,numpy as np
sys.path.insert(0,'.')
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import icons as I
from dots import text, X
M={
"Agenda":"calendar","AGOV Access":"key","Airbnb":"suitcase","anibis":"tag","Appareil photo":"camera",
"Arlo Secure":"eye","Assura":"shieldplus","Astuces":"bulb","Atelier":"wrench","Authenticator":"lock",
"AutoCAD":"T:CAD","Bixby":"T:BX","BlueSecur":"garage","Blur Photo":"blur","Browser":"planet",
"Calculatrice":"calc","Calendrier":"cal31","Camera Assistant":"aperture","Canva":"nib","ChatGPT":"terminal",
"Chrome":"globe","Claude":"asterisk","Cloud":"cloud","Contacts":"person","debiX+":"T:D+","Discord":"headset",
"Docs":"doc","Dott":"scooter","Drive":"drive","DS file":"server","E-Banking":"bank","Edge":"T:E",
"ElevenLabs":"T:11","Endless Paper":"infinity","Enregistreur vocal":"mic","ESTA":"plane","Expert RAW":"T:RAW",
"Facebook":"T:F","Find":"target","Firefox":"flame","Fish Audio":"fish","Ford":"car","Freepik":"T:FP",
"Galaxus":"cart","Galerie":"picture","Gaming Hub":"joystick","Gemini":"star4","GeoGuessr":"compass",
"Global Goals":"leaf","Gmail":"mail","Google Earth":"earth","Google One":"T:1","Google":"search",
"Google Actualités":"news","Google TV":"tvplay","Grok":"T:GROK","GuitarTuna":"fork","HBO Max":"T:HBO",
"Health":"heart","Hevy":"dumbbell","Home":"housewifi","Horloge":"clock","Inpreview":"grid","Instagram":"polaroid",
"KEXP":"radio","LED Icons":"T:LED","Lime":"bike","LinkedIn":"T:IN","M365 Copilot":"T:365","Make it Meme":"smile",
"Maps":"pin","MEATER":"thermo","Meet":"video","Members":"people","Mes fichiers":"folder","Messages":"sms",
"Messenger":"chatbolt","MeteoSwiss":"rain","Miamz":"cutlery","Mini Piano Lite":"piano","MISSION CTRL":"rocket",
"Mobile CFF":"train","Muse":"T:MUSE","MusicLab":"eq","My Swisscom":"signal","Météo":"weather","net+":"sim",
"Netflix":"film","News":"rss","Niagara Launcher":"drop","NordVPN":"shield","Notes Keep":"postit","Notes":"notepad",
"Odoo":"T:ODOO","one":"card","OneDrive":"cloudup","Outlook":"inbox","Paramètres":"gear","Parkingpay":"T:P",
"ParkMobile":"T:PM","PayPal":"T:PP","PDF to JPG Converter":"pdf","PENUP":"pencil","Perplexity":"T:PPLX",
"Petit BamBou":"moon","Photos":"pinwheel","PimPay":"T:PIM","Pinterest":"pushpin","Planificateur":"kanban",
"Play Livres":"book","Play Store":"bagplay","PodsBattery":"battery","PREQUEL":"T:PQ","Quitzilla":"nocig",
"Raiffeisen TWINT":"T:TW","RAR":"T:RAR","Reminder":"bell","Reverb":"amp","Revolut":"T:R","Robotaxi":"taxi",
"Saily":"T:ESIM","Samsung Pass":"fingerprint","Samsung Shop":"T:SS","SCRL":"T:SCRL","Shazam":"radar",
"Shop":"truck","Smart Switch":"swap","SmartThings":"nodes","Sonos":"speaker","Spotify":"music","Store":"box_",
"Strava":"peaks","Studio création":"palette","Studio":"clapper","Suunto":"watchround","SwissTransfer":"upload",
"Tabs":"guitar","Temu":"T:TEMU","Thomann":"T:T","To Do":"check","Traduction":"translate","tricount":"split",
"Tripo AI":"cube","Try Galaxy":"T:TRY","TV":"tv","Téléphone":"phone","Uber Eats":"burger","Uber":"T:UBER",
"UBS Banking":"T:UBS","Vitres C":"window","VivaVidéo":"T:VIVA","Wallet":"wallet","WAZA-AIR":"headphones",
"Waze":"T:WZ","Wearable":"watch","WeNeed":"list_","WhatsApp":"chat","Whicons":"T:WI","YouTube":"play","Yuka":"apple",
}
def grid(spec): return text(spec[2:]) if spec.startswith("T:") else getattr(I,spec)()
P=8; SS=4  # 32 LED x 8 px = 256 px
def render(g):
    N=256*SS; dots=Image.new("L",(N,N),0); d=ImageDraw.Draw(dots); r=2.9*SS
    for i,j in zip(*np.nonzero(g)):
        cx=(j+0.5)*P*SS; cy=(i+0.5)*P*SS; d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=255)
    out=Image.new("RGBA",(N,N),(0,0,0,0))
    glow=dots.filter(ImageFilter.GaussianBlur(7*SS)).point(lambda v:min(255,int(v*1.25)))
    for col,mm in (((255,140,40),glow),((255,226,180),dots)):
        l=Image.new("RGBA",(N,N),col+(0,)); l.putalpha(mm); out=Image.alpha_composite(out,l)
    return out.resize((256,256),Image.LANCZOS)
def slug(s):
    s=unicodedata.normalize("NFKD",s).encode("ascii","ignore").decode().lower()
    return "led_"+re.sub(r"[^a-z0-9]+","_",s).strip("_")
apps=[l.split(" | ") for l in open("../full/apps.txt",encoding="utf-8").read().splitlines() if l.strip()]
def sheet(items,fn,cell=150,cols=12):
    rows=(len(items)+cols-1)//cols; W=Image.new("RGB",(cols*cell,rows*(cell+22)),(8,8,8)); d=ImageDraw.Draw(W)
    ft=ImageFont.truetype("../fonts/IBMPlexMono-Regular.ttf",12)
    for i,(lab,img) in enumerate(items):
        x=(i%cols)*cell; y=(i//cols)*(cell+22)
        im=img.resize((cell-14,cell-14),Image.LANCZOS); W.paste(im,(x+7,y+4),im)
        d.text((x+cell/2,y+cell+4),lab[:20],fill=(170,170,170),font=ft,anchor="mm")
    W.save(fn)
if __name__=="__main__":
    import os; os.makedirs("icons",exist_ok=True)
    assert not [a for a,_ in apps if a not in M]
    bad=[]; cache={}; items=[]
    for a,_ in apps:
        sp=M[a]
        if sp not in cache:
            g=grid(sp)
            if sp in I.SYM and not (g==g[:,::-1]).all(): bad.append(sp)
            if g[0].any() or g[-1].any() or g[:,0].any() or g[:,-1].any(): bad.append(sp+"(bord)")
            cache[sp]=render(g)
        cache[sp].save("icons/%s.png"%slug(a)); items.append((a,cache[sp]))
    print("ASYM/BORD:",bad)
    sheet(items,"sheet.png")
