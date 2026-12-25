"""A handover at the nurses' station. Six wordless or briefly captioned beats."""
from art import *


def _fade(t,start,end,ramp=.065):
    return ease((t-start)/ramp)*ease((end-t)/ramp)


def _fill(c,col,a=1):
    if isinstance(col,str):
        paint(c,col,a)
    else:
        x,y,u,v=c.path_extents()
        g=cairo.LinearGradient(x,y,x+.38*(u-x),v)
        for i,k in enumerate(col):
            g.add_color_stop_rgba(i/(len(col)-1),*rgb(k),a)
        c.set_source(g)
    c.fill()


def _round(c,x,y,w,h,r):
    c.new_path()
    for j,(xx,yy) in enumerate(((x+w-r,y+r),(x+w-r,y+h-r),(x+r,y+h-r),(x+r,y+r))):
        c.arc(xx,yy,r,(j-1)*pi/2,j*pi/2)
    c.close_path()


def _rect(c,x,y,w,h,r,col,a=1):
    _round(c,x,y,w,h,r)
    _fill(c,col,a)


def _oval(c,x,y,u,v,col,angle=0,a=1):
    c.save()
    c.translate(x,y)
    c.rotate(angle)
    c.scale(u,v)
    c.arc(0,0,1,0,tau)
    _fill(c,col,a)
    c.restore()


def _path(c,pts):
    c.new_path()
    c.move_to(*pts[0])
    for xy in pts[1:]:
        if len(xy)==2:
            c.line_to(*xy)
        else:
            c.curve_to(*xy)


def _shape(c,col,*pts):
    _path(c,pts)
    c.close_path()
    _fill(c,col)


def _curve(c,col,w,*pts,a=1):
    _path(c,pts)
    stroke(c,col,w,a)


def _station(c,t):
    _rect(c,20,20,760,602,8,("366077","25475f","142a43"))
    _rect(c,54,49,294,310,9,"10283f")
    _rect(c,63,58,276,289,6,("5779a2","76afc0","f0c196"))
    for j in range(10):
        x=63+j*28
        y=215-49*sin(j*4.4)
        _rect(c,x,y,23,329-y,2,"547587")
        for k in range(4):
            _rect(c,x+6,y+9+k*17,8,6,1,"eecca0",.53)
    for j in range(6):
        _rect(c,62,58+14*j,278,9,2,"e4f6fb",.33)
    _rect(c,197,58,9,286,1,"25526b")
    _rect(c,62,257,280,8,2,"204159")
    _rect(c,510,49,239,282,7,"143147")
    for x in (515,631):
        _rect(c,x,54,111,135,4,("5d798b","435d76"))
        _rect(c,x+14,162,34,6,3,"a1bdc9")
    for j in range(11):
        x=523+j*19
        y=221+(j*13)%14
        _rect(c,x,y,16,294-y,2,("6b9aad","7d7e9c","669890")[j%3])
        _rect(c,x+3,y+8,10,15,2,"bdd4d8")
        disk(c,x+8,285,3,"1b3148")
    _rect(c,490,297,267,13,3,"6f99ac")
    _rect(c,362,239,123,136,6,"1a334a")
    _rect(c,369,247,109,120,3,"7093a0")
    for i in range(3):
        x=375+29*i
        y=259+25*i
        _rect(c,x,y,39,47,1,("dbdacf","e9c086","b3cfda")[i])
        disk(c,x+18,y+3,3,"8b4551")
        for j in range(3):
            line(c,[(x+6,y+14+8*j),(x+31-4*j,y+14+8*j)],"5f8490",2,.68)
    # Continuously sweeping second hand.
    x,y=425,133
    disk(c,x+3,y+5,57,"102840",.7)
    disk(c,x,y,56,"91a9b5")
    disk(c,x,y,52,"e5eeea")
    for j in range(12):
        u=cos(tau*j/12)
        v=sin(tau*j/12)
        line(c,[(x+42*u,y+42*v),(x+47*u,y+47*v)],"36536a",2.5)
    for a,h,w,col in ((-3.57,27,5,"17324a"),(-1.85+.031*t,38,3,"17324a"),(-1.5+1.88*t,42,1.8,"ce6261")):
        line(c,[(x,y),(x+h*cos(a),y+h*sin(a))],col,w)
    disk(c,x,y,4,"ce6261")
    glow(c,140,130,210,"e9fdff",.17)
    _rect(c,20,388,760,178,4,"17334b")
    for x in (52,494):
        _rect(c,x,404,242,141,5,"36546b")
        for y in (415,466):
            _rect(c,x+10,y,222,46,2,"4e6f80")
            _rect(c,x+86,y+12,68,6,3,"a1bfca")


