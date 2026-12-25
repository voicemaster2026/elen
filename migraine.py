"""Six schematic migraine views. Local coordinates, 800 × 650, normalized time."""
from art import *
from brain import _section, _path, _wash, _shape, _stroke, _CORTEX


def _tag(c,s,x,y,color=ink,n=27,a=1):
    string(c,s,x,y,n,color,1,.5,a)


def _oval(c,x,y,rx,ry,col,opacity=1,angle=0):
    c.save()
    c.translate(x,y)
    c.rotate(angle)
    c.scale(rx,ry)
    disk(c,0,0,1,col,opacity)
    c.restore()


def _sphere(c,x,y,r,col,a=1):
    if a<=0:
        return
    g=cairo.RadialGradient(x-.32*r,y-.38*r,0,x,y,r)
    for k,f in ((0,1.3),(.55,.99),(1,.54)):
        g.add_color_stop_rgba(k,*(min(v*f,1) for v in rgb(col)),a)
    c.arc(x,y,r,0,tau)
    c.set_source(g)
    c.fill()
    disk(c,x-.32*r,y-.38*r,.22*r,ink,.56*a)


def _trail(c,p,col,width,low,hi):
    _stroke(c,p,low,width+4)
    _stroke(c,p,col,width)
    c.save()
    c.translate(-width*.13,-width*.18)
    _stroke(c,p,hi,.26*width,.68)
    c.restore()


def _run(c,p,t,a=1,r=7):
    _path(c,p)
    pts=[q for op,q in c.copy_path_flat() if op in (cairo.PATH_LINE_TO,cairo.PATH_MOVE_TO)]
    c.new_path()
    lengths=[dist(x,y) for x,y in zip(pts,pts[1:])]
    d=sum(lengths)*t
    for v,w,h in zip(pts,pts[1:],lengths):
        if h>0 and d<=h:
            x,y=[i+(j-i)*d/h for i,j in zip(v,w)]
            pulse(c,x,y,red,a*min(1,sin(pi*t)*4),r)
            break
        d-=h


