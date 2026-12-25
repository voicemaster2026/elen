"""Generate the accompanying mobile reading cards as one linked vector PDF."""
from math import *
from pathlib import Path
import cairo


W,H=448,828
bg='081627'
ink='f5fbff'
white='d9e8f4'
muted='abc5d4'
teal='56e1ce'
red='ff917e'
gold='ffd185'
blue='80c4da'
purple='c5aaff'
slate='102940'
page=Path('/home/admin/Videos/Elen-pruvodce.pdf')
pdf=cairo.PDFSurface(str(page),W,H)
pdf.set_metadata(cairo.PDF_METADATA_TITLE,'Pro Elen • Průvodce čtyřmi filmy')
pdf.set_metadata(cairo.PDF_METADATA_SUBJECT,'Migréna, horečka, alergie a sebevědomí na směně')
c=cairo.Context(pdf)
c.set_line_cap(cairo.LINE_CAP_ROUND)
c.set_line_join(cairo.LINE_JOIN_ROUND)


def rgb(col):
    return tuple(int(col[k:k+2],16)/255 for k in (0,2,4))


def paint(col,a=1):
    if isinstance(col,str):
        c.set_source_rgba(*rgb(col),a)
    else:
        c.set_source(col)


def gradient(x,y,u,v,*colors):
    g=cairo.LinearGradient(x,y,u,v)
    for i,col in enumerate(colors):
        g.add_color_stop_rgb(i/(len(colors)-1),*rgb(col))
    return g


def path(p):
    c.new_path()
    c.move_to(*p[0])
    for q in p[1:]:
        if len(q)==2:
            c.line_to(*q)
        else:
            c.curve_to(*q)


def shape(p,col,a=1):
    path(p)
    paint(col,a)
    c.fill()


def line(p,col,width=1.6,a=1):
    path(p)
    paint(col,a)
    c.set_line_width(width)
    c.stroke()


def circle(x,y,r,col,a=1):
    c.arc(x,y,r,0,tau)
    paint(col,a)
    c.fill()


def box(x,y,w,h,r,col=None):
    c.new_path()
    for i,(u,v) in enumerate(((x+w-r,y+r),(x+w-r,y+h-r),(x+r,y+h-r),(x+r,y+r))):
        c.arc(u,v,r,(i-1)*pi/2,i*pi/2)
    c.close_path()
    if col:
        paint(col)
        c.fill()


def font(n,bold=False):
    c.select_font_face('Adwaita Sans',0,int(bold))
    c.set_font_size(n)


def text(s,x,y,n,col=ink,bold=0,w=0,anchor=0):
    font(n,bold)
    size=c.text_extents(s).x_advance
    if w and size>w:
        c.set_font_size(n*w/size)
        size=w
    c.move_to(x-size*anchor,y)
    paint(col)
    c.show_text(s)
    c.new_path()


def wrap(s,width,n,bold=False):
    font(n,bold)
    words=s.split(' ')
    row=words[0]
    rows=[]
    for word in words[1:]:
        if c.text_extents(row+' '+word).x_advance <= width:
            row+=' '+word
        else:
            rows.append(row)
            row=word
    return rows+[row]


def block(paragraphs,x,y,width,h,n,col=white,lead=1.34,gap=10):
    # Size the text block to its allotted height, before painting any lines.
    while True:
        rows=[wrap(p,width,n) for p in paragraphs]
        depth=(sum(map(len,rows))-1)*lead*n+n*1.1+gap*(len(rows)-1)
        if depth<=h:
            break
        n-=.15
    y+=.83*n
    for lines in rows:
        for s in lines:
            text(s,x,y,n,col)
            y+=n*lead
        y+=gap


