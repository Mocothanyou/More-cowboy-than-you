from PIL import Image, ImageDraw, ImageFilter
import numpy as np, math, os
# Pack « Points LED » – pictogrammes formés de points ambre, sans fond.
S=4; U=192; N=U*S; C=N/2
def k(v): return v*S
OUT="/home/user/More-cowboy-than-you/theme_led/icons"; SIZE=256
LW=k(9)
# ---------- pictogrammes (unités sur une boîte ~100 centrée, facteur f) ----------
f=1.15*S
def P(x,y): return (C+x*f,C+y*f)
def B(x0,y0,x1,y1): return [C+x0*f,C+y0*f,C+x1*f,C+y1*f]
def phone(d):
    r=52*f; ax,ay=P(22,-30); d.arc([ax-r,ay-r,ax+r,ay+r],92,178,fill=255,width=int(LW*1.5))
    d.rounded_rectangle(B(-40,-44,-14,-18),radius=7*f,fill=255); d.rounded_rectangle(B(8,8,34,34),radius=7*f,fill=255)
def camera(d):
    d.rounded_rectangle(B(-42,-22,42,32),radius=8*f,outline=255,width=LW)
    d.line([P(-18,-22),P(-12,-34),P(12,-34),P(18,-22)],fill=255,width=LW)
    d.ellipse(B(-17,-12,17,22),outline=255,width=LW)
def music(d):
    for x in (-22,22):
        d.ellipse(B(x-15,17,x+3,33),fill=255); d.rectangle(B(x-1,-30,x+3,26),fill=255)
    d.polygon([P(-23,-30),P(25,-40),P(25,-27),P(-23,-18)],fill=255)
def chat(d):
    d.rounded_rectangle(B(-40,-32,40,18),radius=10*f,outline=255,width=LW)
    d.line([P(-22,18),P(-28,36),P(-4,18)],fill=255,width=LW)
    for x in (-18,0,18): d.ellipse(B(x-5,-12,x+5,-2),fill=255)
def sms(d):
    d.rounded_rectangle(B(-40,-34,40,20),radius=10*f,outline=255,width=LW)
    d.polygon([P(18,18),P(32,36),P(32,18)],fill=255)
    for y in (-16,0): d.line([P(-24,y),P(24 if y<0 else 8,y)],fill=255,width=LW)
def terminal(d):
    d.rounded_rectangle(B(-44,-36,44,34),radius=6*f,outline=255,width=LW)
    d.line([P(-28,-12),P(-12,0),P(-28,12)],fill=255,width=LW)
    d.line([P(-2,14),P(24,14)],fill=255,width=LW)
def gear(d):
    for a in range(0,360,45):
        t=math.radians(a); d.line([P(30*math.cos(t),30*math.sin(t)),P(44*math.cos(t),44*math.sin(t))],fill=255,width=int(LW*1.4))
    d.ellipse(B(-32,-32,32,32),outline=255,width=int(LW*1.2)); d.ellipse(B(-10,-10,10,10),fill=255)
def globe(d):
    d.ellipse(B(-42,-42,42,42),outline=255,width=LW); d.ellipse(B(-18,-42,18,42),outline=255,width=LW)
    d.line([P(-42,0),P(42,0)],fill=255,width=LW)
def mail(d):
    d.rectangle(B(-44,-28,44,30),outline=255,width=LW); d.line([P(-44,-28),P(0,6),P(44,-28)],fill=255,width=LW)
def pin(d):
    d.pieslice(B(-30,-46,30,14),180,360,fill=255); d.polygon([P(-30,-16),P(30,-16),P(0,44)],fill=255)
    d.ellipse(B(-11,-27,11,-5),fill=0)
def play(d):
    d.rounded_rectangle(B(-46,-32,46,32),radius=14*f,outline=255,width=LW); d.polygon([P(-12,-16),P(-12,16),P(18,0)],fill=255)
def drive(d):
    d.polygon([P(-16,-38),P(16,-38),P(46,16),P(30,40),P(-30,40),P(-46,16)],outline=255,width=LW)
    d.line([P(-16,-38),P(14,16),P(46,16)],fill=255,width=LW)
def video(d):
    d.rounded_rectangle(B(-46,-26,18,28),radius=8*f,outline=255,width=LW); d.polygon([P(22,0),P(46,-20),P(46,22)],fill=255)
def picture(d):
    d.rectangle(B(-44,-34,44,34),outline=255,width=LW); d.polygon([P(-38,28),P(-10,-6),P(10,16),P(22,4),P(38,28)],fill=255)
    d.ellipse(B(16,-24,30,-10),fill=255)
def clock(d):
    d.ellipse(B(-42,-42,42,42),outline=255,width=LW); d.line([P(0,-26),P(0,0),P(20,12)],fill=255,width=LW)
def weather(d):
    d.ellipse(B(-6,-40,30,-4),outline=255,width=LW)
    for a in range(-150,60,40):
        t=math.radians(a); d.line([P(12+24*math.cos(t),-22+24*math.sin(t)),P(12+32*math.cos(t),-22+32*math.sin(t))],fill=255,width=int(LW*0.8))
    d.rounded_rectangle(B(-44,0,30,34),radius=16*f,fill=255); d.ellipse(B(-26,-18,6,14),fill=255)