def _head(c,t):
    # A closed lid, slightly contracted brow and soft temporal tenderness.
    c.save()
    c.translate(0,3*sin(tau*2*t))
    head=[(248,608),(298,574,318,562,309,502),(281,497,220,532,204,482),
          (197,461,212,454,203,443),(185,433,192,422,199,413),
          (183,410,189,397,190,383),(180,374,143,379,154,354),
          (163,335,200,299,202,271),(200,253,184,244,191,219),
          (213,102,287,55,409,57),(540,56,636,138,624,280),
          (622,380,557,417,536,477),(524,519,547,569,613,608)]
    _path(c,head)
    c.set_source(_wash(208,122,479,614,"6da7bb","497c99","29546e","10263e"))
    c.fill_preserve()
    stroke(c,"86b8ce",3)
    _shape(c,[(197,213),(203,71,354,25,454,53),(591,62,668,219,605,357),
              (591,397,558,432,536,475),(520,442,461,421,454,352),
              (423,291,391,307,374,328),(353,274,350,236,300,194),
              (270,164,217,185,197,213)],_wash(261,74,582,443,"3c7792","285575","10283e"),"538eac")
    for j in range(10):
        p=[(229+11*j,145-5*j),(342+20*j,20+6*j,627+4*j,191-7*j,532+7*j,425-14*j)]
        _stroke(c,p,blue,2.4,.15)
    _shape(c,[(386,309),(388,260,456,265,448,317),(447,342,424,370,401,371),
              (386,371,383,355,389,341)],_wash(389,288,439,352,"75aac2","335772"),"98cadd")
    _stroke(c,[(395,318),(411,257,452,308,416,330),(407,342,420,347,405,354)],"214660",5)
    _stroke(c,[(405,330),(420,313,412,307,403,311)],blue,3,.8)
    _stroke(c,[(307,502),(339,493,369,466,386,431)],"86b7c8",3,.6)
    _stroke(c,[(408,423),(414,504,435,543,483,588)],"9bccdf",3,.3)
    _stroke(c,[(195,369),(217,363,220,372,212,379)],"1a394f",5)
    _stroke(c,[(194,413),(211,411,222,412,231,421)],"1b354d",4)
    _stroke(c,[(206,433),(214,432,220,430,221,427)],"aad0df",2,.5)
    _oval(c,250,284,38,10,"213749",.38,-.16)
    _stroke(c,[(211,279),(228,290,243,286,277,273)],"11263f",6)
    _stroke(c,[(217,275),(244,258,260,262,274,266)],"bbdce9",2.4,.52)
    _stroke(c,[(210,249),(238,255,255,230,285,238)],"183549",10)
    _stroke(c,[(204,245),(206,236,211,228,221,224)],"326078",3)
    hot=.67+.11*sin(t*3*tau)
    glow(c,317,235,142,red,hot)
    glow(c,308,238,58,"ff9266",.64)
    for j in range(3):
        q=(t*2+j/3)%1
        c.arc(316,232,15+89*q,-2.16,.65)
        stroke(c,"ffad92",4,.53*sin(pi*q))
    c.restore()
    # Broad, low-contrast rays travel towards the eye.
    glow(c,88,189,57,gold,.42)
    disk(c,88,189,23,gold,.91)
    for i in range(8):
        v=i*pi/4
        line(c,[(88+r*cos(v),189+r*sin(v)) for r in (32,43)],gold,3,.78)
    for j in (-1,0,1):
        a=.655+j*.22
        d=56+14*sin(t*tau+j*.38)
        line(c,[(88+r*cos(a),189+r*sin(a)) for r in (d,d+55)],gold,3,.6)
    for j in range(4):
        q=(j*.25+1.6*t)%1
        c.arc(779,307,46+201*q,pi-.39,pi+.39)
        stroke(c,blue,5.1,.79*sin(pi*q))
    _tag(c,"světlo",89,112,gold)
    _tag(c,"zvuk",683,455,blue)


def _aura(c,t):
    view=[(72,40),(728,40),(748,40,761,53,761,72),(761,300),
          (761,319,748,332,728,332),(72,332),(52,332,39,319,39,300),
          (39,72),(39,53,52,40,72,40)]
    _shape(c,view,_wash(0,40,0,315,"315d89","6d99b3","edbf9a"),"77a6c1")
    c.save()
    _path(c,view)
    c.clip()
    glow(c,233,150,105,"ffd6a8",.54)
    disk(c,233,150,32,"ffdbab",.87)
    for x,y,w in ((50,93,135),(302,123,128),(456,82,149),(617,135,150)):
        _oval(c,x+35*t,y,w,5,"ecc8b3",.39)
    for start,color in ((146,"587b99"),(179,"355673"),(212,"213f5b")):
        ridge=[(x,start+33*sin(.014*x+start)+11*sin(.03*x-start)+4*sin(.1*x)) for x in range(20,789,8)]
        _shape(c,ridge+[(790,312),(20,312)],color,color)
    _shape(c,[(28,235),(776,235),(776,332),(28,332)],_wash(0,235,0,329,"678da3","204664"),"84a8b8")
    for i in range(31):
        x=232+39*sin(i*7)+9*cos(1.7*i+4*t)
        y=239+i*2.8
        line(c,[(x-18,y),(x+18,y)],"ffd8a4",2,.35)
    for i in range(37):
        x=10+i*20
        y=307+16*cos(i*.39)+4*sin(i)
        line(c,[(x,y),(x+22,y+sin(i+4*t)*3)],"adcdd6",1.3,.52)
    for sign in (-1,1):
        for i in range(12):
            x=400+sign*(204+i*16)
            y=337-2*i
            h=(26+i*7)*(1+.23*sin(i*24))
            for n in range(4):
                width=6+3*n
                b=y-h*(.7-.23*n)
                _shape(c,[(x-width,b),(x,b-.37*h),(x+width,b)],"142e42","142e42")
    # Smoothly advancing crescent. Paired serrations stay fixed along the arc.
    f=ease(.03+.96*t)
    radius=25+231*f
    centre=389+39*f
    for k,col,width in ((-19,"1b3153",39),(-8,purple,16),(0,"f7dbac",5),(10,"c9b3ff",3)):
        arc=[]
        for i in range(38):
            a=(-1.5+3*i/37)*(1-.18*f)
            r=radius+(k+(-1)**i*(6+7*f))*sin(pi*i/37)**.54
            arc.append((centre+1.05*r*cos(a),189+.73*r*sin(a)))
        line(c,arc,col,width,.54 if k<0 else .86)
    c.restore()
    c.save()
    c.translate(82,349)
    c.scale(.41,.41)
    _section(c)
    _path(c,_CORTEX)
    c.clip()
    for j in range(3):
        x=753-197*f-15*j
        p=[(x+57,93),(x-84,164,x-60,270,x+15,391)]
        _stroke(c,p,purple,(44,30,18)[j],(.22,.40,.73)[j])
    glow(c,686-129*f,257,117,purple,.51)
    c.restore()
    line(c,[(365,450),(450,450),(478,474)],purple,2.2)
    _tag(c,"zraková kůra",604,484,purple)
    _tag(c,"v týlním laloku",603,521,pale,26)


