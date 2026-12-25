"""Animated cross-sections for the six allergy chapters."""
from art import *
from brain import _wash, _stroke, _shape, _oval, _path, _section


def _ball(c,x,y,r,col,a=1):
    if a<.002:
        return
    disk(c,x,y,r,col,a)
    disk(c,x+r*.1,y+r*.18,r*.82,bg,.16*a)
    disk(c,x-r*.28,y-r*.35,r*.26,ink,.68*a)


def _pollen(c,x,y,r,angle,a=1):
    glow(c,x,y,r*2.7,gold,.3*a)
    for k in range(13):
        d=k*tau/13+angle
        dx,dy=r*cos(d),r*sin(d)
        line(c,[(x+.85*dx,y+.85*dy),(x+1.24*dx,y+1.24*dy)],gold,r*.12,a)
        disk(c,x+1.24*dx,y+1.24*dy,r*.12,gold,a)
    _ball(c,x,y,r,gold,a)
    for k in range(8):
        d=k*tau/8+angle
        disk(c,x+r*cos(d)*.64,y+r*sin(d)*.64,r*.104,'79471c',.66*a)


def _eye(c,x,y,open_,side=1):
    c.save()
    c.translate(x,y)
    c.scale(side,1)
    eye=[(-42,2),(-24,-32*open_+10,9,-38*open_+10,44,0),
         (12,14+9*open_,-18,11+9*open_,-42,2)]
    _shape(c,eye,'f8ece0','cd7463',2)
    c.save()
    _path(c,eye)
    c.clip()
    disk(c,-13,-2,18,'233047')
    disk(c,-13,-2,15,'3e8793')
    disk(c,-13,-2,10,'0c1d32')
    disk(c,-18,-9,4,ink)
    c.restore()
    _stroke(c,eye[:2],'3c2734',5)
    _stroke(c,[(-44,-36),(-31,-49,7,-53,43,-35)],'452c38',8)
    c.restore()