def search(d):
    d.ellipse(B(-40,-40,14,14),outline=255,width=int(LW*1.2)); d.line([P(8,8),P(40,40)],fill=255,width=int(LW*1.6))
def calendar(d):
    d.rectangle(B(-42,-30,42,40),outline=255,width=LW); d.rectangle(B(-42,-30,42,-12),fill=255)
    for x in (-22,22): d.line([P(x,-42),P(x,-24)],fill=255,width=LW)
    for (x,y) in [(-22,4),(0,4),(22,4),(-22,24),(0,24)]: d.rectangle(B(x-5,y-5,x+5,y+5),fill=255)
def bag(d):
    d.polygon([P(-38,-14),P(38,-14),P(32,42),P(-32,42)],outline=255,width=LW); d.arc(B(-20,-44,20,-4),180,360,fill=255,width=LW)
    d.polygon([P(-8,6),P(-8,28),P(12,17)],fill=255)
def polaroid(d):
    d.rounded_rectangle(B(-40,-40,40,40),radius=14*f,outline=255,width=LW); d.ellipse(B(-18,-18,18,18),outline=255,width=LW)
    d.ellipse(B(20,-30,28,-22),fill=255)
def radar(d):
    for r in (10,26,42): d.arc(B(-r,-r,r,r),200,340,fill=255,width=LW); d.arc(B(-r,-r,r,r),20,160,fill=255,width=LW)
    d.ellipse(B(-6,-6,6,6),fill=255)
def person(d):
    d.ellipse(B(-18,-44,18,-8),fill=255); d.pieslice(B(-40,-2,40,78),180,360,fill=255)
def calc(d):
    d.rounded_rectangle(B(-34,-44,34,44),radius=6*f,outline=255,width=LW); d.rectangle(B(-22,-32,22,-14),fill=255)
    for y in (2,24):
        for x in (-16,0,16): d.rectangle(B(x-5,y-5,x+5,y+5),fill=255)
def notes(d):
    d.polygon([P(-34,-44),P(18,-44),P(34,-28),P(34,44),P(-34,44)],outline=255,width=LW)
    for y in (-18,0,18): d.line([P(-20,y),P(20,y)],fill=255,width=LW)
def folder(d):
    d.polygon([P(-44,-32),P(-12,-32),P(-4,-22),P(44,-22),P(44,34),P(-44,34)],outline=255,width=LW); d.line([P(-44,-10),P(44,-10)],fill=255,width=LW)
def card(d):
    d.rounded_rectangle(B(-46,-30,46,32),radius=6*f,outline=255,width=LW); d.rectangle(B(-46,-16,46,-4),fill=255); d.rectangle(B(-32,14,-6,20),fill=255)
def chart(d):
    d.line([P(-44,-40),P(-44,40),P(44,40)],fill=255,width=LW)
    d.line([P(-32,22),P(-10,-2),P(8,12),P(40,-30)],fill=255,width=LW); d.polygon([P(40,-38),P(46,-24),P(30,-26)],fill=255)
def mic(d):
    d.rounded_rectangle(B(-14,-44,14,10),radius=14*f,fill=255); d.arc(B(-30,-20,30,30),0,180,fill=255,width=LW); d.line([P(0,30),P(0,44)],fill=255,width=LW)
def heart(d):
    d.ellipse(B(-42,-34,2,10),fill=255); d.ellipse(B(-2,-34,42,10),fill=255); d.polygon([P(-40,-4),P(40,-4),P(0,40)],fill=255)