def _meninges(c,t):
    # Detail of the dural vessel and adjacent trigeminal endings.
    sheet=[(47,124),(200,53,348,110,482,103),(609,100,678,54,751,111),
           (751,327),(574,316,549,350,366,327),(157,304,139,356,47,338)]
    _shape(c,sheet,_wash(87,97,145,347,"376482","25516a","112e48"),"6598ad")
    c.save()
    _path(c,sheet)
    c.clip()
    for k in range(31):
        y=86+k*9
        _stroke(c,[(42,y),(169,y-86,561,y+53,760,y-18)],"81a5c4",1.5,.15)
    main=[(24,266),(160,249,210,168,315,188),(432,209,547,277,782,136)]
    for p,w in (([(269,193),(329,175,394,84,481,83)],21),
                ([(464,224),(524,221,636,339,709,338)],22),(main,48)):
        _trail(c,p,"b35162",w,"702c44","e78d82")
    for i in range(15):
        u=(.75*t+i/15)%1
        x=47+710*u
        y=259-74*ease(u*3)+41*ease((u-.34)*3)-78*ease((u-.68)*3)
        _oval(c,x,y,9,5,"771f3c",.46,-.2)
    c.restore()
    _tag(c,"mozkové obaly",208,61,pale)
    _tag(c,"céva",666,59,"f4a598")
    line(c,[(680,70),(701,100),(701,169)],"f4a598",2.1)
    c.save()
    c.translate(411,318)
    c.scale(.45,.45)
    _section(c)
    c.restore()
    axon=[(588,516),(530,517,444,454,361,413),(270,369,214,282,172,221)]
    endings=[axon,[(361,413),(334,348,319,257,374,205)],
             [(329,341),(395,291,514,290,544,237)],
             [(318,390),(273,397,156,314,117,272)],
             [(208,272),(204,223,236,187,264,163)],
             [(346,239),(360,204,337,167,313,156)],
             [(458,293),(526,265,578,300,625,219)]]
    for i,p in enumerate(endings):
        _trail(c,p,"e97263",10 if not i else 5,"61384b","ffc7a6")
        x,y=p[-1][-2:]
        _sphere(c,x,y,9,red)
        for j in range(3):
            u=(.23*i+j/3+1.45*t)%1
            a=i*2.8+j*1.6
            dx,dy=(11+48*u)*cos(a),(11+36*u)*sin(a)
            _sphere(c,x+dx,y+dy,6.6,gold,sin(pi*u)**.58)
    for j in range(3):
        _run(c,axon,1-((t*2.8+j/3)%1),1.,8)
    glow(c,589,513,43,red,.53)
    line(c,[(254,381),(199,438),(90,438)],red,2)
    _tag(c,"trojklaný nerv",195,480,red)
    line(c,[(578,535),(529,565),(404,565)],blue,2)
    _tag(c,"mozkový kmen",456,605,blue)