def _symptoms(c,t):
    # Profile, iris and eyebrows are articulated separately from the face.
    c.save()
    c.translate(0,3*sin(tau*4*t))
    head=[(526,510),(483,530,408,519,410,478),(411,452,388,460,395,428),
          (368,406,400,404,388,373),(371,368,336,366,344,345),
          (361,315,386,286,385,261),(374,221,380,176,399,147),
          (462,43,692,30,725,214),(742,336,659,376,674,479),
          (676,528,741,541,754,594),(448,594),(535,539),(526,510)]
    _shape(c,head,_wash(381,280,692,386,'ffc99b','e9a47e','b9695c','783d49'),'f0ac89')
    _stroke(c,[(526,510),(557,496,598,465,614,417)],'8b4140',7,.47)
    _shape(c,[(379,187),(341,126,431,21,573,49),(716,54,784,160,737,303),
              (721,360,664,404,674,452),(625,414,631,348,599,323),
              (567,319,581,235,551,206),(522,169,469,196,446,133),
              (436,161,402,183,379,187)],
           _wash(568,42,605,401,'43657a','20354c','16243c'),'65879b')
    for k in range(7):
        _stroke(c,[(414+k*12,140-10*k),(465+k*14,19,698+6*k,73,691+7*k,246+9*k)],
                '7b9ba8',2.4,.28)
    _oval(c,610,324,37,61,_wash(568,307,649,343,'e39a74','ffc391','d5876c'),'9c5048',2)
    _stroke(c,[(608,349),(582,319,627,278,628,315),(630,337,614,336,615,365)],'b76757',7)
    a=ease((t-.18)/.27)
    glow(c,405,349,86,'fe5243',a*.8)
    _stroke(c,[(371,364),(387,349,397,373,409,351)],'864043',6)
    _stroke(c,[(400,332),(425,324,436,355,414,362)],'aa5d4f',3)
    _stroke(c,[(392,424),(416,429,431,413,455,426)],'a74d52',8)
    _stroke(c,[(401,435),(413,440,428,435,435,432)],'ffd0aa',4)
    glow(c,453,259,71,'fe5944',.62*a)
    blink=exp(-(((t*6+.5)%1-.5)/.052)**2)
    _eye(c,450,255,1-.93*blink-.11*a)
    _stroke(c,[(410,260),(428,278,467,272,477,266)],blue,4,a)
    for j in range(4):
        u=(t-.23-j*.183)/.154
        if 0<u<1:
            y=268+131*u*u
            x=424+15*sin(3*u)
            _stroke(c,[(421,270),(424,280,x-2,y-14,x,y)],'c7f2ff',3,.63*sin(pi*u))
            _ball(c,x,y,7,blue,sin(pi*u))
    dr=(t*4.6)%1
    _oval(c,383,363+11*dr,5+2*dr,6+12*dr,'a2e3fd',None,1,a*(1-ease((dr-.86)/.14)))
    _shape(c,[(443,544),(520,580,640,571,687,509),(725,528,750,548,764,599),
              (383,599),(393,577,415,561,443,544)],_wash(484,534,528,612,'60aebe','326384','234365'),'73becc')
    c.restore()
    # Flowers sway around their stems. Particles follow short inspiration streams.
    x=136+10*sin(t*16)
    _stroke(c,[(107,595),(184,460,91,396,x,319)],'4eaa93',9)
    for s,y in ((1,487),(-1,532)):
        _shape(c,[(131,y),(125+s*33,y-70,136+s*57,y-63,125+s*87,y-71),
                  (119+s*78,y-11,146+s*41,y-18,131,y)],
               _wash(110,y-66,147,y,'58c3a6','22666a'),'53b9a2')
    for j in range(11):
        c.save()
        c.translate(x,317)
        c.rotate(j*tau/11+.06*sin(t*16))
        _oval(c,47,0,42,16,_wash(11,0,93,0,'bd849c','ffdbce','fff9e6'),'f2c0b9')
        c.restore()
    for j in range(69):
        r=sqrt(j)*3.95
        _ball(c,x+r*cos(j*2.4),317+r*sin(j*2.4),5,gold)
    for j in range(14):
        u=(t*3.47+j*.618)%1
        z=sin(pi*u)
        xx=x+(382-x)*u
        yy=317+46*u-(61+55*sin(j*4.4))*z+15*sin(j+u*7)*z
        _pollen(c,xx,yy,5+j%4,t*10+j,ease(8*u)*ease(10*(1-u)))


def _ige(c,x,y,angle):
    c.save()
    c.translate(x,y)
    c.rotate(angle)
    _oval(c,0,0,13,9,blue,'cff3ff',1.2)
    for side in (-1,1):
        p=[(side*4,-3),(side*4,-25),(side*25,-53)]
        line(c,p,'6c519e',9)
        line(c,p,purple,6)
        line(c,[(side*17,-28),(side*32,-48)],'dfc8ff',5)
        disk(c,side*25,-53,4,'e4caff')
    c.restore()


