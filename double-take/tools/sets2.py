from kit import *
from sets1 import hill,AUT,GRN
def picnic():
    sky([(0,'#c9d6df'),(.34,'#d8ecf2'),(.46,'#86c2ea'),(.7,'#3a88d4')],.9); sun((-.65,-.6,.8),3.7,(1,.88,.7),2.5); light((10,-9,6),(0,0,1),7,300,(.8,.88,1))
    zf=lambda x,y:.22*mn.noise(Vector((x*.22,y*.22,4)))+max(0,y-3)*.09
    n=60; v=[(x*.5-15,y*.35-9,zf(x*.5-15,y*.35-9)) for y in range(n+1) for x in range(n+1)]; P(mk(v,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)],80),mat('#5f8038',1,bump=.8,scale=6))
    bl=lambda x,y:abs(x+.1)<4.15 and -4.55<y<-.35
    grass(-13,13,-8.5,11.8,88000,['#6b9440','#86a94c','#53792f'],lambda x,y:None if bl(x,y) else zf(x,y),.26)
    hill(24,7.2,['#8a4a26','#b5621f','#7c7a34'],5); hill(16,3.4,['#a8501f','#c98524','#5f7a33'],11); 
    with tag('tower'):
        if not d('tower'): t=tex('brick','#8a8078','#a0968c',2.0); cyl(.8,2.5,t,(-4.3,21.5,3.1),r2=.72); lathe([(.95,0),(1.0,.12),(.95,.3)],mat('#7d736a',.9),(-4.3,21.5,5.5)); [box((.3,.3,.3),mat('#7d736a',.9),(-4.3+.82*cos(a),21.5+.82*sin(a),5.9)) for a in [i*pi/4 for i in range(8)]]; box((.35,.1,.7),BLACK(),(-4.3,20.72,4.4))
    def bal(c):
        for i in range(12):
            a0=i/12*2*pi; v=[];f=[]
            for k in range(17):
                t=k/16; r=1.25*(sin(t*pi*.94+.06)**.75 if t<.55 else sin(.55*pi*.94+.06)**.75*(1-((t-.55)/.45)**1.6*.78)); z=1.5-2.9*t
                for j in range(4): a=a0+j/3*2*pi/12; q=r*(1+.035*sin(j/3*pi)); v.append((q*cos(a),q*sin(a),z))
            for k in range(16):
                for j in range(3): p=k*4+j; f.append((p,p+1,p+5,p+4))
            P(mk(v,f,60),mat(c[i%2],.6))
        box((.5,.5,.4),tex('siding','#a87842','#5e3f1e',6),(0,0,-2.15)); [tube([(x*.24,y*.24,-1.95),(x*.2,y*.2,-1.4)],.012,BLACK()) for x in(-1,1) for y in(-1,1)]
    with tag('balloon'): at(lambda:bal(['#6a3f94','#e0b22a'] if d('balloon') else ['#b3261f','#e0b22a']),(7.2,14,7.7),1.0)
    def kite(): extr([[(0,1),(.62,.15),(0,-1),(-.62,.15)]],.02,mat('#1d6fb0',.6),(0,0,0),(pi/2,0,0),bv=.003); extr([[(0,1),(.62,.15),(0,.15)],[(0,.15),(0,-1),(-.62,.15)]],.025,mat('#e0a51a',.6),(0,-.005,0),(pi/2,0,0),bv=.003)
    K=(1.75,6,6.75); at(kite,K,1.0,0,0,.5); tail=[(K[0]-.45+.16*sin(i*.9),6,K[2]-.95-.17*i) for i in range(12)]; tube(tail,.014,mat('#f4f1ea',.6)); bow=lambda i:[extr([[(0,0),(s*.3,.17),(s*.3,-.17)]],.02,mat(['#c92a55','#e0a51a'][i%2],.7),(tail[i][0],5.97,tail[i][2]),(pi/2,0,0),bv=.002) for s in(-1,1)]
    bow(2); bow(4)
    with tag('kite'):
        if not d('kite'): bow(6); bow(8); bow(10); bow(11)
    tree(-7.3,3.2,1.7,AUT,zf(-7.3,3.2),3); tree(7.6,3.8,1.75,['#a8281c','#c9431f','#8a1f1a'],zf(7.6,3.8),8)
    # blanket
    n=40; W=lambda x,y:zf(x,y)*.6+.13+.025*sin(x*2.1+y)+.02*sin(y*3.3); xs=[-4+8*i/n for i in range(n+1)]; ys=[-4.4+4*i/n for i in range(n+1)]
    fold=d('cloth'); v=[]
    m=tex('check','#b3262a','#f1ece0',1.6,.95,.25)
    def sheet(fd):
        v=[]
        for y in ys:
            for x in xs:
                q=x-y-(4+4.4-.95); 
                if fd and q>0: x2,y2=x-q,y+q; v.append((x2,y2,W(x2,y2)+.05+.06*min(1,q*3)))
                else: v.append((x,y,W(x,y)))
        P(mk(v,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)],80),m)
    sheet(fold); TAG['cloth']=[]
    with tag('cloth'): box((1.1,1.1,.01),m,(3.45,-3.85,W(3.45,-3.85)-.05),bv=0)
    B=lambda x,y:W(x,y)+.01
    with tag('wink'): at(lambda:rocky('#e0701a',wink=d('wink')),(-1.75,-1.7,B(-1.75,-1.7)),1.6,.1)
    # basket
    def bas():
        w=tex('siding','#b07c40','#4f3113',5.2,.7,1); lathe([(.72,0),(.9,.95),(.84,.95),(.68,.05),(0,.05)],w,sc=(1.15,.8,1),seg=40); [tor(.9,.05,WOOD('#a06c34'),(0,0,.95),sc=(1.15,.8,1))]; tube([(1.02*cos(a),0,.95+.95*sin(a)) for a in [i/20*pi for i in range(21)]],.055,WOOD('#a06c34'))
    at(bas,(.75,-1.35,B(.75,-1.35)),1.05)
    with tag('basket'): at(lambda:blob(.72,mat('#1d5f9c' if d('basket') else '#e0b22a',.9,bump=.5,scale=20),(0,0,.95),.22,1.6,(1.28,.88,.3),4,4),(.75,-1.35,B(.75,-1.35)),1.05)
    at(lambda:(bottle(R0(2))),(1.45,-1.1,B(1.5,-1.2)+.45),.85,0,0,.25)
    # pie
    def pie():
        lathe([(0,0),(.62,0),(.75,.16),(.72,.16),(.6,.03),(0,.03)],mat('#f0ece2',.3,kind='ceramic'));cut=d('pie'); a1=2*pi*(.82 if cut else 1); N=48
        def wedge(r,z0,z1,m):
            v=[(0,0,z0),(0,0,z1)]; 
            for i in range(N+1): a=-.95+a1*i/N; v+=[(r*cos(a),r*sin(a),z0),(r*cos(a),r*sin(a),z1)]
            f=[(0,2+2*i,4+2*i) for i in range(N)]+[(1,5+2*i,3+2*i) for i in range(N)]+[(2+2*i,3+2*i,5+2*i,4+2*i) for i in range(N)]+[(0,1,3,2),(0,2+2*N,3+2*N,1)]; P(mk(v,f,30),m)
        wedge(.62,.03,.17,mat('#8f1f3a',.25,kind='ceramic')); 
        for s in(0,1):
            for i in range(-3,4):
                L=math.sqrt(max(.01,.64**2-(i*.17)**2)); pts=[(-L+2*L*k/14,i*.17) for k in range(15)]; pts=[(x,y) if s==0 else (y,x) for x,y in pts]; seg=[]
                for x,y in pts:
                    an=(math.atan2(y,x)+.95)%(2*pi)
                    if not cut or an<a1: seg.append((x,y,.19+.015*s))
                    elif len(seg)>1: tube(seg,.036,mat('#c9893c',.5,bump=.4),sc=(1,1,1)); seg=[]
                    else: seg=[]
                if len(seg)>1: tube(seg,.036,mat('#c9893c',.5,bump=.4))
        for i in range(34):
            a=-.95+2*pi*i/34
            if (a+.95)<a1: ball(.075,mat('#c9893c',.5,bump=.4),(.66*cos(a),.66*sin(a),.19),(1,1,.75))
    with tag('pie'): at(pie,(2.75,-2.0,B(2.75,-2.0)),1.1)
    def mel():
        v=lambda r:[(r*cos(a),-r*sin(a)) for a in [i/24*pi for i in range(25)]]; [extr([v(r)],h,m,(0,y,.0),(pi/2,0,0),bv=.01) for r,h,m,y in((.95,.4,mat('#2f6b34',.35),0),(.88,.41,mat('#dfe8c0',.5),0),(.81,.42,mat('#d13a45',.35,bump=.5,scale=20),0))]
        r=R0(5)
        with tag('melon'):
            if not d('melon'): [ball(.045,BLACK(),(q*cos(a),-.215,-q*sin(a)),(.7,.4,1.2)) for q,a in((.62,.35),(.62,.85),(.62,1.35),(.62,1.85),(.62,2.35),(.62,2.8),(.36,.7),(.36,1.57),(.36,2.4))]
    at(mel,(.55,-3.35,B(.55,-3.35)+.78),.95,.1,-.25)
    def lem():
        lathe([(.2,0),(.27,.85),(.25,.85),(.185,.05),(0,.05)],GLASS()); lathe([(0,.06),(.18,.06),(.235,.7),(0,.7)],mat('#e0567c' if d('drink') else '#f2cf3a',.3,emit=.5)); cyl(.17,.03,mat('#f4dd62',.5),(.25,0,.86),(pi/2,0,.3)); tube([(.0,.0,.1),(-.14,0,1.15)],.022,mat('#c92a35',.4))
    with tag('drink'): at(lem,(1.62,-2.95,B(1.62,-2.95)),1.12)
    at(lambda:apple(R0(3)),(-.15,-2.5,B(-.15,-2.5)),.85); at(lambda:apple(R0(1)),(-.55,-3.6,B(-.5,-3.6)),.85,1)
    [box((.7,.5,.12),mat('#d9a860',.9,bump=.6,scale=20),(2.35+.05*i,-.95,B(2.4,-1.0)+.06+.16*i),(0,0,.2+.2*i),.05) for i in range(3)]
    def ant(): k=mat('#1a1210',.25); [ball(q,k,(x,0,.09),(1.2,1,1)) for x,q in((-.11,.07),(0,.05),(.1,.06))]; [tube([(x,0,.08),(x+.02,s*.09,.13),(x+.03,s*.15,0)],.01,k) for x in(-.04,.01,.06) for s in(-1,1)]
    with tag('ant'):
        if not d('ant'): [at(ant,(-3.4+i*.5,-3.75+.12*(i%2),B(-3.4+i*.5,-3.75)),1.35,.15) for i in range(3)]
    def fly(): k=BLACK(); ball(.05,k,(0,0,0),(1,3.2,1)); [P(mk([(0,.1,0),(s*.5,.35,.25),(s*.55,.02,.3),(0,-.02,0),(s*.38,-.32,.18),(0,-.12,0)],[(0,1,2,3),(3,2,4,5)],0),mat('#d9681a',.6)) for s in(-1,1)]; [ball(.045,mat('#f4f1ea',.5),(s*.42,.18,.26),(1,1,.3)) for s in(-1,1)]
    with tag('butterfly'):
        if not d('butterfly'): at(fly,(-.1,-1.6,3.05),1.0,.25,1.0)
    def mush(c): lathe([(.14,0),(.11,.2),(.1,.42),(.05,.45)],mat('#efe6d2',.7)); lathe([(.05,.4),(.34,.38),(.38,.44),(.3,.62),(.14,.73),(0,.76)],mat(c,.3,kind='paint')); [ball(.045,mat('#f6f2e8',.7),(.27*cos(a)*q,.27*sin(a)*q,.76-.24*q*q),(1,1,.4)) for a,q in((-.6,1),(-1.5,.95),(-2.4,1),(-1.0,.45),(-2.2,.5),(.5,.7))]
    with tag('mush'): at(lambda:mush('#8a5a2c' if d('mush') else '#b3201c'),(-5.5,-4.1,zf(-5.5,-4.1)),1.5); at(lambda:mush('#8a5a2c' if d('mush') else '#b3201c'),(-4.95,-4.55,zf(-4.95,-4.55)),.95)
    def fl(c): tube([(0,0,0),(.03,0,.4),(0,0,.72)],.022,mat('#4b7230',.8)); [ball(.085,mat(c,.7),(.12*cos(a),-.02,.75+.12*sin(a)),(1,.45,1)) for a in [i*pi/3 for i in range(6)]]; ball(.07,mat('#e0a51a',.8,bump=.8,scale=40),(0,-.05,.75))
    with tag('bfly'): [at(lambda:fl('#7a4fb0' if d('bfly') else '#f4f1ea'),(5.15+i*.42,-3.9-.25*(i%2),zf(5.2+i*.4,-3.9)),1.25,.1*i) for i in range(3)]
    def sq(): m=FUR('#9a5a2a'); ball(.22,m,(0,0,.26),(.85,.9,1.2)); ball(.15,m,(-.05,-.08,.6),(1.1,1,.95)); [lathe([(.045,0),(0,.13)],m,(-.05+s*.08,-.05,.7)) for s in(-1,1)]; ball(.025,BLACK(),(-.1,-.215,.63)); ball(.025,BLACK(),(.03,-.22,.63)); [ball(.15-.006*i,m,(.26+.1*sin(i*.55),.08,.12+i*.12)) for i in range(7)]; ball(.12,FUR('#efe0c8'),(0,-.12,.3),(.8,.7,1.2)); at(lambda:acorn(R0(1)),(-.05,-.3,.32),.35)
    with tag('sq'):
        if not d('sq'): at(sq,(-4.9,.4,zf(-4.9,.4)),1.5,.1)
    cyl(.1,2.5,WOOD('#6b4522'),(4.95,.6,zf(4.95,.6)-.1))
    def sign(s): extr([[(-.85,-.25),(.6,-.25),(.92,0),(.6,.25),(-.85,.25)] if s>0 else [(.85,-.25),(-.6,-.25),(-.92,0),(-.6,.25),(.85,.25)]],.1,WOOD('#b0804a'),(0,0,0),(pi/2,0,0),bv=.02); text('TRAIL',.33,mat('#3a2413',.8),(-.08*s,-.06,0),(pi/2,0,0),.008)
    with tag('fox'): at(lambda:sign(-1 if d('fox') else 1),(4.95,.48,zf(4.95,.6)+2.05),1.05)
    cloud(-9.5,30,12.6,1.25,seed=3); cloud(1.5,32,13.2,.9,seed=6)
    cam((0,-18.5,6.6),(0,0,2.45),42)