def _peptide(c,x,y,a=1,angle=0):
    """Folded peptide glyph shared between the two receptor closeups."""
    c.save()
    c.translate(x,y)
    c.rotate(angle)
    pts=[(-12,-7),(-10,4),(-1,9),(9,5),(11,-5),(3,-9),(-3,-2)]
    line(c,pts,gold,5,a)
    for i,(u,v) in enumerate(pts):
        _sphere(c,u,v,5.6,"ffda91" if i%2 else "efab5c",a)
    c.restore()


def _ligand(c,x,y,color,angle):
    c.save()
    c.translate(x,y)
    c.rotate(angle)
    glow(c,0,0,49,color,.39)
    pts=[(-14,-4),(-4,-12),(11,-8),(14,6),(2,13),(-10,8)]
    if color==purple:
        pts=[(-17,5),(-12,-8),(0,-3),(12,-11),(17,4),(2,12)]
    line(c,pts,color,14)
    for xy in pts:
        _sphere(c,*xy,9,color)
    c.restore()


def _receptor(c,x,y,flip,k):
    c.save()
    c.translate(x,y)
    c.scale(1,flip)
    color="82d0de" if flip==1 else "83bed9"
    for sign in (-1,1):
        p=[(sign*14,41),(sign*22,28,sign*8,19,sign*18,10),
           (sign*34,1,sign*29,-20,sign*(33-5*k),-33)]
        _trail(c,p,"4579a0",16,"19324c",color)
    _trail(c,[(-26,-13),(-21,14,21,14,26,-13)],"447899",12,"254766",color)
    c.restore()


def _terminal(c,t,blocked,mode):
    # Nerve ending with a double membrane, a short cytoskeletal bundle
    # and vesicles containing a stylised golden CGRP peptide.
    outline=[(218,44),(217,103,214,119,167,134),(103,154,56,211,85,275),
             (108,327,165,326,221,326),(392,326),(464,326,524,340,555,297),
             (600,233,538,174,484,159),(361,125,345,127,344,44)]
    _path(c,outline)
    c.set_source(_wash(244,45,289,337,"16364d","254f70","2f6581","1f4a61"))
    c.fill_preserve()
    stroke(c,blue,4)
    _stroke(c,outline,"a7dcec",13,.16)
    for i in range(6):
        x=232+i*19
        _stroke(c,[(x,51),(x-3,148,259+i*3,146,153+i*57,193)],"7ac0cc",2.5,.29)
    for i in range(45):
        disk(c,132+(i*83)%379,192+(i*37)%109,1.9,blue,.38)
    for i in range(49):
        x=133+i*8
        line(c,[(x,316),(x-1,326)],"89b8ca",1.3,.77)
        disk(c,x,315,2.7,"87c6db",.88)
        disk(c,x,328,2.6,"87c6db",.88)
    for i,(x,y) in enumerate(((156,234),(222,271),(297,213),(362,275),(435,225),(496,279))):
        y+=5*sin(2*tau*t+i)
        _oval(c,x,y,30,30,"19384b")
        c.arc(x,y,30,0,tau)
        stroke(c,"86b4c9",2.6)
        c.arc(x,y,25,pi,1.5*pi)
        stroke(c,"c5e0e7",2.1,.55)
        _peptide(c,x,y,.96,.29*sin(i+tau*t))
    act=1-.78*blocked if mode==3 else 1.
    p=[(287,49),(285,121,285,147,216,191)]
    _stroke(c,p,red,4,act*.71)
    for i in range(2):
        _run(c,p,(t*3+i*.5)%1,act)
    _tag(c,"nervové zakončení",547,87,blue)
    line(c,[(418,102),(396,102),(364,130)],blue,2)
    if mode!=3:
        return
    _receptor(c,481,329,-1,blocked)
    k=ease((t-.12)/.35)
    x=673-192*k
    y=473-114*k-33*sin(k*pi)
    _ligand(c,x,y,teal,.58*(1-k))
    line(c,[(518,335),(601,302),(708,302)],blue,2)
    _tag(c,"receptor",670,244,blue)
    _tag(c,"5-HT1B/1D",670,281,blue)
    _tag(c,"sumatriptan",604,555,teal)
    line(c,[(620,514),(x+18,y+28)],teal,1.9,.75)