def aura():
    # A quiet lake and the expanding serrated crescent seen in the film.
    c.rectangle(0,0,392,124)
    paint(gradient(0,0,0,110,'385581','8e89ae','ffc19f'))
    c.fill()
    circle(103,46,19,'ffdeb0')
    for x,y,n in ((17,19,49),(137,36,64),(254,22,82)):
        line([(x,y),(x+n,y)],'f8d3c4',2.2,.36)
    for i,col in enumerate(('78769b','425985','264564','122d49')):
        p=[(-3,110)]
        for x in range(-2,399,4):
            p.append((x,43+i*13+11*sin(.03*x+1.7*i)+4*cos(.09*x-2*i)+1.4*sin(.43*x)))
        shape(p+[(398,119)],col)
    shape([(0,84),(392,84),(392,124),(0,124)],gradient(0,84,0,125,'7392ad','22496b'))
    for i in range(13):
        x=104+11*sin(i*7)
        y=86+i*3
        line([(x-12,y),(x+18,y)],'ffdfb4',1.8,.58)
    for j in range(26):
        x=(j*31)%390
        y=87+j*101%38
        line([(x,y),(x+12,y)],'d3edf9',.8,.53)
    for s in (-1,1):
        for i in range(9):
            x=194+s*(120+i*10)
            y=135-1.6*i
            h=29+3*i+4*sin(i*4)
            for k in range(4):
                z=y-h*(.7-.23*k)
                w=4+1.5*k
                shape([(x-w,z),(x,z-.36*h),(x+w,z)],'10293e')
    for d,w,col,a in ((-9,21,'152841',.52),(-3,9,purple,.67),(0,2.4,'fff1cb',.96),(5,1.3,'efe5fc',.93)):
        p=[]
        for i in range(32):
            ang=-1.42+2.84*i/31
            r=52+(d+(-1)**i*5.7)*sin(i*pi/31)**.6
            p.append((209+1.49*r*cos(ang),61+r*sin(ang)))
        line(p,col,w,a)


def fever():
    # Heat conservation and heat loss, with a central thermometer.
    for i in range(9):
        line([(0,87+i*6),(97,76+i*5,141,11+i*6,227,35+i*6),
              (286,50+i*6,367,32+i*6,398,-13+i*6)],
             gradient(0,62,392,62,'325f80','466089','9a564d'),1.05,.65)
    c.save()
    c.translate(74,62)
    for i in range(6):
        line([(0,0),(0,-35)],blue,3)
        for k in (-1,1):
            line([(0,-20),(11*k,-27)],blue,2.6)
            line([(0,-11),(6*k,-15)],blue,1.4)
        c.rotate(pi/3)
    circle(0,0,6,'d9f9ff')
    c.restore()
    for i in range(12):
        line([(315+r*cos(i*pi/6),62+r*sin(i*pi/6)) for r in (27,36)],gold,2.8)
    circle(315,62,20,gradient(307,43,331,87,'ffe4a5','ff9c6a'))
    c.save()
    c.translate(197,57)
    c.rotate(.52)
    line([(0,-39),(0,32)],'a3c6d9',21)
    circle(0,37,18,'a3c6d9')
    line([(0,-38),(0,36)],'234564',16)
    circle(0,37,15,'234564')
    line([(0,-16),(0,37)],red,8)
    circle(0,37,11,red)
    circle(-3,33,3,'ffdfc8')
    for i in range(7):
        line([(15,15-i*8),(21+4*(i%2),15-i*8)],ink,1.3,.8)
    c.restore()


def pollen(x,y,r):
    for i in range(12):
        a=tau*i/12
        u,v=x+1.19*r*cos(a),y+1.19*r*sin(a)
        line([(x,y),(u,v)],gold,r*.12)
        circle(u,v,r*.13,gold)
    circle(x,y,r,gradient(x-r,y-r,x+r,y+r,'ffe5a0','e49a4e'))
    for i in range(11):
        u=x+.75*r*cos(i*2.39)*sqrt(i/10)
        v=y+.75*r*sin(i*2.39)*sqrt(i/10)
        circle(u,v,r*.13,'b06742',.68)