def _eye(c,x,y,side,senior,look,down,blink,worry):
    c.save()
    c.translate(x,y)
    c.scale(side,1)
    w=13.8 if side<0 else 11.6
    h=6.1*(1-blink)*(.91+.14*worry)
    _oval(c,0,2,w+5,10,"b46e64",a=.26)
    top=[(-w,1),(-7,1-h*1.41,6,-h*1.38,w,-.4)]
    if h>.25:
        c.save()
        _path(c,top+[(6,h*1.28,-7,h*.85,-w,1)])
        paint(c,"fef4df")
        c.fill_preserve()
        c.clip()
        iris=side*look*5
        disk(c,iris,down*4,5.9,"394c48" if senior else "63352e")
        disk(c,iris+.7,down*4,3.8,"251f2d")
        disk(c,iris-1,down*4-2,1.7,"fff8eb")
        c.restore()
    _curve(c,"472c34",2.5,*top)
    _curve(c,"ae6859",1.3,(-5,10),(4,11,w+1,7,w+4,4),a=.7 if senior else .3)
    _curve(c,"54363a",4.3,(-w-1,-14-worry*7),(0,-17-worry*4,6,-21,w+5,-12))
    if senior:
        for j in range(2):
            _curve(c,"a4675c",1.3,(w+2,2+j*4),(w+10,1+j*8))
    c.restore()


def _head(c,t,senior,look,down,worry,talk,smile,nod):
    c.save()
    c.translate(5*look,6*down+nod)
    c.rotate(.115*down+.012*sin(17*t)+nod*.009)
    hair=("9c9996","68606a","333444") if senior else ("81503e","52312e","2c202c")
    strand="ded5c7" if senior else "b17455"
    if not senior:
        _oval(c,-48,-65,38,32,hair,-.47)
        _curve(c,strand,2,(-78,-67),(-76,-97,-34,-98,-27,-81),a=.49)
    _oval(c,-7,-13,70,83,hair,-.16)
    _oval(c,-58,10,12,22,("efb48c","ba6c60"),-.25)
    _curve(c,"9d5a50",2,(-61,15),(-69,-4,-57,-5,-56,6))
    disk(c,-60,28,4,"e4e6d6")
    skin=("fad7ac","eeb18d","cc816b") if senior else ("ffddb7","f4b588","d67c62")
    _shape(c,skin,(-55,-27),(-52,-75,18,-87,49,-49),
           (62,-33,55,-12,59,8),(60,35,47,68,27,78),
           (11,90,-21,68,-39,50),(-53,30,-60,-5,-55,-27))
    _oval(c,-24,24,20,11,"ec7868",.07,.23)
    _oval(c,45,22,10,9,"dd7664",a=.24)
    _shape(c,hair,(-52,12),(-64,-14,-87,-67,-17,-83),
           (19,-104,66,-65,60,-26),(47,-31,39,-48,32,-60),
           (10,-35,-22,-52,-44,-15),(-49,-6,-45,2,-52,12))
    for i in range(5):
        _curve(c,strand,1.7,(-66+2*i,-23-i*7),(-54,-75-i*4,15,-52-i*6,27,-66-i*2),a=.41)
    blink=0
    for j in range(5):
        z=.089+j*.197+.048*senior+.013*sin(j*4)
        blink=max(blink,1-ease(abs(t-z)/.008))
    for s,x in ((-1,-13),(1,37)):
        _eye(c,x,0,s,senior,look,down,blink,worry)
    _shape(c,"d9876d",(14,2),(24,25),(11,27))
    _curve(c,"ac6357",1.9,(10,25),(12,30,18,28,23,25))
    if senior:
        for x,w in ((-14,43),(37,37)):
            _round(c,x-w/2,-11,w,27,10)
            stroke(c,"29344b",2.6)
            _curve(c,"e0ebf9",1.4,(x-12,-6),(x-3,-6),a=.78)
        _curve(c,"29344b",3,(7,0),(13,-3,15,-3,19,0))
        line(c,[(-35,-5),(-57,-9)],"29344b",3)
        _curve(c,"a36055",1.5,(-13,31),(-21,37,-21,47,-20,51),a=.68)
    k=talk*(3.4+3*sin(270*t)+1.2*sin(105*t))
    m=4*worry-5*smile
    _shape(c,"963e42",(-5,45+m),(6,40,17,42,31,44+m),
           (21,49+1.4*k,8,51+1.3*k,-5,45+m))
    _curve(c,"652e3b",2.3,(-5,45+m),(9,45+k,21,45+k,31,44+m))
    if k>1:
        _oval(c,14,46+k*.33,8,k*.4,"652c3a")
    _curve(c,"ffcfaf",1.7,(7,49+k),(14,51+k,20,50+k,22,49+k))
    c.restore()