def _triptan(c,t):
    k=ease((t-.39)/.26)
    _terminal(c,t,k,3)
    # Once the drug binds, release events become less frequent.
    for j in range(8):
        start=(-.18,-.07,.04,.16,.29,.41,.58,.81)[j]
        q=(t-start)/.32
        if not 0<q<1:
            continue
        x=(150,272,378)[j%3]+16*sin(pi*q+j)
        y=321+201*q
        _peptide(c,x,y,sin(pi*q)**.67,.65*sin(q*pi+j))
    _tag(c,"CGRP",258,578,gold,30)
    for x in (167,248,363):
        _stroke(c,[(x-24,328),(x-13,311,x+11,311,x+24,328)],gold,3,.54-.37*k)


def _gepant(c,t):
    _terminal(c,t,0,5)
    k=ease((t-.26)/.29)
    _shape(c,[(47,604),(37,525,61,482,126,477),(288,463,538,466,664,481),
              (734,488,757,540,750,604)],_wash(0,464,0,613,"315877","1b3d58","0e2438"),"5d99b6")
    for j in range(53):
        x=108+j*11
        y=472+10*((x-395)/283)**2
        line(c,[(x,y),(x,y+12)],"6b9db6",2)
        for h in (0,12):
            disk(c,x,y+h,3,blue,.79)
    for j in range(59):
        disk(c,95+j*169%604,509+j*47%79,2.3,"78a7c7",.36)
    _receptor(c,353,469,1,k)
    for j in range(5):
        start=-.1+.23*j
        u=(t-start)/.35
        if not 0<u<1:
            continue
        q=ease(u/.74)
        drift=ease((u-.59)/.41)
        x=353-103*(1-q)-109*drift*k
        y=320+122*q-51*drift*k-33*k*q
        _peptide(c,x,y,ease(u/.13)*(1-ease((u-.82)/.18)),u*.8)
    for j in range(3):
        q=(1.34*t+j/3)%1
        _peptide(c,170+11*sin(3*q+j),325+128*q,.78*sin(pi*q),-q)
    x=616-263*k
    y=404+41*k-12*sin(pi*k)
    _ligand(c,x,y,purple,.63*(1-k))
    _tag(c,"rimegepant",644,371,purple)
    _tag(c,"CGRP",87,392,gold,26)
    for j in (-1,1):
        p=[(353,513),(355+j*53,523,365+j*72,561,353+j*122,582)]
        _stroke(c,p,red,3.8,.7-.53*k)
        _run(c,p,(t*3.1)%1,1-.9*k)
    _tag(c,"receptor",589,536,blue)
    _tag(c,"pro CGRP",589,572,blue)
    line(c,[(383,500),(475,521),(511,521)],blue,2)