LAB4=dict(tower='The mountain tower',balloon='The hot air balloon',pie='A slice of the pie',melon='The watermelon seeds',drink='The lemonade',ant='The ants',basket='The cloth in the basket',butterfly='The butterfly',mush='The mushrooms',kite='The kite tail',bfly='The flowers',sq='The squirrel',cloth='A corner of the blanket',wink='Rocky is winking',fox='The trail sign')
def holiday():
    sky([(0,'#2a1c14'),(1,'#5a4634')],.5); light((-5,-11,9),(0,1,2),5,900,(1,.8,.58)); light((8,-10,7),(1,0,2),6,420,(1,.72,.5)); light((0,-13,4),(0,0,2),7,260,(.85,.85,1))
    box((20,.3,11),mat('#2c5a52',.85,bump=.1),(0,2.3,5.5),bv=0); [box((.05,.02,11),mat('#234b45',.85),(-9.75+i*.75,2.14,5.5),bv=0) for i in range(27)]; cr=mat('#e9e2d2',.45); box((20,.2,1.7),cr,(0,2.15,.85),bv=.02); box((20,.35,.14),cr,(0,2.1,1.75),bv=.03); [box((1.5,.06,1.05),cr,(-9+i*1.8,2.05,.9),bv=.03) for i in range(11)]
    box((22,14,.2),tex('plank','#8f5c34','#4a2b14',.62,.35,.35),(0,-4.5,-.1),bv=0)
    # window
    X,Z=-1.2,4.7; box((2.9,.06,3.1),mat('#141d3d',.5,emit=.35),(X,2.1,Z),bv=0); r=R0(2)
    [ball(.028,mat('#f4f7ff',.5,emit=1.5),(X+r.uniform(-1.3,1.3),2.05,Z+r.uniform(-1.0,1.4)),(1,.3,1)) for _ in range(38)]
    with tag('moon'):
        extr([circ(.34)] if not d('moon') else [[(.34*cos(a),.34*sin(a)) for a in [pi*.5+i/20*pi*1.0 for i in range(21)]]+[(.17*cos(a)-.0,.34*sin(a)) for a in [pi*1.5-i/20*pi for i in range(21)]]],.02,mat('#fff3c9',.5,emit=2.2),(X+.75,2.03,Z+.85),(pi/2,0,0),bv=.002)
    extr([[(-1.42,-1.52),(1.42,-1.52),(1.42,-1.05)]+[(1.42-i*.142,-1.12+.12*sin(i*.33+.5)) for i in range(21)]],.02,mat('#dfe8f6',.9,emit=.3),(X,2.04,Z),(pi/2,0,0),bv=.002)
    [ball(q,mat('#e6eefa',.9,emit=.3),(X-.55,2.0,z),(1,.35,1)) for q,z in((.42,Z-.95),(.28,Z-.4))]; [ball(.03,BLACK(),(X-.55+s*.09,1.87,Z-.34)) for s in(-1,1)]; lathe([(.045,0),(0,.2)],mat('#e07a1a',.6,emit=.2),(X-.55,1.9,Z-.42),(pi/2,0,.7))
    with tag('snow'):
        if not d('snow'): c=mat('#b3201c',.6,emit=.12); box((.62,.1,.07),c,(X-.55,1.93,Z-.16),bv=.01); box((.4,.1,.36),c,(X-.55,1.93,Z+.03),bv=.02)
    for a,b,c,q in((0,1.58,3.3,.16),(0,-1.6,3.6,.18),(0,0,2.9,.07)): box((c,.3,q),cr,(X+a,1.98,Z+b),bv=.02)
    for x in(-1.5,1.5): box((.16,.28,3.2),cr,(X+x,1.98,Z),bv=.02)
    box((.07,.2,3.1),cr,(X,1.98,Z)); vel=mat('#8f1f26',.95,bump=.3)
    for s in(-1,1):
        v=[];f=[]; n=36
        for i in range(n+1):
            for k in range(13): t=k/12; w=1.25*(1-.62*sin(min(1,t*1.55)*pi*.5) if t<.62 else .38+.25*(t-.62)); x=X+s*(1.95-w*i/n); v.append((x,1.68-.1*sin(i*1.25),Z+1.75-3.55*t))
        for i in range(n):
            for k in range(12): a=i*13+k; f.append((a,a+13,a+14,a+1))
        P(mk(v,f,80),vel)
    tube([(X-2.2,1.65,Z+1.8),(X+2.2,1.65,Z+1.8)],.06,BRASS()); [ball(.11,BRASS(),(X+s*2.25,1.65,Z+1.8)) for s in(-1,1)]
    # fireplace
    F=4.75; bk=tex('brick','#8a3a2a','#9f4a36',2.6); 
    box((1.2,1.6,3.5),bk,(F-1.75,1.4,1.75)); box((1.2,1.6,3.5),bk,(F+1.75,1.4,1.75)); box((2.3,1.6,1.0),bk,(F,1.4,3.0)); box((2.4,.2,2.6),mat('#1a1210',.95),(F,2.0,1.3),bv=0); box((5.2,2.6,.16),mat('#7d736a',.8,bump=.3),(F,.9,.08)); mw=WOOD('#6b3d1e'); box((5.4,1.9,.24),mw,(F,1.25,3.62),bv=.05); box((5.0,1.8,.16),mw,(F,1.3,3.42)); box((4.9,.6,5.5),mat('#e4dcc8',.7,bump=.1),(F,2.0,6.5))
    [cyl(.16,1.7,mat('#4a2e1a',.95,bump=1,scale=8),(F-.85,1.0+j*.28,.32+j*.02),(0,pi/2,0)) for j in(0,1)]; cyl(.15,1.5,mat('#4a2e1a',.95,bump=1,scale=8),(F-.75,1.15,.58),(0,pi/2,.15))
    def flame(x,h,w,c,e,y): lathe([(w*.6,0),(w,h*.22),(w*.72,h*.5),(w*.3,h*.8),(0,h)],mat(c,.5,emit=e),(x,y,.55),(0,.0,0),(1,.35,1))
    big=not d('fire')
    light((F,.7,1.0),(F,-3,.6),.8,85,(1,.45,.15))
    with tag('fire'):
        for x,h,w in(((-.5,1.0,.24),(-.05,1.15,.32),(.45,.95,.27)) if big else ((-.15,.62,.2),(.3,.48,.17))): flame(F+x,h,w,'#ff5a0a',2.1,1.25); flame(F+x,h*.62,w*.6,'#ffae1a',3.2,1.05)
    def stock(c): m=mat(c,.95,bump=.8,scale=30); extr([[(-.2,0),(.2,0),(.2,-.75),(.55,-.95),(.58,-1.18),(.4,-1.28),(-.05,-1.22),(-.2,-.95)]],.16,m,(0,0,0),(pi/2,0,0),bv=.07); box((.52,.3,.24),mat('#f4f0e6',1,bump=1,scale=30),(0,0,.0),bv=.09)
    at(lambda:stock('#a81d22'),(F-1.75,.38,3.25)); at(lambda:stock('#1f6b45'),(F+1.55,.38,3.25))
    with tag('stock'):
        if not d('stock'): at(lambda:stock('#c9932a'),(F-.15,.38,3.25))
    def can(h,c): lathe([(.17,0),(.2,.05),(.07,.12),(.06,.2),(.13,.26),(0,.26)],BRASS()); cyl(.085,h,mat(c,.5),(0,0,.24)); lathe([(0,0),(.045,.07),(.03,.16),(0,.25)],mat('#ffb347',.5,emit=9),(0,0,.27+h))
    at(lambda:can(.6,'#efe6d0'),(F-2.2,.9,3.74),1.1); at(lambda:can(.6,'#efe6d0'),(F+2.2,.9,3.74),1.1)
    with tag('candle'):
        if not d('candle'): at(lambda:can(.4,'#a81d22'),(F-1.62,.85,3.74),1.1)
    leaves([(F-1.1+i*.28,.7,3.85,.16) for i in range(9)],.17,['#1f4f33','#2f6b45'],4,1500); [ball(.06,mat('#b3201c',.2,kind='paint'),(F-1.0+i*.25,.52,3.9+.05*(i%3))) for i in range(9)]
    box((2.3,.1,1.75),GOLD(),(F,1.62,5.3),bv=.04)
    with tag('pic'):
        box((2.0,.04,1.45),mat('#8fc0dc',.7) if not d('pic') else mat('#e8b46a',.7),(F,1.57,5.3),bv=0)
        if not d('pic'): [extr([[(a,-.72),(b,-.72),((a+b)/2,t)]],.02,mat(c,.8),(F,1.54-.01*i,5.3),(pi/2,0,0),bv=.001) for i,(a,b,t,c) in enumerate(((-1,.35,.35,'#5a7a68'),(-.3,1,.15,'#3f6350')))]; cyl(.14,.02,mat('#fff0b0',.6),(F+.6,1.54,5.72),(pi/2,0,0),bv=.002)
        else: box((2.0,.02,.55),mat('#2a5f86',.6),(F,1.54,4.85),bv=0); extr([[(.02,-.4),(.02,.5),(.5,-.4)],[(-.04,-.4),(-.04,.35),(-.4,-.4)]],.02,mat('#f4f0e6',.8),(F,1.53,5.3),(pi/2,0,0),bv=.001); extr([[(-.5,-.42),(.6,-.42),(.4,-.6),(-.35,-.6)]],.02,mat('#7c1f28',.6),(F,1.52,5.3),(pi/2,0,0),bv=.001)
    # tree
    TX,TY=-5.1,.1; pine(TX,TY,2.25,.25,seed=5,n=26000); lathe([(.55,0),(.5,.5),(.4,.55)],mat('#7a4a26',.6),(TX,TY,0)); r=R0(8); base=.25
    def onc(a,h): q=max(.05,(1.0-h/2.95)*.98)*2.25; return (TX+q*cos(a),TY+q*sin(a),base+(.42+h)*2.25)
    cols=['#b3201c','#d0a02a','#2a6ab0','#b3201c','#c9ccd2']; big_o=[]
    k=0
    for h,n0,off in((.12,5,-2.75),(.5,4,-2.55),(.9,4,-2.65),(1.35,3,-2.45),(1.75,3,-2.6)):
        for i in range(n0):
            p=onc(off+i*(2.3/n0),h); k+=1
            if (round(h,2),i)==(.5,2): big_o=p; continue
            ball(.17,mat(cols[k%5],.08,.5,kind='paint'),p); cyl(.04,.07,GOLD(),(p[0],p[1],p[2]+.15))
    with tag('ball'): ball(.25,mat('#7a3fb0' if d('ball') else '#e0a51a',.08,.4,kind='paint'),big_o); cyl(.055,.09,GOLD(),(big_o[0],big_o[1],big_o[2]+.23))
    gar=[onc(-3.0+i*.0405,.28+.0*i+.16*abs(sin(i*.27))) for i in range(70)]; 
    P1=[onc(-2.95+i*.21,1.12+.12*abs(sin(i*.9))) for i in range(13)]; tube(P1,.012,BLACK())
    for j in((.3,),(1.55,)): [ball(.055,mat('#ffc65a',.4,emit=7),onc(-2.9+i*.24,j[0]+.1*sin(i*1.7))) for i in range(12)]
    with tag('lights'): [ball(.105,mat('#ffc65a' if d('lights') else ['#ff4030','#40ff70','#4a90ff'][i%3],.4,emit=6),p) for i,p in enumerate(P1)]
    top=(TX,TY-.05,base+3.12*2.25)
    with tag('star'):
        if d('star'): ball(.3,mat('#c9302a',.1,.4,kind='paint'),top); lathe([(.07,.25),(.05,.5),(0,.95)],mat('#c9302a',.1,.4,kind='paint'),top)
        else: extr([[((.5 if i%2==0 else .21)*sin(i*pi/5),(.5 if i%2==0 else .21)*cos(i*pi/5)) for i in range(10)]],.12,mat('#ffcf52',.2,.6,emit=.9),(top[0],top[1],top[2]+.12),(pi/2,0,0),bv=.04)
    def cane(): p=[(0,0,0),(0,0,.55)]+[(.14-.14*cos(a),0,.55+.14*sin(a)) for a in [i/10*pi*1.05 for i in range(11)]]; tube(p,.05,mat('#f4f0e6',.2,kind='ceramic')); [tor(.052,.017,mat('#b3201c',.2),(0,0,.05+i*.11),(.5,0,0)) for i in range(5)]; [tor(.052,.017,mat('#b3201c',.2),p[4+i*3],(0,.9+i*.8,0)) for i in range(3)]
    cp=onc(-1.95,.2)
    with tag('cane'):
        if not d('cane'): at(cane,(cp[0]+.1,cp[1]-.12,cp[2]-.3),1.15,.1)
    # rug, Rocky, gifts, train
    lathe([(3.1,0),(3.1,.05),(3.0,.06)],mat('#7c1f28',1,bump=1,scale=30),(.5,-3.6,0),sc=(1,.62,1),seg=64); lathe([(2.65,.05),(2.65,.075)],mat('#e4d8bc',1,bump=1,scale=30),(.5,-3.6,0),sc=(1,.62,1),seg=64)
    with tag('rug'): lathe([(2.2,.07),(2.2,.095)],mat('#c9822a' if d('rug') else '#2a5f7a',1,bump=1,scale=30),(.5,-3.6,0),sc=(1,.62,1),seg=64)
    at(lambda:rocky('#1f6b45','santa'),(.5,-3.3,.09),1.7)
    def gift(w,h,c,rb,bow=True): m=mat(rb,.35); box((w,w,h),mat(c,.5),(0,0,h/2),bv=.02); box((.16,w*1.015,h*1.01),m,(0,0,h/2),bv=.005); box((w*1.015,.16,h*1.01),m,(0,0,h/2),bv=.005)
    def bow(rb,h): m=mat(rb,.35); [tor(.17,.055,m,(s*.18,0,h+.09),(pi/2,s*.45,0),(1.25,1,1)) for s in(-1,1)]; ball(.08,m,(0,0,h+.07))
    G=(-4.1,-3.5,0); at(lambda:gift(1.35,1.05,'#2a6ab0','#f1ead8'),G,1,.15)
    with tag('gift'):
        if not d('gift'): at(lambda:bow('#f1ead8',1.05),G,1.25,.15); 
    at(lambda:(gift(.95,.7,'#b3201c','#d0a02a'),bow('#d0a02a',.7)),(-2.7,-4.1,0),1,-.3); at(lambda:(gift(1.1,.85,'#1f6b45','#d0a02a'),bow('#d0a02a',.85)),(-6.1,-3.0,0),1,.4)
    def loco():
        r_,b_=mat('#a81613',.15,kind='paint'),mat('#1b1c20',.3); cyl(.27,1.0,r_,(-.75,0,.52),(0,pi/2,0)); box((.55,.6,.85),r_,(.45,0,.66),bv=.04); box((.65,.7,.08),b_,(.45,0,1.12),bv=.03); lathe([(.08,0),(.08,.2),(.15,.32),(.12,.34)],b_,(-.5,0,.76)); ball(.1,GOLD(),(-.12,0,.8)); box((1.65,.56,.12),b_,(-.05,0,.26)); cyl(.24,.04,GOLD(),(-.79,0,.52),(0,pi/2,0)); box((.3,.62,.3),mat('#ffd79a',.4,emit=.6),(.45,0,.82),bv=.01); [cyl(q,.1,b_,(x,y+.05,q),(pi/2,0,0)) for x,q in((-.55,.17),(-.1,.17),(.45,.22)) for y in(-.32,.32)]; [cyl(q*.5,.11,GOLD(),(x,y+.055,q),(pi/2,0,0)) for x,q in((-.55,.17),(-.1,.17),(.45,.22)) for y in(-.32,.32)]
    def wag(c): m=mat(c,.2,kind='paint'); box((1.0,.6,.42),m,(0,0,.48),bv=.03); box((1.05,.64,.08),mat('#1b1c20',.4),(0,0,.27)); [cyl(.17,.1,mat('#1b1c20',.4),(x,y+.05,.17),(pi/2,0,0)) for x in(-.32,.32) for y in(-.3,.3)]; [cyl(.09,.11,GOLD(),(x,y+.055,.17),(pi/2,0,0)) for x in(-.32,.32) for y in(-.3,.3)]; [box((.3,.3,.3),mat(['#d0a02a','#a81613','#2a6ab0'][i],.4),(-.3+i*.3,0,.75),(0,0,.3*i),.03) for i in range(3)]
    T0=(3.55,-4.9,0); [tube([(1.9,y,.02),(7.6,y,.02)],.03,STEEL()) for y in(-5.15,-4.65)]; [box((.12,.75,.03),WOOD('#5a3c24'),(2.0+i*.4,-4.9,.012)) for i in range(15)]
    at(loco,T0,1.05)
    with tag('train'):
        if not d('train'): at(lambda:wag('#1f6b45'),(5.05,-4.9,.03),1.05)
    # little table
    W1=WOOD('#6b3d1e'); cyl(.95,.1,W1,(5.4,-2.4,1.25),bv=.03); cyl(.09,1.2,W1,(5.4,-2.4,.05)); lathe([(.5,0),(.45,.08),(.1,.14)],W1,(5.4,-2.4,0)); lathe([(0,0),(.3,0),(.48,.06),(.46,.07),(.28,.02),(0,.02)],mat('#f0ece2',.2,kind='ceramic'),(5.15,-2.55,1.36))
    def ck(): cyl(.17,.06,mat('#b9793a',.8,bump=.8,scale=20),bv=.02); [ball(.028,mat('#3a1f10',.5),(.1*cos(a),.1*sin(a),.06)) for a in(0,1.3,2.5,3.8,5)]
    at(ck,(5.3,-2.5,1.4),1,0,.15)
    with tag('cookie'):
        if not d('cookie'): at(ck,(4.98,-2.62,1.4),1,1,.35); at(ck,(5.12,-2.6,1.49),1.05,2,.5)
    lathe([(.14,0),(.17,.55),(.155,.55),(.125,.04),(0,.04)],GLASS(),(5.85,-2.55,1.35))
    with tag('milk'): lathe([(0,.045),(.12,.045),(.13+.0*(1),.14 if d('milk') else .47),(0,.14 if d('milk') else .47)],mat('#f7f4ec',.3,emit=.55),(5.85,-2.55,1.35))
    cam((0,-19.5,5.0),(0,0,3.35),45)