def allergy():
    # IgE on a mast cell, allergen fragments and extracellular histamine.
    for j in range(2):
        line([(22+4*j,149),(44+6*j,92,55+19*j,77,69+29*j,42)],teal,2.4)
        for i in range(5):
            for side in (-1,1):
                x,y=64+26*j-5*i,47+i*9
                p=[(x,y),(x+side*7,y-11,x+side*20,y-12,x+side*21,y-20),
                   (x+side*23,y-8,x+side*18,y-5,x,y)]
                shape(p,teal,.68-.1*j)
    for x,y,r in ((136,49,14),(97,92,6),(183,32,8),(196,83,10)):
        pollen(x,y,r)
    circle(345,71,82,'81c5dc')
    circle(345,71,79,gradient(272,50,383,87,'355e84','1f3554'))
    for i in range(29):
        x=345+70*sqrt(i/28)*cos(i*2.39)
        y=71+70*sqrt(i/28)*sin(i*2.39)
        circle(x,y,7.8,'152e4c')
        for u,v in ((-2,-2),(3,0),(0,3)):
            circle(x+u,y+v,1.9,red)
    circle(352,69,32,'4e4e89')
    circle(350,66,29,'7d75af')
    for i in range(14):
        circle(350+(i%6)*6-16,65+14*sin(i*3.1),2.5,'504578',.73)
    for i in range(-3,4):
        c.save()
        c.translate(345,71)
        c.rotate(.225*i)
        line([(-81,0),(-92,0),(-99,-7)],teal,3)
        line([(-92,0),(-99,7)],teal,3)
        c.restore()
    for i in range(11):
        circle(235-i*8,67+15*cos(i),3,red)


def talk():
    box(18,15,211,45,17,'2a4e68')
    shape([(32,46),(32,70),(55,53)],'2a4e68')
    text('Ověřím si to.',49,44,19,ink,1)
    box(160,68,209,43,17,'225452')
    shape([(354,96),(354,119),(331,106)],'225452')
    text('Ano, souhlasí.',181,96,18.5,ink,1)
    line([(321,90),(326,95),(337,83)],teal,3.3)
    for i in range(3):
        circle(273+i*19,36,4.7,red,1-i*.25)
        circle(65+i*19,94,4.7,blue,.45+i*.25)


def begin(i,title,col,art):
    paint(bg)
    c.paint()
    pdf.set_page_label(str(i).zfill(2))
    pdf.add_outline(cairo.PDF_OUTLINE_ROOT,title,'page='+str(i),0)
    text('PRO ELEN',28,40,13.7,col,1)
    text('DÍL  '+str(i).zfill(2)+'  /  04',420,40,13.7,white,1,anchor=1)
    for j in range(4):
        x=161+j*31
        line([(x,35),(x+21,35)],col if i==j+1 else '385068',3.3)
    text(title,27,94,40,ink,1,394)
    c.save()
    c.translate(28,114)
    box(0,0,392,124,18,gradient(0,0,392,104,'1a425d','10243c'))
    box(0,0,392,124,18)
    c.clip()
    art()
    c.restore()


def qa(question,answer,col):
    box(28,482,392,183,17,slate)
    text('OTÁZKA PRO TEBE',46,511,13,col,1)
    lines=wrap(question,354,19,True)
    y=540
    for s in lines:
        text(s,46,y,19,ink,1)
        y+=23
    y-=9
    block([answer],46,y,355,651-y,16.9,white,1.28)