def _heart(c,t):
    c.save()
    beat=sin(tau*11*t)
    c.translate(209,328)
    c.scale(1+.021*beat,1+.027*beat)
    c.translate(-209,-328)
    ven=("3b668a","1c3e63","88bfd3")
    art=("b94e5b","6d2b47","f6a58e")
    for x in (184,217,248):
        _trail(c,[(x,148),(x,116,x-1,97,x-12,69)],art[0],14,*art[1:])
    _trail(c,[(190,243),(148,110,204,107,240,136),(291,161,256,217,282,260)],art[0],49,*art[1:])
    _trail(c,[(104,122),(102,210,120,316,84,401)],ven[0],35,*ven[1:])
    for y in (190,223):
        _trail(c,[(251,y+24),(282,y+16,314,y,347,y)],art[0],16,*art[1:])
    p=[(77,221),(117,186,154,190,196,234),(302,197,362,243,367,349),
       (371,429,333,514,290,522),(223,531,81,431,59,352),(44,310,47,251,77,221)]
    _shape(c,p,_wash(109,196,315,522,"ec9681","b94655","772f48","bc615c"),"ef9d88",2.6)
    c.save()
    _path(c,p)
    c.clip()
    for i in range(18):
        x=60+i*19
        _stroke(c,[(x,252),(x-50,364,x+9,420,277,525)],"ffa88b",2.4,.15)
    c.restore()
    _trail(c,[(191,287),(206,189,238,175,327,155)],ven[0],37,*ven[1:])
    _shape(c,[(192,259),(174,226,116,209,83,238),(69,254,96,287,125,276),
              (148,269,138,238,192,259)],_wash(99,208,129,285,"fc9882","80304c"),"e49386")
    # Surface vessels follow the curves of the myocardium.
    branches=[
        [(208,239),(245,231,283,242,315,277)],
        [(172,221),(151,299,112,299,58,327)],
        [(218,249),(195,287,239,372,256,419),(265,455,299,489,299,508)],
        [(232,359),(222,398,200,427,218,468)],
        [(257,417),(295,393,306,414,352,365)],
        [(247,248),(252,284,303,300,319,333)],
        [(160,257),(139,334,114,351,142,412)],
        [(219,313),(182,355,162,352,156,382)],
        [(275,463),(306,441,318,456,341,428)]]
    for i,q in enumerate(branches):
        _trail(c,q,"ed655b",8 if i<3 else 4,"77323f","ffc79b")
    c.arc(237,365,31,0,tau)
    stroke(c,"ffd2ab",2.6)
    c.restore()


def _coronary(c,t):
    _heart(c,t)
    _tag(c,"věnčitá tepna",207,585,"ffac91")
    line(c,[(268,360),(419,325),(490,315)],"fcc6ab",1.9,.86)
    cx,cy=580,314
    k=ease((t-.24)/.54)
    beat=sin(tau*11*t)
    out=171-6*k+beat
    r=115-49*k+2*beat
    glow(c,cx,cy,187,"c2616b",.33)
    for radius,col in ((out+4,"d77b7a"),(out,"662e49"),(out-12,"a65063")):
        disk(c,cx,cy,radius,col)
    for j in range(3):
        for i in range(26):
            a=tau*(i+.48*j)/26
            d=r+10+(out-r-26)*(.18+.32*j)
            u,v=cx+d*cos(a),cy+d*sin(a)
            _oval(c,u,v,(out-r-26)*.157,d*.115,"e98986",.74,a)
            _oval(c,u,v,2.5,8,"864257",.94,a)
    for radius,col in ((r+9,"672a41"),(r+6,"ffc0a1"),(r,"4d2037")):
        disk(c,cx,cy,radius,col)
    glow(c,cx-17,cy-14,r*.91,"b34951",.58)
    for i in range(10):
        q=(i*.382+t*1.72)%1
        a=i*2.39+q*.5
        d=(r-20)*sqrt((i+.5)/10)
        x,y=cx+d*cos(a),cy+d*sin(a)
        size=12+6*q
        alpha=min(1.,sin(pi*q)*3.)
        _oval(c,x,y,size,.71*size,"ee746d",alpha,a)
        _oval(c,x,y,.59*size,.36*size,"a43e50",alpha,a)
    z=ease((t-.04)/.28)
    _ligand(c,435+90*z,71+89*z,teal,-.35+z*.55)
    _tag(c,"průřez tepny",585,543,ink)
    _tag(c,"možné zúžení",585,586,red,27,ease((t-.35)/.31))


def draw(c,i,t):
    c.save()
    c.new_path()
    c.rectangle(25,25,750,600)
    c.clip()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    (_head,_aura,_meninges,_triptan,_coronary,_gepant)[i](c,clip(t))
    c.restore()