def _nurse(c,t,senior,worry,talk,look,down,smile,nod):
    c.save()
    c.translate(588 if senior else 217,266)
    c.scale(-.97 if senior else 1,.97 if senior else 1)
    c.translate(9*worry,9*worry+2.6*sin(27*t+senior))
    c.rotate(.033*worry+.007*sin(t*16+senior))
    cloth=("a79ad6","7767ac","453d78") if senior else ("56c9c2","268c9b","105267")
    trim=purple if senior else teal
    shade="453872" if senior else "13516a"
    _shape(c,cloth,(-143,350),(-123,180),(-129,134,-118,119,-89,112),
           (-33,90),(27,91),(111,124),(129,135,123,180,118,219),
           (123,350))
    _shape(c,("924f4e","c97964","f5b490"),(-34,29),(25,56),(26,88),
           (38,102),(11,151),(-45,98),(-29,89))
    _curve(c,shade,19,(-41,95),(7,161),(38,100))
    _curve(c,trim,5,(-44,87),(9,152),(37,93))
    _curve(c,shade,6,(-91,143),(-64,181,-73,268,-90,329),a=.47)
    for side in (-1,1):
        c.save()
        c.scale(side,1)
        _shape(c,cloth,(92,115),(132,121,140,158,150,219),
               (84,231),(81,206,93,185,89,158))
        line(c,[(90,219),(144,209)],trim,3,.6)
        c.restore()
    # Pen, stitched pocket and an anonymous clipped badge.
    _rect(c,-70,183,12,77,5,"16324a")
    _rect(c,-68,179,8,19,3,"c2d7de")
    _rect(c,-84,207,80,74,7,shade,.35)
    line(c,[(-82,206),(-7,206)],trim,3,.7)
    _rect(c,-63,202,59,46,4,"dfeced")
    _rect(c,-43,195,22,13,3,"61788a")
    disk(c,-49,220,7,"6595a4")
    _oval(c,-49,233,10,6,"6595a4")
    for j in range(3):
        line(c,[(-34,219+7*j),(-13-3*j,219+7*j)],"7792a5",2.4)
    _head(c,t,senior,look,down,worry,talk,smile,nod)
    c.restore()


def _palm(c,x,y,angle,scale=1,point=0,spread=0):
    """Local positive X follows the metacarpals from wrist to fingertips."""
    c.save()
    c.translate(x,y)
    c.rotate(angle)
    c.scale(scale,scale)
    skin=("ffdbb0","e7a37d","c47461")
    _shape(c,skin,(-6,-13),(16,-14,19,-24,42,-20),(55,-18,57,15,39,20),
           (24,23,9,13,-6,13))
    for j,length in reversed(tuple(enumerate((46,50,45,36)))):
        base=-14+j*9
        x1=43-j
        reach=length*(1-(.69 if j else 0)*point)
        dy=(j-1)*spread*5+3
        c.save()
        c.translate(x1,base)
        c.rotate((j-1.6)*.05)
        _shape(c,skin,(-9,-5),(reach*.52,-7,reach-5,dy-5,reach,dy-4),
               (reach+8,dy-3,reach+7,dy+5,reach,dy+5),
               (reach*.6,dy+4,reach*.25,6,-6,5))
        _curve(c,"9d5848",1.3,(-2,5),(reach*.24,4,reach*.73,dy+5,reach,dy+5),a=.58)
        _oval(c,reach-1,dy-1,4,2.4,"f9c5ab",.19)
        c.restore()
    _shape(c,skin,(4,-5),(6,-13,25,-35+7*point,37,-37+9*point),
           (42,-38+9*point,46,-28+7*point,39,-24+7*point),
           (31,-20+5*point,29,-11,29,-6))
    _curve(c,"a65e50",1.6,(7,3),(15,0,29,3,33,12),a=.44)
    c.restore()