def finish(refs,col):
    text('ČTENÍ K FILMU',28,701,13,col,1)
    text('Odkazy na zdroje',420,701,13,muted,anchor=1)
    for i,(label,link) in enumerate(refs):
        columns=1 if len(refs)==2 else 2
        x=28+202*(i%columns)
        y=716+45*(i//columns)
        w=392 if columns==1 or (i==len(refs)-1 and len(refs)%2) else 190
        c.tag_begin(cairo.TAG_LINK,f"uri='{link}' rect=[{x} {y} {w} 39]")
        box(x,y,w,39,10,'122c43')
        text(label,x+12,y+25,14.4,white,1,w-39)
        u,v=x+w-18,y+20
        line([(u-4,v+4),(u+4,v-4)],col,1.55)
        line([(u-3,v-4),(u+4,v-4),(u+4,v+3)],col,1.55)
        c.tag_end(cairo.TAG_LINK)
    c.show_page()


def article(num):
    return 'https://pmc.ncbi.nlm.nih.gov/articles/PMC'+str(num)+'/'

begin(1,'Migréna',purple,aura)
block([
    'Při migréně může vadit i běžné světlo. Někteří lidé vidí rostoucí klikatý obrazec. Taková zraková aura nejspíš souvisí s vlnou změn aktivity ve zrakové kůře.',
    'Vlákna trojklaného nervu v mozkových obalech uvolňují látku CGRP. Ta pomáhá předávat signály bolesti.',
    'Sumatriptan může také stáhnout věnčitou tepnu, která zásobuje srdce krví.'
],28,258,392,205,17.8)
qa('Jak se liší sumatriptan a rimegepant?',
   'Sumatriptan může omezit uvolnění CGRP z nervu. Rimegepant obsadí receptor pro CGRP. Ztíží tak přenos signálu, i když se už CGRP uvolnil.',purple)
finish([
    ('Zraková aura',article(8762590)),
    ('Přenos přes CGRP',article(10494408)),
    ('Sumatriptan a srdce','https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=b2503fff-c978-4efa-b1b4-d7740b6b26f2'),
    ('Rimegepant · EMA','https://www.ema.europa.eu/en/medicines/human/EPAR/vydura')
],purple)

begin(2,'Horečka',gold,fever)
block([
    'Při infekci může v mozku vznikat víc prostaglandinu E2. V hypotalamu, který řídí tělesnou teplotu, se tím zvýší cílová teplota.',
    'Ibuprofen tlumí činnost enzymů COX. Vzniká méně prostaglandinu E2 a cílová teplota klesá. Tělo pak může odvádět teplo pocením.',
    'Při nedostatku tekutin může ibuprofen zvýšit riziko poškození ledvin.'
],28,258,392,205,17.8)
qa('Proč se při stoupající horečce můžeme třást zimou?',
   'Tělo je ještě chladnější, než odpovídá novému cíli. Cévy v kůži se stáhnou, aby unikalo méně tepla. Svaly třesem vyrobí další teplo.',gold)
finish([
    ('Horečka · MSD', 'https://www.msdmanuals.com/professional/infectious-diseases/biology-of-infectious-disease/fever'),
    ('Řízení teploty',article(6047205)),
    ('Prokrvení ledvin a ibuprofen · Medsafe','https://medsafe.govt.nz/profs/puarticles/june2013nsaids.htm')
],gold)

begin(3,'Alergie',teal,allergy)
block([
    'U člověka s alergií na pyl může pylová bílkovina propojit protilátky IgE na povrchu žírné buňky. Buňka pak uvolní histamin.',
    'Když histamin v nose aktivuje receptory H1, může se spustit kýchání a vodnatá rýma. Antihistaminika tento účinek tlumí.',
    'V mozku má histamin ještě jinou úlohu. Pomáhá nám zůstat vzhůru.'
],28,258,392,205,17.8)
qa('Proč některé léky na alergii uspávají víc než jiné?',
   'Difenhydramin snadno proniká do mozku a blokuje tam receptory H1. Fexofenadin do mozku proniká jen málo. Přesto může i po něm přijít ospalost.',teal)
finish([
    ('Alergická rýma',article(4324099)),
    ('Antihistaminika',article(3666185)),
    ('Nežádoucí účinky fexofenadinu · NHS','https://www.nhs.uk/medicines/fexofenadine/side-effects-of-fexofenadine/')
],teal)

begin(4,'Sebevědomí na směně',red,talk)
text('Při předávání služby si ověř, kdo co přebírá.',28,271,16.9,teal,1,392)
block(['„Přebírám kontrolu výsledků. Ty zavoláš lékaři. Rozumím tomu správně?“'],
      28,280,392,48,17.8)
text('Když tě někdo shazuje, zkus říct nahlas',28,351,16.9,teal,1,392)
block(['„Prosím, řekni mi konkrétně, co mám opravit. Osobní poznámky mi vadí.“'],
      28,360,392,48,17.8)
block(['Když si situaci zapisuješ pro sebe, vynech údaje o pacientech.'],
      28,423,392,46,16.5,muted)
qa('V zápisu chybí čas a napadne tě „nezvládám to“. Co je fakt?',
   'Fakt je, že chybí čas. „Nezvládám to“ je domněnka o sobě. Kolegyni můžeš říct „Díky za upozornění. Čas ověřím a doplním.“',red)
finish([
    ('Jak potvrdit předanou informaci · AHRQ','https://www.ahrq.gov/teamstepps-program/curriculum/communication/tools/checkback.html'),
    ('Jak pracovat se sebehodnocením · CCI','https://cci.health.wa.gov.au/Resources/Looking-After-Yourself/Self-Esteem')
],red)
pdf.finish()