# ---------- rendu LED ----------
AMB_GLOW=(255,140,40); DOT=(255,226,180)
def led(fn):
    m=Image.new("L",(N,N),0); fn(ImageDraw.Draw(m))
    a=np.asarray(m.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(k(2))))
    dots=Image.new("L",(N,N),0); d=ImageDraw.Draw(dots); step=k(5); r=k(1.8)
    for y in range(int(step//2),N,int(step)):
        for x in range(int(step//2),N,int(step)):
            if a[y,x]>100: d.ellipse([x-r,y-r,x+r,y+r],fill=255)
    out=Image.new("RGBA",(N,N),(0,0,0,0))
    g=dots.filter(ImageFilter.GaussianBlur(k(8))).point(lambda v:min(255,int(v*1.3)))
    for col,mm in ((AMB_GLOW,g),(DOT,dots)):
        l=Image.new("RGBA",(N,N),col+(0,)); l.putalpha(mm); out=Image.alpha_composite(out,l)
    return out.resize((SIZE,SIZE),Image.LANCZOS)
ICONS={  # nom -> (pictogramme, [composants Android])
 "telephone":(phone,["com.samsung.android.dialer/com.samsung.android.dialer.DialtactsActivity","com.samsung.android.app.telephonyui/com.samsung.android.app.telephonyui.phoneui.PhoneActivity","com.google.android.dialer/com.google.android.dialer.extensions.GoogleDialtactsActivity"]),
 "appareil_photo":(camera,["com.sec.android.app.camera/com.sec.android.app.camera.Camera"]),
 "musique":(music,["com.spotify.music/com.spotify.music.MainActivity"]),
 "whatsapp":(chat,["com.whatsapp/com.whatsapp.Main","com.whatsapp/com.whatsapp.home.ui.HomeActivity"]),
 "chatgpt":(terminal,["com.openai.chatgpt/com.openai.chatgpt.MainActivity"]),
 "sms":(sms,["com.samsung.android.messaging/com.android.mms.ui.ConversationComposer","com.google.android.apps.messaging/com.google.android.apps.messaging.ui.ConversationListActivity"]),
 "parametres":(gear,["com.android.settings/com.android.settings.Settings"]),
 "chrome":(globe,["com.android.chrome/com.google.android.apps.chrome.Main","com.sec.android.app.sbrowser/com.sec.android.app.sbrowser.SBrowserMainActivity"]),
 "gmail":(mail,["com.google.android.gm/com.google.android.gm.ConversationListActivityGmail"]),
 "maps":(pin,["com.google.android.apps.maps/com.google.android.maps.MapsActivity"]),
 "youtube":(play,["com.google.android.youtube/com.google.android.youtube.app.honeycomb.Shell$HomeActivity"]),
 "drive":(drive,["com.google.android.apps.docs/com.google.android.apps.docs.app.NewMainProxyActivity"]),
 "meet":(video,["com.google.android.apps.tachyon/com.google.android.apps.tachyon.MainActivity"]),
 "photos":(picture,["com.google.android.apps.photos/com.google.android.apps.photos.home.HomeActivity","com.sec.android.gallery3d/com.samsung.android.gallery.app.activity.GalleryActivity"]),
 "horloge":(clock,["com.sec.android.app.clockpackage/com.sec.android.app.clockpackage.ClockPackage","com.google.android.deskclock/com.android.deskclock.DeskClock"]),
 "meteo":(weather,["com.sec.android.daemonapp/com.sec.android.daemonapp.app.MainActivity"]),
 "google":(search,["com.google.android.googlequicksearchbox/com.google.android.googlequicksearchbox.SearchActivity"]),
 "calendrier":(calendar,["com.samsung.android.calendar/com.samsung.android.app.calendar.activity.MainActivity","com.google.android.calendar/com.android.calendar.AllInOneCalendarActivity"]),
 "store":(bag,["com.android.vending/com.android.vending.AssetBrowserActivity","com.sec.android.app.samsungapps/com.sec.android.app.samsungapps.SamsungAppsMainActivity"]),
 "instagram":(polaroid,["com.instagram.android/com.instagram.mainactivity.LauncherActivity","com.instagram.android/com.instagram.mainactivity.MainActivity"]),
 "shazam":(radar,["com.shazam.android/com.shazam.android.activities.SplashActivity","com.shazam.android/com.shazam.android.activities.MainActivity"]),
 "contacts":(person,["com.samsung.android.app.contacts/com.samsung.android.contacts.contactslist.PeopleActivity"]),
 "calculatrice":(calc,["com.sec.android.app.popupcalculator/com.sec.android.app.popupcalculator.Calculator"]),
 "notes":(notes,["com.samsung.android.app.notes/com.samsung.android.app.notes.memolist.MemoListActivity","com.google.android.keep/com.google.android.keep.activities.BrowseActivity"]),
 "fichiers":(folder,["com.sec.android.app.myfiles/com.sec.android.app.myfiles.external.ui.MainActivity"]),
 "banque":(card,[]), "bourse":(chart,[]), "dictaphone":(mic,["com.sec.android.app.voicenotes/com.sec.android.app.voicenotes.VoiceNoteMainActivity"]), "sante":(heart,["com.sec.android.app.shealth/com.samsung.android.app.shealth.home.HomeDashboardActivity"]),
}
if __name__=="__main__":
    os.makedirs(OUT,exist_ok=True)
    imgs={}
    for n,(fn,_) in ICONS.items():
        imgs[n]=led(fn); imgs[n].save(f"{OUT}/{n}.png")
    # planche
    from PIL import ImageFont
    cols=5; cell=216; rows=math.ceil(len(imgs)/cols)
    sheet=Image.new("RGB",(cols*cell,rows*cell+90),(8,8,10)); sd=ImageDraw.Draw(sheet)
    fT=ImageFont.truetype("fonts/Oswald%5Bwght%5D.ttf",40); fT.set_variation_by_axes([600])
    fL=ImageFont.truetype("fonts/IBMPlexMono-Regular.ttf",15)
    sd.text((sheet.width/2,45),"PACK POINTS LED",font=fT,fill=(255,226,180),anchor="mm")
    for j,(n,im) in enumerate(imgs.items()):
        x=(j%cols)*cell; y=90+(j//cols)*cell; s=im.resize((150,150),Image.LANCZOS)
        sheet.paste(s,(x+33,y+10),s); sd.text((x+cell/2,y+180),n.upper(),font=fL,fill=(150,130,100),anchor="mm")
    sheet.save("/home/user/More-cowboy-than-you/theme_led/apercu_pack.png"); print(len(imgs),"icônes")
