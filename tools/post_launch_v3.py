from nexo_v3 import *
import os
OUT="/home/claude/neco-media/ig/launch-v3"; os.makedirs(OUT,exist_ok=True)
N=6; S=[]
HF=lambda s=92: font("InterDisplay-ExtraBold.otf",s)
# 1 cover
img=background(3,(420,560,1250)); d=ImageDraw.Draw(img); header(d,0,N)
y=chip(d,M,200,"Pro trenéry a týmy")+36
y=block(d,"Trenér pošle trénink do skupiny.",HF(84),M,y,W-2*M,SILVER,lh=1.05)+16
y=grad_text(img,(M,y),"Kdo ho opravdu udělá?",HF(84),BLUE_L,(170,190,255))
img=place(img,phone("today.jpg",500),470,630,angle=-8)
d=ImageDraw.Draw(img)
d.text((M,H-140),"Posuň",font=font("Inter-SemiBold.otf",30),fill=MUTED)
d.line([(M+108,H-122),(M+200,H-122)],fill=MUTED,width=3);d.polygon([(M+200,H-132),(M+216,H-122),(M+200,H-112)],fill=MUTED)
S.append(img)
# 2 problem: chat
img=background(5,(-300,700,1100)); d=ImageDraw.Draw(img); header(d,1,N)
y=block(d,"Většinou nikdo neví.",HF(),M,190,W-2*M,SILVER)+40
img,y=chat_bubble(img,M,y,"Zítra každý 3x20 dřepů a 3x15 kliků. Bez výmluv!",me=True,name="Trenér"); y+=26
img,y=chat_bubble(img,M,y,"jasně",name="Petr"); y+=20
img,y=chat_bubble(img,M,y,"ok",name="Honza"); y+=20
d=ImageDraw.Draw(img)
d.text((M+6,y+4),"Viděno 18 lidmi",font=font("Inter-Medium.otf",28),fill=MUTED)
y=block(d,"Na tréninku všichni kývou, že jo.",font("InterDisplay-Bold.otf",50),M,y+70,W-2*M,BLUE_L)
S.append(img)
# 3 solution steps
img=background(8,(-200,600,1000)); d=ImageDraw.Draw(img); header(d,2,N)
y=grad_text(img,(M,200),"Nexo to mění.",HF(),SILVER,BLUE_L)+50
for num,a,b in [("01","Trenér zadá","trénink celému týmu nebo jednomu hráči"),("02","Hráč splní","a odškrtne ho přímo v mobilu"),("03","Trenér vidí","kdo ho opravdu udělal")]:
    img=glass(img,(M,y,W-M,y+210),radius=36,alpha=18,edge=90); d=ImageDraw.Draw(img)
    d.text((M+36,y+50),num,font=font("InterDisplay-ExtraBold.otf",96),fill=BLUE_L)
    d.text((M+210,y+50),a,font=font("InterDisplay-Bold.otf",52),fill=SILVER)
    d.text((M+210,y+120),b,font=font("Inter-Medium.otf",33),fill=BODY)
    y+=236
S.append(img)
# 4 library
img=background(12,(-250,300,900)); d=ImageDraw.Draw(img); header(d,3,N)
y=block(d,"Skoro 600 cviků.",HF(86),M,190,W-2*M,SILVER)+4
y=block(d,"Posilovna, venku i 29 sportů. Hráč nemusí nic vymýšlet.",font("Inter-Medium.otf",38),M,y+10,620,BODY,lh=1.25)
img=place(img,phone("library.jpg",470),470,520,angle=7)
img=callout(img,M,760,"202","cviků v posilovně")
img=callout(img,M,920,"324","pro sportovní trénink")
img=callout(img,M,1080,"68","venku")
S.append(img)
# 5 cta
img=background(4,(380,700,1100)); d=ImageDraw.Draw(img); header(d,4,N)
img=place(img,phone("builder.jpg",430),560,300,angle=-7)
d=ImageDraw.Draw(img)
y=grad_text(img,(M,250),"Hledáme první sportovní tým.",HF(80),SILVER,BLUE_L,maxw=520)+40
y=block(d,"Vyzkoušejte Nexo zdarma do konce sezóny.",font("Inter-Medium.otf",38),M,y,470,BODY,lh=1.25)+20
y=block(d,"Všechno nastavíme za vás.",font("Inter-Medium.otf",38),M,y,470,BODY,lh=1.25)+50
d.rounded_rectangle([M,y,M+430,y+96],radius=48,fill=(223,227,234))
d.text((M+44,y+24),"Napište nám do DM",font=font("Inter-SemiBold.otf",38),fill=(18,20,24))
S.append(img)
S.append(install_slide(5,N))
for i,s in enumerate(S,1): s.save(f"{OUT}/{i}.jpg",quality=92)
from PIL import Image
ims=[s.resize((360,450)) for s in S]
c=Image.new('RGB',(370*len(S),450),(255,255,255))
for i,im in enumerate(ims): c.paste(im,(i*370,0))
c.save('/tmp/l3.png')
