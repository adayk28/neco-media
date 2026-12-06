from nexo_v3 import *
import os
OUT="/home/claude/neco-media/ig/solo-v3"; os.makedirs(OUT,exist_ok=True)
N=7; S=[]
HF=lambda s=88: font("InterDisplay-ExtraBold.otf",s)
SUB=lambda: font("Inter-Medium.otf",38)
# 1 cover
img=background(21,(450,600,1200)); d=ImageDraw.Draw(img); header(d,0,N)
y=chip(d,M,200,"Pro každého, kdo trénuje")+36
y=block(d,"Trénuješ sám?",HF(96),M,y,W-2*M,SILVER,lh=1.05)+10
y=grad_text(img,(M,y),"Nexo je i pro tebe.",HF(96),BLUE_L,(170,190,255))
img=place(img,phone("newsession.jpg",480),500,560,angle=-8)
d=ImageDraw.Draw(img)
d.text((M,H-140),"Posuň",font=font("Inter-SemiBold.otf",30),fill=MUTED)
d.line([(M+108,H-122),(M+200,H-122)],fill=MUTED,width=3);d.polygon([(M+200,H-132),(M+216,H-122),(M+200,H-112)],fill=MUTED)
S.append(img)
# 2 build
img=background(22,(-250,300,900)); d=ImageDraw.Draw(img); header(d,1,N)
y=block(d,"Postav si trénink za minutu.",HF(),M,190,W-2*M,SILVER,lh=1.05)
y=block(d,"Vyber partii, ťukni na cvik a je to.",SUB(),M,y+20,760,BODY,lh=1.25)
img=place(img,phone("selected.jpg",470),480,500,angle=7)
img=callout(img,M,720,"15","partií v posilovně")
img=callout(img,M,880,"Filtr","podle vybavení")
S.append(img)
# 3 log
img=background(23,(380,700,1100)); d=ImageDraw.Draw(img); header(d,2,N)
y=block(d,"Zapiš, co jsi opravdu udělal.",HF(),M,190,W-2*M,SILVER,lh=1.05)
img=place(img,phone("builder.jpg",470),110,520,angle=-6)
img=callout(img,560,700,"4 × 8 × 80 kg","série, opakování, kila")
img=callout(img,600,880,"12 km · 60 min","běh, kolo, plavání")
S.append(img)
# 4 plan
img=background(24,(-200,500,1000)); d=ImageDraw.Draw(img); header(d,3,N)
y=block(d,"Naplánuj si celý týden.",HF(),M,190,W-2*M,SILVER,lh=1.05)
y=block(d,"Presety, opakované tréninky a kopie minulého týdne.",SUB(),M,y+20,540,BODY,lh=1.25)
img=place(img,phone("plan.jpg",470),500,520,angle=7)
img=callout(img,M,800,"1 ťuknutí","zkopíruje minulý týden")
img=callout(img,M,960,"Každý týden","opakuj stejný trénink")
S.append(img)
# 5 friends
img=background(25,(450,450,1150)); d=ImageDraw.Draw(img); header(d,4,N)
y=grad_text(img,(M,200),"Streak a kamarádi.",HF(),SILVER,BLUE_L)+50
for big,small in [("Denní přehled","tvůj streak a tréninky za týden"),("Feed","co odcvičili kamarádi"),("Reakce","oheň, sval a potlesk"),("Pošli trénink","kamarád si ho uloží jedním ťuknutím")]:
    img=glass(img,(M,y,W-M,y+150),radius=32,alpha=18,edge=90); d=ImageDraw.Draw(img)
    d.text((M+40,y+30),big,font=font("InterDisplay-Bold.otf",46),fill=SILVER)
    d.text((M+40,y+92),small,font=font("Inter-Medium.otf",32),fill=BODY)
    y+=172
S.append(img)
# 6 cta
img=background(26,(380,700,1100)); d=ImageDraw.Draw(img); header(d,5,N)
img=place(img,phone("today.jpg",440),570,330,angle=-7)
d=ImageDraw.Draw(img)
y=grad_text(img,(M,260),"Vyzkoušej Nexo zdarma.",HF(84),SILVER,BLUE_L,maxw=500)+40
y=block(d,"Funguje přímo v mobilu, bez stahování z obchodu.",SUB(),M,y,460,BODY,lh=1.25)+50
d.rounded_rectangle([M,y,M+360,y+96],radius=48,fill=(223,227,234))
d.text((M+44,y+24),"Odkaz v biu",font=font("Inter-SemiBold.otf",38),fill=(18,20,24))
S.append(img)
S.append(install_slide(6,N))
for i,s in enumerate(S,1): s.save(f"{OUT}/{i}.jpg",quality=92)
from PIL import Image
ims=[s.resize((360,450)) for s in S]
c=Image.new('RGB',(370*len(S),450),(255,255,255))
for i,im in enumerate(ims): c.paste(im,(i*370,0))
c.save('/tmp/s3.png')