def _forearm(c,sleeve,elbow,wrist,angle,point=0,spread=0):
    # Solid top sleeves meet a tapered, foreshortened forearm.
    for p,q,w1,w2 in ((sleeve,elbow,23,21),(elbow,wrist,21,14)):
        dx,dy=q[0]-p[0],q[1]-p[1]
        c.save()
        c.translate(*p)
        c.rotate(atan2(dy,dx))
        l=hypot(dx,dy)
        _shape(c,("efa67f","ffcc9f","d48b6e"),(0,-w1),(l,-w2),
               (l+14,-w2,l+14,w2,l,w2),(0,w1),
               (-w1, w1,-w1,-w1,0,-w1))
        c.restore()
    _palm(c,*wrist,angle,.92,point,spread)


def _bubble(c,x,y,w,text,tail,tint,a,thought=False):
    if a<.004:
        return
    c.save()
    c.translate(0,7*(1-a))
    _rect(c,x+3,y+6,w,65,21,"081729",.44*a)
    if thought:
        disk(c,tail,y+73,7,tint,.85*a)
        disk(c,tail-11,y+87,4,tint,.71*a)
    else:
        _path(c,[(tail-17,y+57),(tail+7,y+88),(tail+12,y+57)])
        paint(c,tint,a)
        c.fill()
    _rect(c,x,y,w,65,21,tint,a)
    string(c,text,x+w/2,y+42,28,"11283c",1,.5,a,w-29)
    c.restore()