def _mast(c,t):
    link=ease((t-.08)/.25)
    cx,cy=400,399
    r=174+2*sin(22*t)
    glow(c,cx,cy,254,'5797b7',.38)
    edge=[]
    for j in range(145):
        a=tau*j/144
        d=r+3*cos(7*a+t*14)+1.4*cos(18*a)
        edge.append((cx+d*sin(a),cy-d*cos(a)))
    _shape(c,edge,_wash(243,239,527,547,'487f9e','254162','333257'),'91dbe5',6)
    _oval(c,383,430,77,64,_wash(356,364,402,496,'74649a','503d76','35234c'),'977aba',3)
    for j in range(43):
        d=sqrt(j)*8
        disk(c,383+1.13*d*cos(j*2.4),430+d*sin(j*2.4),2+j%5,purple,.3)
    for j in range(27):
        a=2.4*j
        d=108+40*sin(j*2.97)**2
        x,y=cx+d*sin(a),cy-d*cos(a)
        if hypot(x-383,y-430)<93:
            continue
        _oval(c,x,y,15,14,'552c4f','ce7384',1.6)
        for k in range(4):
            _ball(c,x+6*sin(1.57*k+t*4),y+6*cos(1.57*k+t*4),4,red)
    for j in range(10):
        a=(j+.5)*tau/10
        x,y=cx+r*sin(a),cy-r*cos(a)
        if j in (0,9):
            a=(1 if j==0 else -1)*(.17-.28*link)
        _ige(c,x,y,a)
    x=400+52*(1-link)
    y=67+107*link
    glow(c,x,y,80,gold,.47)
    for k in range(9):
        _ball(c,x+23*cos(k*2.4),y+11*sin(k*2.4),11,gold)
    _ball(c,x,y,15,gold)
    for s in (-1,1):
        pulse(c,400+s*54,234,red,exp(-((t-.36)/.047)**2),12)
    # Individual vesicles fuse with the membrane before discharging their contents.
    for j in range(12):
        a=(-1)**j*(.82+.31*(j%6)+.14*(j//6))
        u=(t-.366-j*.041)/.215
        if u<-.42:
            continue
        d=r-52+47*ease((u+.42)/.42)
        x,y=cx+d*sin(a),cy-d*cos(a)
        _oval(c,x,y,18,18,'6f3a5b','ffc6b4',2,1-ease(u/.23))
        for k in range(6):
            b=k*tau/6
            f=max(u,0)
            dx=(9+71*f)*cos(b)+f*(118+13*k)*sin(a)
            dy=(9+64*f)*sin(b)-f*(114+9*k)*cos(a)
            q=ease((u+.42)*9)*(1-ease((u-.69)/.39))
            q*=ease(min(x+dx-30,770-x-dx,y+dy-30,615-y-dy)/32)
            _ball(c,x+dx,y+dy,4+4*ease(f*2),red,q)
    string(c,'IgE',222,141,28,purple,1)
    line(c,[(273,135),(308,135),(337,193)],purple,2)
    string(c,'Žírná buňka',400,614,28,pale,1,.5)


def _drug(c,x,y,r,a=1):
    glow(c,x,y,3*r,teal,.33*a)
    for k in range(6):
        _ball(c,x+.71*r*cos(k*tau/6),y+.51*r*sin(k*tau/6),r*.5,teal,a)
    _ball(c,x,y,.68*r,teal,a)


def _h1(c,x,y,size,active):
    # Helical transmembrane bundle in a schematic cutaway.
    c.save()
    c.translate(x,y)
    c.scale(size,size)
    for i in range(-3,4):
        s=1 if i>0 else -1
        upper=(i*22,-67+48*exp(-i*i*.53))
        lower=(i*22+s*(17*active-7),63+11*sin(i*3))
        line(c,[upper,lower],'143754',25)
        line(c,[upper,lower],'488cb3',20)
        line(c,[(upper[0]-4,upper[1]),(lower[0]-4,lower[1])],blue,7)
        for k in range(6):
            u=(.5+k)/6
            a=upper[0]*(1-u)+lower[0]*u
            b=upper[1]*(1-u)+lower[1]*u
            line(c,[(a-8,b+3),(a+7,b-4)],'bde6f8',2.4,.72)
    glow(c,0,74,60,gold,active*.5)
    c.restore()


def _blood(c,x,y,w,t,leak=0):
    c.save()
    c.rectangle(x,y,w,106)
    c.clip()
    c.set_source(_wash(x,y,x,y+106,'471f3d','9b474f','4a2038'))
    c.paint()
    for i in range(int(w/62)+2):
        a=x+((t*560+i*63)%(w+100))-50
        b=y+51+10*sin(3*i+t*9)
        _oval(c,a,b,25,14,_wash(a,b-14,a,b+14,'ff9982','cd524e','852f47'),'ff8b79',1.4)
        _oval(c,a,b-1,14,7,'a13a4a')
    for s in (0,1):
        b=y+13+80*s
        n=round(w/102)
        for i in range(n):
            a=x+w*(i+.5)/n
            hw=w/(2*n)-leak*(1-s)*6
            g=_wash(a,b-11,a,b+10,'95d4de','4c809c','29516a')
            _shape(c,[(a-hw,b-10),(a+hw,b-10),(a+hw,b+10),(a-hw,b+10)],g,'94c1da',1.2)
            _oval(c,a,b,21,6,'264363','74a6bf',1)
    c.restore()


def _swelling(c,t):
    act=ease((t-.1)/.2)
    swell=ease((t-.32)/.58)
    glow(c,400,372,335,'74cbfa',swell*.48)
    nerve=[(143,149),(263,115,334,209,424,166),(536,113,571,155,722,133)]
    for p,w in [(nerve,19),([(328,165),(269,160,257,219,129,213)],10),
                ([(431,162),(370,200,371,219,301,226)],9)]:
        _stroke(c,p,'2c6e7c',w+5)
        _stroke(c,p,blue,w)
        _stroke(c,p,'b7f4ec',w*.23)
    _h1(c,163,146,.49,act)
    _ball(c,163-58*(1-act),126-77*(1-act),10,red)
    glow(c,163,126,35,red,.5*act)
    for j in range(14):
        q=t*16+j
        x=126+j*41+8*cos(q)
        y=407-49*sin(j*2.4)-62*swell+12*sin(q)
        _ball(c,x,y,6,red,.9)
    for j in range(4):
        u=(t*7-j*.08)%1
        if u<.5:
            f=2*u
            x=143+281*f
            y=(1-f)**3*149+3*f*(1-f)**2*115+3*f*f*(1-f)*209+f**3*166
        else:
            f=2*u-1
            x=424+298*f
            y=(1-f)**3*166+3*f*(1-f)**2*113+3*f*f*(1-f)*155+f**3*133
        pulse(c,x,y,gold,act*(1-.19*j),11-j)
    _blood(c,50,476,700,t,act)
    _h1(c,409,486,.49,act)
    _ball(c,409-58*(1-act),466-77*(1-act),10,red)
    glow(c,409,466,35,red,.5*act)
    for j in range(42):
        u=(t*3+j*.457)%1
        x=150+j%6*100+u*42*sin(j*8+9*t)
        y=508-u*(158+84*swell+15*sin(j))
        _ball(c,x,y,4+4*u,'93ddff',act*ease(u*12)*ease((1-u)*6))
    string(c,'Nervové zakončení',715,78,27,blue,1,1)
    string(c,'Céva',400,618,27,pale,1,.5)
    string(c,'H1',69,158,26,blue,1)
    string(c,'Otok',400,303,29,'aee7ff',1,.5,swell)


def _block(c,t):
    leave=ease((t-.285)/.16)
    bind=ease((t-.35)/.209)
    active=1-bind
    for side in (-1,1):
        for j in range(13):
            x=400+side*(104+j*20)
            for s in (-1,1):
                y=313+s*54+2*sin(20*t+j)
                for k in (-1,1):
                    a=x+4*k
                    line(c,[(a,y),(a+2*sin(j+t*17),y-s*24),(a-2,y-s*36),(a,y-s*47)],'497e97',5)
                _ball(c,x,y,9,blue)
    _h1(c,400,313,1.27,active)
    for j in range(19):
        x=64+((j*93+t*161)%664)
        y=87+sin(j*3.71+t*12)*25+101*((j*.613)%1)
        _ball(c,x,y,8+j%5,red)
    _ball(c,400-152*leave,265-96*leave+6*leave*sin(t*16),19,red)
    _drug(c,400+169*(1-bind),259-160*(1-bind),24,ease((t-.20)/.117))
    for j in range(2):
        u=(t*8+j*.5)%1
        pulse(c,400+16*sin(tau*u),404+105*u,gold,active*sin(pi*u),12)
    string(c,'H1',400,342,30,ink,1,.5)
    string(c,'Aktivní receptor',400,574,29,gold,1,.5,1-ease((t-.31)/.107))
    string(c,'Neaktivní receptor',400,574,29,teal,1,.5,ease((t-.455)/.13))


def _brain(c,x,y,scale):
    c.save()
    c.translate(x,y)
    c.scale(scale,scale)
    c.translate(-400,0)
    _section(c)
    c.restore()


def _sleep(c,t):
    # A magnified receptor is shown alongside the cerebral section.
    bound=ease((t-.37)/.19)
    tired=ease((t-.575)/.256)
    _blood(c,50,73,700,t)
    _brain(c,277,204,.65)
    string(c,'Krev',400,55,26,pale,1,.5)
    for j in range(12):
        u=(t*1.83+j*.361)%1
        y=122+ease((u-.325)/.418)*(213+57*sin(7*j))
        x=106+(j*71)%327+107*u+10*sin(t*18+j)
        _drug(c,x,y,10,ease(13*u)*ease(5*(1-u)))
    line(c,[(420,333),(540,307),(571,307)],blue,2)
    disk(c,422,333,20,bg,.72)
    c.arc(422,333,20,0,tau)
    stroke(c,teal,2.4)
    disk(c,649,307,88,bg,.94)
    c.arc(649,307,88,0,tau)
    stroke(c,blue,2.4)
    _h1(c,649,314,.72,1-bound)
    _drug(c,649-87*(1-bound),284-162*(1-bound),15,ease(t/.18))
    string(c,'H1',649,412+14,26,blue,1,.5)
    # Upper lid descends as the receptor occupancy increases.
    c.save()
    c.translate(636,532)
    c.scale(1.63,1.63)
    _oval(c,0,0,64,40,_wash(-40,-31,39,47,'ffc99b','e9a47e','a35858'))
    blink=exp(-(((t*5+.42)%1-.5)/.075)**2)
    _eye(c,0,5,(1-tired)*(1-blink)-.12*tired)
    c.restore()
    string(c,'Ospalost',636,614,27,pale,1,.5,tired)


def _barrier(c,t):
    line(c,[(400,51),(400,593)],blue,1.7,.34)
    for j,(center,name) in enumerate(((211,'Difenhydramin'),(589,'Fexofenadin'))):
        x=center-163
        string(c,name,center,70,29,ink,1,.5)
        _blood(c,x,115,326,t)
        # Tight junctions and astrocytic processes bordering the capillary.
        for k in range(3):
            a=x+54+109*k
            _oval(c,a,231,53,10,'305c6f','65a1b9',1.8)
            _stroke(c,[(a,236),(a,255,a+14,262,a+15,275)],'457285',7)
        _brain(c,center,284,.438)
        for k in range(14):
            u=(t*1.52+k*.382)%1
            q=ease((u-.27)/.44)
            a=x+33+((k*75)%195)+47*u+11*sin(13*t+k)
            b=161+12*sin(k*7+14*t)
            if j==0:
                b+=q*(188+64*((k*.724)%1))
            else:
                # The large majority remain in blood, with very limited entry.
                if k==4:
                    b+=q*205
                else:
                    b+=32*exp(-((u-.42)/.13)**2)
            _drug(c,a,b,10,ease(15*u)*ease(7*(1-u)))
        string(c,'Snadný průnik' if j==0 else 'Minimální průnik',center,611,27,teal,1,.5)


def draw(c,i,t):
    c.save()
    c.rectangle(25,25,750,600)
    c.clip()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    (_symptoms,_mast,_swelling,_block,_sleep,_barrier)[i](c,t)
    c.restore()