LAB5=dict(star='The tree topper',ball='An ornament',lights='The colored lights',stock='A stocking',fire='The fire',gift='The bow on the gift',cookie='The cookies',milk='The glass of milk',moon='The moon in the window',snow='The snowman’s hat',pic='The picture on the wall',train='The train’s wagon',candle='A candle',rug='The rug',cane='The candy cane')
def studio():
    sky([(0,'#1a1622'),(1,'#3a3450')],.6); light((-7,-9,9),(0,1,2),4,820,(1,.8,.6)); light((9,-8,7),(0,1,2),5,520,(.62,.6,1)); light((0,-14,6),(0,0,2),7,330,(1,.9,.85))
    wl=mat('#2f2b3d',.95,bump=.3,scale=30); box((22,.3,12),wl,(0,2.6,5),bv=0); a,b=mat('#3d3752',.95,bump=.6,scale=40),mat('#2a263a',.95,bump=.6,scale=40)
    for i in range(12):
        for j in range(6):
            if (i+j)%2==0: [lathe([(0,0)],a) if False else box((1.42,.12+.05*k,.17),a if j%2 else b,(-8.3+i*1.5,2.4,2.55+j*1.5-.6+k*.24),(.35*(1 if k%2 else -1),0,0),.02) for k in range(6)]
            else: [box((.17,.12,1.42),b if j%2 else a,(-8.3+i*1.5-.6+k*.24,2.4,2.55+j*1.5),(0,0,.35*(1 if k%2 else -1)),.02) for k in range(6)]
    wd=tex('plank','#a06a3a','#5a3318',.5,.35,.25); box((20,6.2,.35),wd,(0,-1.9,1.82),bv=.05)
    # on air
    box((3.6,.35,1.15),BLACK(),(-.4,2.05,8.05),bv=.08); on=not d('air')
    with tag('air'): box((3.3,.06,.88),mat('#c4100c' if on else '#3f1414',.3,emit=.8 if on else 0),(-.4,1.86,8.05),bv=.03); text('ON AIR',.68,mat('#fff4e4' if on else '#8a5a56',.4,emit=2.5 if on else 0),(-.4,1.81,8.05),(pi/2,0,0),.02)
    box((2.35,.1,3.0),BLACK(),(-6.15,2.1,6.6),bv=.03)
    with tag('poster'): box((2.15,.04,2.8),mat('#1f7a80' if d('poster') else '#d08a1c',.6),(-6.15,2.03,6.6),bv=0); cyl(.72,.02,BLACK(),(-6.15,2.0,7.0),(pi/2,0,0),bv=.002); [tor(.3+i*.09,.008,mat('#3a3a40',.3),(-6.15,1.975,7.0),(pi/2,0,0)) for i in range(5)]; cyl(.22,.02,mat('#c9302a',.5),(-6.15,1.975,7.0),(pi/2,0,0),bv=.002); text('LIVE',.62,mat('#f4ecd8',.6),(-6.15,1.99,5.68),(pi/2,0,0),.004)
    # shelf
    box((4.0,1.0,.14),WOOD('#7a4a26'),(5.35,1.8,5.55)); r=R0(3); x=3.55
    for i in range(6): w=r.uniform(.16,.26); h=r.uniform(.9,1.25); box((w,.7,h),mat(['#1f7a80','#c9681d','#a8324f','#2f5fa8','#d0a02a','#3f7a4a'][i],.6),(x+w/2,1.75,5.62+h/2),bv=.01); x+=w+.01
    def bot(): m=mat('#aeb6c2',.3,.8); box((.5,.4,.55),m,(0,0,.5),bv=.05); box((.44,.36,.36),m,(0,0,1.0),bv=.06); [ball(.065,mat('#40d0ff',.2,emit=3),(s*.1,-.18,1.03)) for s in(-1,1)]; [tube([(s*.27,0,.68),(s*.38,-.08,.5),(s*.36,-.2,.38)],.05,m) for s in(-1,1)]; [box((.16,.26,.24),m,(s*.13,-.02,.12),bv=.03) for s in(-1,1)]; tube([(0,0,1.18),(0,0,1.36)],.02,m); ball(.055,mat('#ff4030',.3,emit=2),(0,0,1.39)); box((.26,.02,.16),mat('#c9302a',.4),(0,-.21,.55),bv=.01)
    with tag('shelf'):
        if not d('shelf'): at(bot,(5.55,1.65,5.62),1.02)
    def lava(c): m=SILVER(); lathe([(.3,0),(.17,.35),(.2,.42)],m); lathe([(.2,.4),(.25,.65),(.13,1.45)],mat(c,.1,emit=1.1)); lathe([(.135,1.44),(.09,1.62),(0,1.62)],m); [ball(q,mat('#fff0a0',.3,emit=3),(x,-.17,z),(1,.6,1.2)) for x,z,q in((.03,.65,.1),(-.04,.95,.075),(.02,1.2,.05))]
    with tag('lava'): at(lambda:lava('#28c878' if d('lava') else '#e0407a'),(6.75,1.7,5.62),.95)
    cyl(.72,.14,BLACK(),(3.1,2.15,8.05),(pi/2,0,0)); cyl(.63,.02,mat('#f2ecdc',.5),(3.1,2.0,8.05),(pi/2,0,0),bv=.004); [box((.04,.01,.12),BLACK(),(3.1+.53*sin(a),1.975,8.05+.53*cos(a)),(0,a,0),0) for a in [i*pi/6 for i in range(12)]]
    with tag('clock'): [box((w,.02,l),BLACK(),(3.1+sin(a)*l/2,1.96,8.05+cos(a)*l/2),(0,a,0),0) for l,a,w in((.45,0,.045),(.31,4.4 if d('clock') else 1.57,.06))]
    box((1.7,.14,1.7),GOLD() if False else WOOD('#4a2c18'),(5.9,2.1,8.15),bv=.04); box((1.45,.1,1.45),mat('#12121a',.8),(5.9,2.03,8.15),bv=.01)
    with tag('record'): c=SILVER() if d('record') else GOLD(); cyl(.58,.03,c,(5.9,1.98,8.15),(pi/2,0,0),bv=.005); [tor(.25+i*.07,.012,c,(5.9,1.945,8.15),(pi/2,0,0)) for i in range(5)]; cyl(.17,.04,mat('#c9302a',.5),(5.9,1.97,8.15),(pi/2,0,0),bv=.005)
    # monitor
    box((4.3,.18,2.65),BLACK(),(-1.55,.6,4.15),bv=.06); box((4.05,.03,2.4),mat('#0c1f2a',.15,emit=.25),(-1.55,.5,4.15),bv=0); box((.35,.2,1.0),BLACK(),(-1.55,.75,2.5)); box((1.5,.8,.07),BLACK(),(-1.55,.6,2.03),bv=.03)
    hs=[.3,.55,.85,.45,1.1,.75,.35,.95,1.25,.65,.4,1.0,.55,.8,.3,.6,.25]; h2=hs[:7]+[.12,.16,.1,.1,.14,.12]+hs[13:]
    with tag('wave'): [box((.13,.02,h*1.45),mat('#3ff0a0',.4,emit=2.2),(-3.3+i*.219,.47,4.15),bv=.004) for i,h in enumerate(h2 if d('wave') else hs)]
    # Rocky
    def ph(c): m=mat(c,.2,kind='paint'); tube([(.45*cos(a),-.02,1.04+.45*sin(a)) for a in [i/16*pi for i in range(17)]],.045,BLACK()); [(cyl(.2,.15,m,(s*.36+(0 if s>0 else -.15),-.02,1.02),(0,pi/2,0)),tor(.15,.045,BLACK(),(s*.37,-.02,1.02),(0,pi/2,0))) for s in(-1,1)]
    at(lambda:rocky('#d0a02a'),(2.75,-.2,2.0),2.05,-.08)
    with tag('phones'): at(lambda:ph('#28a8d8' if d('phones') else '#c9302a'),(2.75,-.2,2.0),2.05,-.08)
    def plant(full):
        lathe([(.36,0),(.48,.75),(.52,.78),(.5,.86),(.42,.86),(.4,.7)],mat('#b8623a',.8,bump=.3)); cyl(.4,.05,mat('#2a1c14',1,bump=1,scale=20),(0,0,.7)); r=R0(5); g=mat('#2f7a42',.45)
        for i in range(13):
            if not full and i%13 not in(0,4,8): continue
            a=i*2.4; L=r.uniform(1.2,1.9); o=r.uniform(.45,.9); v=[];f=[]
            for k in range(9): t=k/8; w=.17*sin(t*pi*.92+.12); x=o*t**1.5; z=.75+L*(t-.35*t*t*o); v+=[(x*cos(a)-w*sin(a),x*sin(a)+w*cos(a),z),(x*cos(a),x*sin(a),z-.04),(x*cos(a)+w*sin(a),x*sin(a)-w*cos(a),z)]
            for k in range(8): f+=[(k*3,k*3+1,k*3+4,k*3+3),(k*3+1,k*3+2,k*3+5,k*3+4)]
            P(mk(v,f,70),g)
    with tag('plant'): at(lambda:plant(not d('plant')),(-6.5,-.1,2.0),1.05)
    # mics
    def mic(c,h=1.0): lathe([(.45,0),(.45,.06),(.06,.1)],BLACK()); cyl(.035,h,STEEL(),(0,0,.08)); lathe([(.17,0),(.24,.12),(.25,.55),(.25,.56)],mat(c,.25,.6),(0,0,h)); lathe([(.25,.55),(.26,.8),(.18,1.02),(0,1.08)],mat('#8b8f98',.45,.9,bump=1.5,scale=60),(0,0,h)); tor(.255,.022,GOLD(),(0,0,h+.56)); tor(.36,.02,BLACK(),(0,0,h+.45),(pi/2,0,0),a0=-pi,a1=0)
    at(lambda:mic('#26272d',.9),(-4.55,-1.7,2.0),1.05)
    with tag('mic'):
        if not d('mic'): at(lambda:mic('#a81d22',.55),(.75,-1.9,2.0),1.05)
    with tag('mug'): at(lambda:(lathe([(0,0),(.3,0),(.33,.05),(.33,.7),(.3,.7),(.29,.1),(0,.08)],mat('#d0a02a' if d('mug') else '#ece6d8',.2,kind='ceramic')),tor(.2,.05,mat('#d0a02a' if d('mug') else '#ece6d8',.2,kind='ceramic'),(.38,0,.36),(pi/2,0,0)),cyl(.29,.02,mat('#3a1f10',.1),(0,0,.58))),(5.2,-1.0,2.0),1.05,-.3)
    # mixer
    M=(-1.55,-2.6,2.0)
    def mx():
        P(mk([(-1.75,-1,0),(1.75,-1,0),(1.75,1,0),(-1.75,1,0),(-1.75,-1,.16),(1.75,-1,.16),(1.75,1,.55),(-1.75,1,.55)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],0),mat('#1d1e26',.45,.3)); zt=lambda y:.36+.195*y; rx=math.atan(.195)
        for i in range(8):
            x=-1.45+i*.36; box((.05,.95,.01),BLACK(),(x,-.35,zt(-.35)+.004),(rx,0,0),0); y=-.35+((i*37)%7-3)*.1; box((.19,.12,.1),mat(['#e6e2d6','#2f8fd0','#e6e2d6','#e0a51a'][i%4],.3),(x,y,zt(y)+.06),(rx,0,0),.02)
            for j in range(3): y=.35+j*.22; cyl(.075,.09,mat(['#c9ccd2','#2f8fd0','#e0a51a'][j],.3,.3),(x,y,zt(y)),(rx,0,0))
    at(mx,M,1.02)
    with tag('knob'): at(lambda:(cyl(.17,.1,mat('#2a7ae0' if d('knob') else '#d8201c',.2,emit=.9),(1.5,-.55,.36+.195*-.55),(math.atan(.195),0,0))),M,1.02)
    def pap(): 
        box((1.35,1.75,.025),mat('#f2eee2',.8),(0,0,.0125),bv=0); k=mat('#3a3a44',.8)
        if not d('paper'): [box((1.0-(i%3)*.18,.05,.004),k,(-.08-(i%3)*.09,.62-i*.17,.028),bv=0) for i in range(8)]
        else: tor(.42,.025,mat('#c9302a',.6),(0,0,.03)); [ball(.05,mat('#c9302a',.6),(s*.15,.12,.03),(1,1,.3)) for s in(-1,1)]; tor(.22,.022,mat('#c9302a',.6),(0,-.02,.03),a0=pi*1.1,a1=pi*1.9)
    with tag('paper'): at(pap,(-4.9,-3.45,2.0),1.0,.18)
    cyl(.03,1.0,mat('#d0a02a',.4),(-3.75,-3.9,2.04),(0,pi/2,.9),bv=.002,seg=6)
    lathe([(0,0),(.6,0),(.95,.1),(.93,.13),(.58,.03),(0,.03)],mat('#ece6d8',.2,kind='ceramic'),(1.95,-3.3,2.0))
    def don(c): tor(.23,.13,mat('#b9793a',.6),(0,0,.13)); tor(.23,.125,mat(c,.2,kind='ceramic'),(0,0,.165)); r=R0(4); [box((.02,.06,.02),mat(r.choice(['#f4f1ea','#2f8fd0','#e0c02a','#3fa050']),.4),(.23*cos(a)+r.uniform(-.07,.07),.23*sin(a)+r.uniform(-.07,.07),.285),(0,0,r.random()*3),0) for a in [i*.35 for i in range(18)]]
    at(lambda:don('#5a2f1a'),(1.6,-3.1,2.04)); at(lambda:don('#e0709a'),(2.3,-3.05,2.04))
    with tag('donut'):
        if not d('donut'): at(lambda:don('#f0e2b8'),(1.95,-3.6,2.04))
    def cat(): m=FUR('#5a5560'); k=FUR('#38343f'); blob(.62,m,(0,0,.32),.05,1,(1.45,.95,.62),1,4); ball(.33,m,(-.72,-.22,.36),(1.05,1,.85)); [lathe([(.11,0),(0,.2)],m,(-.78+s*.17,-.14,.56),(0,s*.2,0)) for s in(-1,1)]; [tube([(-.78+s*.13-.07,-.53,.4),(-.78+s*.13,-.55,.365),(-.78+s*.13+.07,-.53,.4)],.012,BLACK()) for s in(-1,1)]; ball(.035,mat('#d98a80',.5),(-.78,-.55,.31)); tube([(.8,.1,.15),(.95,-.35,.14),(.5,-.65,.12),(0,-.68,.12),(-.3,-.62,.1)],.1,k); [ball(.1,m,(-.45+i*.25,-.55,.09),(1.3,1,.7)) for i in range(2)]; [tor(.5,.03,k,(.15+i*.28,0,.32),(0,pi/2,0),(1.0,.95,1),a0=-.2,a1=pi*.55) for i in range(-1,2)]
    with tag('cat'):
        if not d('cat'): at(cat,(4.45,-3.95,2.0),1.0,-.15)
    cam((0,-18,7.2),(0,0,4.75),45)
LAB6=dict(air='The ON AIR light',mic='A microphone',mug='The coffee mug',phones='The headphones',plant='The plant',clock='The clock',wave='The sound waves',poster='The poster',lava='The lava lamp',donut='A donut',cat='The sleeping cat',knob='The red button',record='The gold record',shelf='The robot on the shelf',paper='The show notes')
EX=dict(holiday=.35,studio=.3)