def _dialogue(c,i,t):
    _station(c,t)
    # A slow turn towards the other nurse precedes each reply.
    ans=ask=point=think=fact=firm=0
    if i==0:
        q=_fade(t,.29,.49,.08)+_fade(t,.78,1.16,.11)
        worry=.74+.16*sin(17*t)
        gl=1-1.42*q
        teacher_look=.48+.45*ease((t-.52)/.13)
        gesture=.21*_fade(t,.09,.62,.22)
    elif i==2:
        ask=_fade(t,.16,.50)
        ans=_fade(t,.52,.87)
        gl=1-_fade(t,.04,.89,.12)
        teacher_look=_fade(t,.10,.95,.12)
        worry=.57-.49*ease((t-.44)/.28)
        gesture=.93*_fade(t,.10,.50,.13)
    elif i==3:
        point=_fade(t,.015,.498,.13)
        think=_fade(t,.225,.584,.095)
        fact=_fade(t,.59,1.09,.11)
        gl=.28+.64*_fade(t,.12,1.18,.15)
        teacher_look=.23+.69*_fade(t,.42,.88,.14)
        worry=.28+.7*think-.21*fact
        gesture=0
    else:
        firm=_fade(t,.285,.87,.10)
        gl=.76-.66*ease((t-.08)/.19)+.65*ease((t-.87)/.15)
        teacher_look=.88-.65*ease((t-.73)/.18)
        worry=.19*(1-ease(t/.18))
        gesture=_fade(t,.22,.79,.17)
    talk1=ask*_fade(t,.18,.407) + firm*_fade(t,.322,.665)
    talk2=ans*_fade(t,.56,.67,.026)+point*_fade(t,.075,.22,.04)
    nod=3.1*sin(17*t)+5*sin(49*t)*ans+4*sin(32*t)*fact
    _nurse(c,t,False,worry,talk1,.9-.54*gl,gl,.6*ans+.66*fact,nod)
    _nurse(c,t,True,.25*point,talk2,teacher_look,1-teacher_look,
           .47*ans+.38*teacher_look,2.5*sin(18*t)+5*sin(41*t)*ans)
    # A few millimetres of movement at the edge of the page, then still hands.
    _rect(c,20,553,760,85,3,("9baeb1","7a939e","566b7a"))
    line(c,[(25,560),(775,560)],ink,2,.48)
    _oval(c,401,590,192,24,"1c384f",a=.33)
    _shape(c,("32536a","254356"),(298,549),(481,545),(520,602),(275,612))
    _shape(c,("feefd3","d4e6df"),(307,551),(473,546),(503,599),(289,606))
    for j in range(5):
        y=562+8*j
        disk(c,323-j*2,y,2,"488789")
        line(c,[(334,y),(454+13*sin(3*j),y-3)],"526c7c",1.6,.74)
    _rect(c,362,545,49,10,3,"90a7b3")
    # Far arms are visible beside the clipboard.
    jitter=worry*3.2*sin(85*t)
    _forearm(c,(323,489),(264,549),(309+jitter,584),.10,.37)
    c.save()
    c.translate(800,0)
    c.scale(-1,1)
    _forearm(c,(321,479),(259,532),(304+27*point,574-5*point),.09,.16+.84*point)
    hand=ans*.92
    _forearm(c,(102,477),(107,549-28*hand),(178+9*hand,563-89*hand),-.05-1.17*hand,.18,.43*hand)
    c.restore()
    _forearm(c,(111,486),(114,553-16*gesture),(162+jitter,570-100*gesture),
             -.036-gesture*(1.03 if i==2 else 1.54),.44*(1-gesture),.85*gesture)
    if i==2:
        _bubble(c,65,54,302,"Kdo to převezme?",265,"a1f2de",ask)
        _bubble(c,514,61,133,"Já.",565,"d8c8ff",ans)
    if i==3:
        _bubble(c,494,55,244,"A čas kontroly?",579,"d8c8ff",_fade(t,.028,.252))
        _bubble(c,60,55,272,"Nezvládám to.",215,"ffd1bd",think,True)
        _bubble(c,81,55,227,"Chybí čas.",215,"bcf3e5",fact,True)
    if i==4:
        _bubble(c,42,55,323,"Zůstaňme u předání.",236,"b9f4e3",firm)


def _check(c,x,y,p,col):
    p=clip(p)*3
    if p<=0:
        return
    pts=[(x,y),(x+8*clip(p),y+9*clip(p))]
    if p>1:
        pts.append((x+8+18*(p-1)/2,y+9-22*(p-1)/2))
    line(c,pts,col,5)


def _handover(c,t):
    _rect(c,20,20,760,612,3,("45667a","284961","18364d"))
    for i in range(9):
        line(c,[(0,20+i*83),(770,i*83-31)],blue,1,.13)
    c.save()
    c.translate(380,325)
    c.rotate(-.048+.025*ease(t))
    c.translate(-380,-325)
    _rect(c,112,71,564,545,28,"102337")
    _rect(c,108,58,559,546,25,("569b9f","22616b","184157"))
    _rect(c,133,80,510,507,4,"97b5b2")
    _rect(c,131,75,510,505,4,("fffdf2","f6f1dc","e9e9d8"))
    _rect(c,298,58,170,54,13,"253c50",.33)
    _rect(c,295,54,170,51,13,("ebf4ee","829dac","bdd3d9"))
    _rect(c,319,69,120,14,7,"546a75")
    _rect(c,325,72,108,8,4,"24394b")
    string(c,"Předání služby",169,168,36,"18384d",1)
    line(c,[(167,190),(598,190)],"668997",2)
    for j,title in enumerate(("Co se změnilo?","Co zbývá?","Kdo to převezme?")):
        y=233+115*j
        emph=(0,_fade(t,.31,.73,.11),_fade(t,.71,1.13,.11))[j]
        _rect(c,163,y-36,445,93,9,"f6c465",emph*.34)
        _round(c,177,y-22,27,27,5)
        stroke(c,"6c8594",2.4)
        if j==0:
            _check(c,179,y-11,1,"047e78")
        string(c,title,226,y,29,"193d54",1)
        line(c,[(226,y+46),(587,y+46)],"86a6ae",1.8)
    string(c,"Přesun na jiný pokoj",226,270,26,"286375")
    c.restore()
    # Fingertip points at the blank writing line, without covering its heading.
    q=ease((t-.08)/.47)
    r=ease((t-.63)/.21)
    x=664-67*ease(t/.18)+9*sin(16*t)
    y=340+87*q+117*r+5*sin(20*t)
    c.save()
    c.translate(x,y)
    c.scale(-1,1)
    c.rotate(-.169)
    _oval(c,46,16,131,40,bg,a=.13)
    _shape(c,("edac84","f9c598","b7705f"),(-286,-53),(-257,-28,4,-21,8,-20),
           (8,21),(-231,47),(-275,47))
    _palm(c,0,0,0,1.56,1)
    _rect(c,-238,-50,153,100,12,("21979e","13556b"))
    _rect(c,-102,-49,7,98,3,teal,.69)
    c.restore()


