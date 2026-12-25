"""Thermoregulation and renal perfusion. Local chapter time in [0, 1]."""
from art import *
from brain import _section
from cox import _enzyme, _drug, _substrate, _product


def _label(c, text, x, y, color=ink, a=1, n=27):
    string(c,text,x,y,n,color,1,.5,a)


def _gradient(c,x,y,u,v,cols):
    g=cairo.LinearGradient(x,y,u,v)
    for k,col in enumerate(cols):
        g.add_color_stop_rgb(k/(len(cols)-1),*rgb(col))
    c.set_source(g)


def _path(c,pts):
    c.new_path()
    c.move_to(*pts[0])
    for p in pts[1:]:
        if len(p)==6:
            c.curve_to(*p)
        else:
            c.line_to(*p)


def _curve(c,p,col,width,a=1):
    _path(c,p)
    stroke(c,col,width,a)


def _body(c,p,cols,outline=None,w=2):
    _path(c,p)
    c.close_path()
    x,y,u,v=c.path_extents()
    _gradient(c,x,y,x+.38*(u-x),v,cols)
    c.fill_preserve()
    if outline:
        stroke(c,outline,w)
    else:
        c.new_path()


def _oval(c,x,y,rx,ry,col,angle=0,a=1):
    c.save()
    c.translate(x,y)
    c.rotate(angle)
    c.scale(rx,ry)
    disk(c,0,0,1,col,a)
    c.restore()


def _rbc(c,x,y,s,angle):
    c.save()
    c.translate(x,y)
    c.scale(s,s)
    c.rotate(angle)
    _oval(c,0,1,24,14,"8b293b")
    _oval(c,0,-1,23,13,"f57365")
    _oval(c,1,-1,14,7,"b63747")
    _oval(c,2,1,11,4,"d75053")
    _oval(c,-9,-8,8,2,"ffb18e",-.21)
    c.restore()


def _drop(c,x,y,r,a=1):
    c.save()
    c.translate(x,y)
    c.scale(r,r)
    _path(c,[(0,-1.7),(-.32,-.78,-1,-.28,-1,.3),
             (-1,1.4,1,1.4,1,.3),(1,-.28,.32,-.78,0,-1.7)])
    paint(c,"66d3f6",.81*a)
    c.fill_preserve()
    stroke(c,"afeaff",.09,a)
    _oval(c,-.44,.05,.19,.38,"effdff",.46,.92*a)
    c.restore()