def _tea(c,t):
    x,y=650,233
    _oval(c,x+11,y+37,111,101,"1b141e",.2,.47)
    disk(c,x,y,108,"b79176")
    _oval(c,x,y,106,106,("efe3c9","9e7155","e2bf97"))
    disk(c,x,y,90,"ae8e75")
    disk(c,x,y,85,"dfc8a9")
    _curve(c,"653e37",22,(689,276),(731,291,698,351,662,311))
    _curve(c,"a4b7aa",16,(688,272),(728,289,693,346,657,309))
    _curve(c,"efe5d6",5,(698,277),(723,291,691,338,669,319))
    _oval(c,x-4,y-5,79,79,("fdefce","cabb9d","9cafa3"))
    disk(c,x-4,y-5,72,"72564c")
    _oval(c,x-3,y-2,69,67,("77362b","a74d20","e89b35"))
    for r in (55,62):
        c.arc(x-3,y-2,r,3.54+.06*sin(t*16),4.77)
        stroke(c,"ffe1a0",3,.55)
    for k in range(10):
        th=1.36+k*.093
        disk(c,x+60*cos(th),y+61*sin(th),1+k%3,"ffd07b",.73)
    # Tea bag string and label.
    _curve(c,"f5d399",2,(655,248),(606,277,569,318,590,366))
    c.save()
    c.translate(592,373)
    c.rotate(-.27)
    _rect(c,-16,-11,32,42,3,("fbc880","c6734d"))
    disk(c,0,-6,3,"8f554c")
    _oval(c,0,9,5,10,"934d39",.62)
    c.restore()
    for k in range(6):
        u=(t*2.7+.168*k)%1
        pts=[]
        for j in range(23):
            v=u*.78+j/95
            xx=x-16+(k%3)*16+14*sin(v*9+t*8+k*.49)+9*v
            pts.append((xx,228-177*v))
        _curve(c,"f9f2d8",9+u*5,*pts,a=.09*sin(u*pi))
        _curve(c,"fff5e0",3,*pts,a=.24*sin(u*pi))


def _pen(c,x,y,a):
    c.save()
    c.translate(x,y)
    c.rotate(a)
    _oval(c,122,57,139,28,bg,.31,.14)
    # Heel of the writing hand, then pen, then index and thumb.
    _shape(c,("efa67f","ffcc9f","bc7264"),(37,13),(63,-5,117,-28,166,19),
           (210,46,242,65,338,83),(353,192),(219,142,156,98,122,96),
           (61,85,32,58,37,13))
    _oval(c,67,49,39,14,"bf7962",.58)
    _shape(c,"496171",(0,0),(31,-9),(31,9))
    _shape(c,"f2d58c",(10,0),(33,-9),(33,9))
    _rect(c,30,-10,232,20,7,("7bacc1","17455b","0e3149"))
    for dx in (35,46,199,254):
        _rect(c,dx,-10,4,20,2,"e9c180")
    _rect(c,185,-10,66,5,2,"f5da9a")
    _shape(c,("efb58a","c27760"),(28,0),(25,-11,36,-16,48,-17),
           (78,-24,119,-26,142,-6),(120,3),(93,-7,79,0,45,6),
           (33,11,26,6,28,0))
    _oval(c,39,-5,10,7,"fbd2b9",-.4)
    _curve(c,"a56552",2,(67,-15),(70,-10,72,-7,72,-3),a=.7)
    _shape(c,("ffce9d","e79470","bf7462"),(136,44),(114,48,94,46,87,33),
           (78,18,53,31,42,21),(26,8,36,-6,55,-4),
           (67,-3,78,2,114,5),(132,6,142,28,149,38))
    _oval(c,50,5,12,8,"f9c5a6",.28)
    _curve(c,"ac6457",2,(80,9),(79,12,76,15,76,22))
    _shape(c,("d69473","945862","583854"),(198,24),(227,43,222,90,183,135),
           (330,204),(363,55))
    for i in range(4):
        _curve(c,"f7cc96",3,(211+i*9,37+i*2),(230+i*9,66,210+i*9,116,194+i*9,131+i*3),a=.43)
    c.restore()


def _journal(c,t):
    _rect(c,0,0,800,650,2,("a56a4c","6f453d","412c38"))
    for i in range(39):
        y=i*19-86
        _curve(c,"e5ac76",1+i%3,(7,y),(248,y+69,565,y+19,800,y+130),a=.118)
    glow(c,424,202,475,"eb9d53",.29)
    _tea(c,t)
    c.save()
    c.translate(280,320)
    c.rotate(-.072)
    c.translate(-280,-320)
    _rect(c,86,83,440,523,18,"321f24",.6)
    _rect(c,72,65,446,521,18,("498287","29646d","133c49"))
    _rect(c,89,82,415,492,11,"a18666")
    _rect(c,89,76,415,489,10,"d1b894")
    _rect(c,89,71,414,489,10,("fff3d3","f9efd6","e9d8b8"))
    _shape(c,"b65b50",(451,71),(475,71),(475,151),(463,142),(451,151))
    for j in range(15):
        y=105+j*30
        disk(c,107,y,6,"815745")
        line(c,[(74,y+8),(108,y)],"825c4b",7,.65)
        line(c,[(74,y+5),(108,y-2)],"dad1bb",5)
        line(c,[(123,y+12),(436 if j<2 else 475,y+12)],"628e92",1.3,.28)
    _curve(c,"648e78",2.4,(166,151),(187,135,205,127,253,119))
    for j in range(6):
        _oval(c,184+j*11,133-3*j+(-1)**j*6,10,4,"49745f",.37 if j%2 else -.87)
    string(c,"Po směně",267,147,30,"3c5a5b",1)
    # Move the nib across one ruled line at a time, lifting between entries.
    px,py=204,217
    for j,words in enumerate(("Zvládla jsem…","Zeptala jsem se…","Příště zkusím…")):
        start=.033+.282*j
        progress=ease((t-start)/.203)
        y=232+j*120
        _round(c,143,y-22,27,27,6)
        stroke(c,"547f77",2.3)
        _check(c,145,y-11,ease((t-start+.027)/.051),"10736b")
        c.select_font_face("Adwaita Sans",cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD)
        c.set_font_size(29)
        w=c.text_extents(words).x_advance
        c.save()
        c.rectangle(189,y-34,w*progress+1,46)
        c.clip()
        string(c,words,189,y,29,"244659",1)
        c.restore()
        if t>=start-.033:
            px=189+w*progress
            py=y-6+3.4*sin(323*t)
            if j<2:
                slide=ease((t-start-.203)/.046)
                px-=w*slide
                py+=120*slide-19*sin(pi*slide)
    rest=ease((t-.805)/.142)
    _pen(c,px+(521-px)*rest,py+(535-py)*rest,.17+.14*rest+.018*sin(19*t))
    c.restore()


def draw(c,i,t):
    c.save()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    _round(c,32,29,736,590,32)
    c.clip()
    if i==1:
        _handover(c,t)
    elif i==5:
        _journal(c,t)
    else:
        zoom=1+.028*ease(t)+(.044*_fade(t,.148,.765,.221) if i==3 else 0)
        c.save()
        c.translate(300,326)
        c.scale(zoom,zoom)
        c.translate(-300,-326)
        _dialogue(c,i,t)
        c.restore()
    c.restore()
    _round(c,32,29,736,590,32)
    stroke(c,"b5e3ef",2,.26)