def _thermometer(c,x,level,col):
    # Each major tick represents one degree Celsius.
    y=468-128*level
    for w,tint in ((52,"52788e"),(46,"b1d8e6"),(35,"1a3348")):
        line(c,[(x,136),(x,522)],tint,w)
        disk(c,x,528,w*.94,tint)
    for i in range(11):
        yy=468-i*32
        line(c,[(x+32,yy),(x+(50 if i%4==0 else 41),yy)],pale,2.4)
        if i%4==0:
            string(c,str(37+i//4),x+60,yy+9,26,pale)
    line(c,[(x,524),(x,y)],col,20)
    glow(c,x,528,73,col,.36)
    disk(c,x,528,33,col)
    _oval(c,x-12,515,8,5,"fff3cc",-.52,.81)
    line(c,[(x-5,y+5),(x-5,486)],ink,3,.43)
    pulse(c,x,y,col,.8,7)
    value=f"{37+level:.1f}".replace(".",",")+" °C"
    _label(c,value,x+12,81,col,n=31)


def _chills(c,t):
    level=2*ease((t-.05)/.88)
    glow(c,292,278,256,red,.14+.14*level)
    _body(c,[(63,133),(91,74,167,108,239,90),(382,64,449,118,506,85),
             (552,132,509,214,527,287),(541,368,505,435,477,447),
             (373,416,128,473,53,407),(79,320,31,229,63,133)],
          ("8daabb","436883","19364e"),"97bed0",3)
    for s in (-1,1):
        for i in range(3):
            x=289+s*(198-8*i)
            _curve(c,[(x,131+42*i),(x-36*s,177+35*i,289+93*s,159+48*i,289,221+i*51)],
                   "b7d4da",4,.3)
    r=(.6+.4*sin(24*t)**2)
    c.save()
    c.translate(288+4*r*sin(452*t),236+2.6*r*cos(411*t))
    c.rotate(-.05+.014*sin(398*t))
    _oval(c,0,6,129,145,"132334",a=.48)
    _oval(c,4,-21,117,129,"292338")
    for side in (-1,1):
        _oval(c,side*97,22,18,29,"c17061",side*.26)
        _oval(c,side*98,23,7,16,"8c4749",side*.26)
    _body(c,[(-98,-24),(-107,-141,100,-129,99,-22),
             (100,73,55,120,0,124),(-68,115,-99,61,-98,-24)],
          ("ffdbac","eeaa80","b35e57"),"ac635e")
    _body(c,[(-103,7),(-125,-76,-102,-140,-30,-132),
             (19,-159,115,-127,108,-19),(99,5),(80,-7,68,-45,60,-66),
             (30,-40,-10,-27,-54,-35),(-21,-47,-13,-62,-10,-77),
             (-50,-47,-81,-72,-103,7)],("654051","402938","1b2136"))
    for i in range(5):
        _curve(c,[(-103+7*i,-39-11*i),(-73,-119,-17,-53,7+7*i,-116)],
               "b17368",3,.32)
    for side in (-1,1):
        c.save()
        c.scale(side,1)
        _curve(c,[(19,-7),(29,-21,56,-8,69,-4)],"583238",7)
        _curve(c,[(21,18),(33,11,48,22,62,15)],"533341",5)
        _curve(c,[(35,27),(44,30,53,30,63,24)],"995049",2,.56)
        glow(c,59,46,43,"e34445",.42+.2*level)
        for i in range(2):
            x=143+18*i+3*sin(203*t)
            _curve(c,[(x,0),(x+18,-21,x-13,-51,x-1,-73)],blue,4,.4+.5*r)
        c.restore()
    _curve(c,[(-1,15),(-4,36),(-9,43,4,43,9,38)],"b56854",4)
    _curve(c,[(-26,77),(-8,65,13,65,26,77)],"934e49",5)
    c.translate(0,5*sin(26*t))
    blanket=[(-246,277),(-235,160,-211,67,-143,64),
             (-78,95,-3,116,94,77),(203,21,229,141,250,276),
             (202,396,-172,408,-246,277)]
    _body(c,blanket,("3e9b9e","236d89","1d3d5a","13273e"),"72bfd1",3)
    c.save()
    _path(c,blanket)
    c.clip()
    for i in range(-5,6):
        x=i*58
        _curve(c,[(x,52),(x+39,144,x-68,235,x-10,383)],"83ccce",14,.2)
        y=i*56+161
        _curve(c,[(-258,y),(1,y+106,151,y-143,260,y+12)],"98ebda",7,.25)
    _curve(c,blanket[:3],"9adbd7",39,.73)
    _curve(c,blanket[:3],"236080",6,.65)
    c.restore()
    for side in (-1,1):
        for i in range(4):
            x=side*(78+16*i)
            _oval(c,x,90-5*i,10,19,"9d5847",side*.18)
            _oval(c,x,87-5*i,9,17,"efae88",side*.18)
            _oval(c,x,92-5*i,5,7,"fbd2b6",side*.18)
    c.restore()
    _thermometer(c,649,level,red)


def _cytokines(c,t):
    c.save()
    c.translate(335,14)
    c.scale(.585,.585)
    _section(c)
    c.restore()
    k=ease((t-.49)/.19)
    _label(c,"Hypotalamus",183,137,ink)
    line(c,[(288,126),(347,126),(468,199),(529,199)],pale,2.3,.74)
    pulse(c,534,199,red,.53+k*(.35+.12*sin(49*t)),11)
    glow(c,534,199,68,red,.62*k)
    _label(c,"PGE₂",268,291,red)
    line(c,[(67,563),(733,563)],"733950",110)
    line(c,[(67,563),(733,563)],"502940",93)
    for j in range(9):
        u=(j/9+t*2)%1
        _rbc(c,68+660*u,566+15*sin(j+13*t),1.04,sin(j+11*t)*.34)
    _body(c,[(74,440),(191,433,206,363,330,373),
             (560,389,672,437,727,429),(790,424,779,522,696,518),
             (405,505,197,527,78,516),(14,516,13,442,74,440)],
          ("4887a8","266484","112c48"),blue,3)
    for j in range(60):
        disk(c,93+(j*101)%615,445+((37*j)%53)+3*sin(16*t+j),2+j%3,blue,.28)
    _oval(c,549,462,86,33,"153857",.05)
    _oval(c,549,462,77,27,"255370",.05)
    for j in range(7):
        _oval(c,500+16*j,459+7*sin(j),6,9,blue,j,.32)
    _label(c,"Stěna mozkové cévy",188,363,pale)
    p=ease((t-.04)/.28)
    _label(c,"Cytokin",204,611,gold)
    for j in (-1,1):
        _curve(c,[(309+j*9,489),(309+j*4,507,310+j*5,532,310+j*26,540)],
               gold,10,.63)
    x=122+188*p
    y=570-37*p
    for j in range(5):
        disk(c,x+10*cos(tau*j/5+p),y+9*sin(tau*j/5+p),8,gold)
    pulse(c,x,y,gold,.74,8)
    for j in range(3):
        q=(t-.278-j*.038)/.11
        if 0<q<1:
            pulse(c,310+19*sin(pi*q),498-104*q,gold,sin(pi*q),7)
    for j in range(7):
        u=(t-.32-.088*j)/.32
        if 0<u<1:
            x=337+197*u
            y=407-207*u-38*sin(pi*u)
            pulse(c,x,y,red,sin(pi*u)**.52,10)


def _vessel(c,x,y,w,r,t,velocity=1):
    for inset,col in ((12,"79394e"),(7,"de796e"),(0,"5f2136"),(-4,"a23b4a")):
        line(c,[(x,y),(x+w,y)],col,2*(r+inset))
    for j in range(8):
        u=(j/8+t*velocity)%1
        _rbc(c,x+w*u,y+.38*r*sin(13*t+j),min(.96,r/20),.2*sin(12*t+j))


def _rising(c,t):
    _label(c,"Cílová teplota",235,62,gold)
    _label(c,"Skutečná teplota",572,62,blue)
    for i in range(3):
        y=333-108*i
        string(c,f"{37+i} °C",110,y+8,26,pale,0,1)
        line(c,[(131,y),(736,y)],"497086",1.7,.67)
    q=clip(.06+.94*t)
    def target(u):
        return ease((u-.13)/.24)
    def actual(u):
        return .985*ease((u-.242)/.70)
    def points(fn):
        return [(131+604*u,333-216*fn(u)) for u in (q*i/139 for i in range(140))]
    tt,aa=points(target),points(actual)
    _path(c,tt+aa[::-1])
    paint(c,gold,.13)
    c.fill()
    for pts,col,w in ((tt,gold,7),(aa,blue,4)):
        line(c,pts,col,w)
        pulse(c,*pts[-1],col,.96,8)
    line(c,[(132,388),(732,388)],pale,2,.55)
    line(c,[(721,381),(733,388),(721,395)],pale,2)
    _label(c,"Čas",698,427,pale)
    stress=ease((target(q)-actual(q))*1.6)
    _label(c,"Třes",172,480,ink)
    for j in range(5):
        pts=[(55+i*5,519+j*15+stress*6*sin(i*.91+351*t+j*.55)) for i in range(48)]
        line(c,pts,"8e4259",14)
        line(c,pts,"dc807a",9)
        line(c,pts,"f6b08d",2)
    _label(c,"Kožní céva",545,480,ink)
    _vessel(c,410,550,271,38-24*stress,t,2.12)


def _cox(c,t):
    lock=ease((t-.26)/.25)
    _label(c,"Ibuprofen",188,64,teal,ease((t-.175)/.096))
    _enzyme(c,lock)
    for j in range(3):
        u=(t-j*.323)/.315
        if not 0<=u<=1:
            continue
        z=sin(pi*u)**2
        _substrate(c,372-134*z,136+(137 if j==0 else 17)*z,-.4+.49*z)
    if t>.175:
        c.save()
        c.translate(118+120*lock,122+148*lock)
        size=ease((t-.175)/.088)
        c.scale(size,size)
        _drug(c,0,0,-.65+.54*lock)
        c.restore()
    for j in range(4):
        u=t*1.7-j*.21
        if 0<u<1:
            a=sin(pi*u)*(1-.83*ease((t-.44)/.28))
            c.save()
            c.translate(423+80*sin(pi*u),274+235*u)
            c.scale(.68,.68)
            c.push_group()
            _product(c,0,0,.4*sin(18*t+j))
            c.pop_group_to_source()
            c.paint_with_alpha(a)
            c.restore()
    _label(c,"PGE₂",487,565,red,1-.38*lock)
    _thermometer(c,649,2*(1-ease((t-.51)/.42)),gold)
    _label(c,"Cílová teplota",642,620,gold)


def _cooling(c,t):
    p=ease((t-.05)/.49)
    _body(c,[(38,256),(171,222,295,281,424,258),
             (546,234,677,258,762,249),(762,562),
             (621,588,259,576,38,571)],
          ("e09b86","98595e","713e54","402d45"))
    for j in range(52):
        x=68+(101*j)%656
        y=321+(37*j)%214
        _oval(c,x,y,14,4,"f0ae98",.8*sin(j),.25)
    for j in range(14):
        x=62+52*j
        _oval(c,x,548+5*cos(j),24,21,"d68862")
        _oval(c,x-4,543+5*cos(j),15,12,"ffbd7c",a=.53)
    outer=[(42,257),(171,222,295,281,424,258),(546,234,677,258,758,249)]
    for offset,w,col in ((25,31,"924954"),(14,22,"dc876f"),(2,12,"ffc59e")):
        c.save()
        c.translate(0,offset)
        _curve(c,outer,col,w)
        c.restore()
    _vessel(c,114,461,587,12+16*p,t,2.4)
    for j in range(3):
        x=146+213*j
        tube=[(x-28,458),(x-22,394,x-56,316,x,314),
              (x+51,310,x+21,389,x+30,458)]
        for w,col in ((17,"84334f"),(12,"e97168"),(5,"ffb586")):
            _curve(c,tube,col,w+4*p)
        for j2 in range(3):
            u=(t*2.6+j2/3)%1
            pulse(c,x-29*cos(u*pi),457-143*sin(pi*u),red,.46+.46*p,6)
    for j in range(3):
        x=249+211*j
        h=(255,253,254)[j]
        duct=[(x,h),(x-15,h+33,x+15,319,x,354)]
        for k in range(4):
            y=354+17*k
            duct += [(x-54,y+31,x-18,y-25,x+16,y),
                     (x+39,y+23,x-14,y+35,x,y+17)]
        for col,width in (("553549",15),("6dc1db",9),("b1edf0",3)):
            _curve(c,duct,col,width)
        for r in range(3):
            u=(t*3+r/3+j*.24)%1
            _drop(c,x+3*sin(6*u),345-u*82,5,p)
        u=(t*2.65+j*.25)%1
        a=ease((t-.16)/.27)
        size=(1-ease((u-.56)/.42))*ease(u/.46)
        _oval(c,x,h-5,21*size+.1,10*size+.1,"7cdfff",a=a)
        for k in range(4):
            v=clip((u-.42-k*.045)/.44)
            pulse(c,x+v*(k-1.6)*17,h-9-v*94,blue,a*sin(pi*v),4.4)
    for j in range(3):
        x=145+j*210
        _label(c,("Teplo","Pot","Teplo")[j],x if j!=1 else x+103,70,
               red if j!=1 else blue,.52+.48*p)
        for k in range(2):
            u=(t*3.0+k*.5+j*.29)%1
            pts=[(x+9*sin(8*v+22*t+j),233-144*v)
                 for v in (u*(i+10)/24 for i in range(15))]
            a=(.25+.75*p)*sin(pi*u)
            line(c,pts,red,4.2,a)
            px,py=pts[-1]
            line(c,[(px-9,py+12),(px,py),(px+9,py+12)],red,4,a)
    _label(c,"Rozšíření cév v kůži",402,618,ink,p)


def _tube(c,pts,width):
    for offset,col in ((6,"4a2137"),(3,"d88380"),(0,"a13b50"),(-5,"e65b58")):
        _curve(c,pts,col,width+offset)
    c.save()
    c.translate(-2,-3)
    _curve(c,pts,"ffc4a0",max(2,width*.17),.52)
    c.restore()


def _renal(c,t):
    pg=1-.92*ease((t-.165)/.32)
    contraction=ease((t-.284)/.358)
    slow=ease((t-.475)/.39)
    # Integrate the fall in flow speed so the red cells never move backwards.
    u=clip((t-.284)/.358)
    clock=t-.66*(.358*(u**3-.5*u**4)+max(0,t-.642))
    # Capsule and lumen of the tubule are continuous.
    _body(c,[(329,226),(414,72,671,132,683,321),
             (691,404,636,427,681,465),(706,486,736,489,760,492),
             (760,563),(664,556,647,496,574,517),
             (434,564,315,497,302,411),(268,353,283,282,329,226)],
          ("679ab9","407d9a","1b3d60","15334b"),"abdcea",4)
    _body(c,[(329,274),(428,105,642,155,653,329),
             (658,411,610,444,666,481),(708,510,732,505,759,509),
             (759,546),(675,539,640,473,571,494),
             (422,547,267,416,329,274)],
          ("13314f","225478","1d4967"),blue,2)
    for j in range(15):
        a=-2.3+j*.303
        if .57<a<1.09:
            continue
        _oval(c,485+183*cos(a),340+174*sin(a),14,5,"173b59",a+pi/2,.67)
    _tube(c,[(348,408),(232,410,242,512,66,493)],29)
    for j in range(4):
        u=(j/4+clock*2.2)%1
        _rbc(c,323-257*u,411+88*ease(u/.82),.57,-.41)
    h=37-20*contraction
    vessel=[(83,241),(160,240,256,216,320,278)]
    _tube(c,vessel,2*(h+6))
    line(c,[(84,241),(175,236),(248,236)],"7b3042",2*h)
    for j in range(5):
        u=(j/5+clock*2.1)%1
        _rbc(c,85+237*u,240-6*sin(pi*u)+37*u**4+sin(t*22+j)*h*.29,
             min(.87,h/20),.54*u**3)
    _label(c,"Přívodná tepénka",184,159,ink)
    _label(c,"Prostaglandiny",175,364,red)
    for j in range(7):
        x=97+j*26
        pulse(c,x,314+8*sin(j+t*17),red,pg,6.6)
    _label(c,"Klubíčko vlásečnic",508,88,ink)
    # Curved capillary loops remain inside the capsule. Only water and
    # small solutes are illustrated on the blue, extravascular side.
    strands=[
        [(321,278),(395,282,382,194,449,210),(524,217,471,326,539,285),
         (620,233,647,346,580,382),(535,410,449,352,427,414),(411,459,365,442,338,404)],
        [(338,274),(424,277,376,382,445,367),(510,347,477,210,542,221),
         (587,228,573,276,558,304),(523,371,639,353,585,422),
         (537,482,490,456,474,403),(458,363,372,414,336,406)],
        [(348,283),(355,196,505,239,458,296),(412,349,478,303,531,346),
         (605,416,509,443,468,386),(426,331,420,411,361,388),
         (315,367,358,308,397,333),(431,354,394,415,337,406)]]
    for i,pts in enumerate(strands):
        _tube(c,pts,24-i)
        c.save()
        c.set_dash((8,76),-480*clock+i*21)
        _curve(c,pts,"ffd9b6",6,.92-.58*slow)
        c.restore()
    for j in range(10):
        u=(j/10+t*1.25)%1
        angle=-1.87+j*.383
        radius=118+43*ease(u/.53)
        angle+=ease((u-.48)/.52)*(.87-angle)
        x=485+radius*cos(angle)
        y=342+.97*radius*sin(angle)
        _drop(c,x,y,6,sin(pi*u)*(1-slow*(.25 if j%4==0 else .97)))
    for j in range(5):
        u=(t*1.88+j/5)%1
        _drop(c,592+164*u,472+53*ease(u/.92),7,
              sin(pi*u)*(1-slow*(.16 if j%4==0 else 1)))
    _label(c,"Filtrát",683,609,blue)
    _drop(c,70,585,15-5*ease(t/.45))
    _label(c,"Nedostatek tekutin",231,594,blue)
    c.save()
    c.translate(88,80)
    c.scale(.62,.62)
    _drug(c,0,0,-.4+.22*sin(t*12))
    c.restore()
    _label(c,"Ibuprofen",208,87,teal)
    _label(c,"Méně krve",168,428,red,contraction)


def draw(c,i,t):
    c.save()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    (_chills,_cytokines,_rising,_cox,_cooling,_renal)[i](c,t)
    c.restore()
