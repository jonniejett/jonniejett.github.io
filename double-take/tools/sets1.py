from kit import *
AUT=['#b5541d','#d08a26','#a13c1c']; GRN=['#4f7d35','#6b9640','#3d6a30']
def building(x,w,h,m,dp=3,y=0): box((w,dp,h),m,(x,y+dp/2,h/2),bv=.02)
def awning(x,w,z,cols,y=0,dep=.95):
    n=10
    for i in range(n): c=mat(cols[i%2],.8,bump=.3,scale=30); xx=x-w/2+(i+.5)*w/n; box((w/n,dep*1.08,.05),c,(xx,y-dep/2,z-.21),(.42,0,0),0); box((w/n*.98,.04,.2),c,(xx,y-dep*.985,z-.5),bv=.015)
def shopwin(x,z,w,h,y):
    box((w,.9,h),mat('#6b4a2c',.8),(x,y+.5,z),bv=0); box((w-.1,.02,h-.1),mat('#f0b468',.8,emit=.75),(x,y+.03,z),bv=0)
def street():
    sky([(0,'#c9d6df'),(.34,'#cfe9f6'),(.46,'#7dbdec'),(.7,'#2f80d2')],.9); sun((-.55,-.75,.8),3.6,(1,.9,.74),2.5); light((9,-9,6),(0,0,2),6,300,(.8,.88,1))
    box((40,3.2,.3),tex('check','#b9b1a4','#aba296',.62,.9,.3),(0,-1.6,-.15),bv=.03); box((40,.25,.32),mat('#8d877c',.9),(0,-3.25,-.16),bv=.03); box((40,8,.2),mat('#3b3e45',.95,bump=.6,scale=40),(0,-7.3,-.4),bv=0)
    for i in range(-4,5): box((1.1,.13,.01),mat('#d9c98f',.9),(i*2.4+.6,-6.3,-.295),bv=0)
    # bookshop
    bk=tex('brick','#8f3d2c','#a64b35',2.6); building(-5.75,4.3,5.6,bk); box((4.6,.5,.3),mat('#d8ccb4',.7),(-5.75,-.05,5.6)); box((4.4,.35,.14),mat('#c4b79c',.7),(-5.75,-.04,5.3))
    for i in range(12): box((.16,.2,.2),mat('#d8ccb4',.7),(-7.7+i*.355,-.12,5.36))
    with tag('chim'):
        if not d('chim'): box((.6,.6,1.1),bk,(-4.6,.6,6.2),bv=.02); box((.74,.74,.14),mat('#6d4a3d',.8),(-4.6,.6,6.8)); cyl(.12,.25,mat('#a65b3c',.8),(-4.6,.6,6.85))
    window(-6.8,4.15,.85,1.25,-.02); window(-4.75,4.15,.85,1.25,-.02)
    with tag('cat'):
        if not d('cat'): at(lambda:catsit(),(-4.75,-.2,3.55),.98)
    box((.98,.35,.08),mat('#d8ccb4',.7),(-4.75,-.15,3.5)); box((.98,.35,.08),mat('#d8ccb4',.7),(-6.8,-.15,3.5))
    gr=mat('#1f3d34',.4,kind='paint'); box((4.1,.16,2.95),gr,(-5.75,-.06,1.48),bv=.02); box((3.9,.2,.5),gr,(-5.75,-.14,2.75)); text('BOOKS',.42,mat('#f6dfa0',.5),(-5.75,-.25,2.74),(pi/2,0,0),.02); shopwin(-6.4,1.35,2.2,1.7,-.18)
    r=R0(4); x=-7.4
    for row,z in((0,.55),(1,1.25)):
        box((2.1,.3,.05),WOOD('#6b4522'),(-6.4,-.3,z)); x=-7.4
        while x<-5.5: w=r.uniform(.07,.15); h=r.uniform(.4,.56); box((w,.22,h),mat(r.choice(BOOKC+['#a83a30','#2f6f8f','#c79a3a']),.6),(x+w/2,-.32,z+h/2+.02),bv=.006); x+=w+.008
    for a in(-7.5,-5.3): box((.09,.3,1.8),gr,(a,-.28,1.35),bv=.02)
    for z in(.48,2.25): box((2.3,.3,.09),gr,(-6.4,-.28,z),bv=.02)
    with tag('door'):
        c=mat('#c59423' if d('door') else '#2a6f8a',.35,kind='paint'); box((1.0,.1,2.2),c,(-4.4,-.17,1.12),bv=.02); box((.7,.04,1.0),mat('#e8a95c',.4,emit=.38),(-4.4,-.215,1.5),bv=.01); box((.7,.04,.5),c,(-4.4,-.225,.5),bv=.03); ball(.05,GOLD(),(-4.02,-.27,1.05))
    # bagel shop
    sd=tex('siding','#e6d6b2','#b59f74',1.05,.7,.5); building(-.35,6.1,6.4,sd,3,.1); box((6.4,.6,.32),mat('#7c4a26',.6),(-.35,0,6.45)); box((6.2,.4,.16),mat('#a3683a',.6),(-.35,0,6.2))
    with tag('bird'):
        if not d('bird'): at(lambda:bird(),(-2.5,-.1,6.6),1.35)
    window(-2.2,5.0,1.0,1.35,.08); window(1.5,5.0,1.0,1.35,.08)
    cyl(.62,.14,WOOD('#5a3418'),(-.35,.08,5.05),(pi/2,0,0)); cyl(.53,.02,mat('#f6f0e0',.5),(-.35,-.07,5.05),(pi/2,0,0),bv=.004)
    for i in range(12): a=i*pi/6; box((.035,.01,.1),BLACK(),(-.35+.44*sin(a),-.095,5.05+.44*cos(a)),(0,a,0),0)
    with tag('clock'):
        for l,a,w in((.38,0,.035),(.27,2.1 if not d('clock') else 4.4,.05)): box((w,.02,l),BLACK(),(-.35+sin(a)*l/2,-.11,5.05+cos(a)*l/2),(0,a,0),0)
    with tag('box'):
        box((1.4,.32,.26),WOOD('#7c4a26'),(1.5,-.15,4.16)); r2=R0(9); c=['#f0b422','#e08a1c'] if d('box') else ['#c92a55','#e0578a']
        for i in range(26): ball(r2.uniform(.06,.1),mat(c[i%2],.8,bump=1,scale=30),(1.5+r2.uniform(-.62,.62),-.18+r2.uniform(-.14,.1),4.36+r2.uniform(0,.13)))
        leaves([(1.5+a,-.18,4.32,.13) for a in(-.55,-.3,0,.3,.55)],.12,['#3f7a35','#5a9648'],3,240)
    bu=mat('#6d1f2b',.35,kind='paint'); box((5.8,.18,3.3),bu,(-.35,.02,1.65),bv=.02); box((5.6,.2,.72),bu,(-.35,-.1,3.62),bv=.04)
    with tag('sign'): text('NYACK BAGLES' if d('sign') else 'NYACK BAGELS',.56,mat('#f6dfa0',.5),(-.35,-.22,3.6),(pi/2,0,0),.025)
    with tag('awn'): awning(-.35,5.7,3.3,['#1f6a97','#f1ece0'] if d('awn') else ['#b3262a','#f1ece0'],-.08)
    shopwin(-1.35,1.35,3.2,1.75,-.12)
    for z in(.55,1.3): box((3.1,.4,.05),WOOD('#a9713a'),(-1.35,-.32,z))
    for i in range(7): at(lambda:bagel(.16,['#c98a3f','#b87430','#d9a45a'][i%3]),(-2.6+i*.42,-.38,1.6),1,0,1.2)
    with tag('bagels'):
        for i in range(2 if d('bagels') else 7): at(lambda:bagel(.16,['#b87430','#d9a45a','#8a5426'][i%3]),(-2.6+i*.42,-.38,.84),1,0,1.2)
    for a in(-2.98,.28): box((.1,.32,1.9),bu,(a,-.26,1.35),bv=.02)
    for z in(.42,2.28): box((3.4,.32,.1),bu,(-1.35,-.26,z),bv=.02)
    box((1.15,.1,2.45),bu,(1.45,-.1,1.24)); box((.86,.05,1.6),mat('#e8a95c',.4,emit=.38),(1.45,-.15,1.45),bv=.01); box((.12,.06,.5),GOLD(),(1.0,-.2,1.2))
    # toy shop
    sg=tex('siding','#7aa596','#4d7468',1.05,.7,.5); building(5.35,4.6,4.6,sg,3,0); extr([[(-2.65,0),(2.65,0),(0,2.1)]],3.3,sg,(5.35,1.6,4.6),(pi/2,0,0),bv=.01)
    for s in(-1,1): box((3.45,3.7,.14),tex('shingle','#4b5566','#2f3643',2.2),(5.35+s*1.36,1.4,5.62),(0,s*.675,0),.02)
    cyl(.38,.1,mat('#efe9dc',.5),(5.35,-.02,5.5),(pi/2,0,0)); cyl(.3,.12,mat('#ffd9a0',.5,emit=.8),(5.35,-.02,5.5),(pi/2,0,0)); window(4.2,3.75,.9,1.1,-.02); window(6.5,3.75,.9,1.1,-.02)
    nv=mat('#24405c',.35,kind='paint'); box((4.3,.16,2.85),nv,(5.35,-.06,1.42)); text('TOYS',.42,mat('#f6dfa0',.5),(5.35,-.17,2.62),(pi/2,0,0),.02); shopwin(4.6,1.25,2.3,1.6,-.15); box((2.2,.35,.05),WOOD('#a9713a'),(4.6,-.32,.5))
    at(lambda:toycar(R0(3)),(4.0,-.36,.53),.62,.3); at(lambda:duck(R0(3)),(4.75,-.36,.53),.62,-.6); at(lambda:sailboat(R0(3)),(5.35,-.36,.53),.55,.2)
    for a in(3.45,5.75): box((.09,.3,1.75),nv,(a,-.26,1.25),bv=.02)
    for z in(.42,2.1): box((2.4,.3,.09),nv,(4.6,-.26,z),bv=.02)
    box((1.0,.1,2.2),mat('#b0402f',.35,kind='paint'),(6.75,-.15,1.1)); box((.7,.04,1.1),mat('#e8a95c',.4,emit=.38),(6.75,-.2,1.45),bv=.01)
    # sidewalk and road
    with tag('hyd'):
        if not d('hyd'): at(hydrant,(-3.55,-2.4,0),1.15)
    at(lamp,(2.75,-2.7,0),1.12)
    with tag('lamp'):
        box((.06,.06,.06),IRON(),(2.8,-2.7,3.5)); tube([(2.75,-2.7,3.5),(3.65,-2.7,3.5)],.03,IRON()); extr([[(0,0),(.78,0),(.78,-1.3),(.39,-1.05),(0,-1.3)]],.03,mat('#6a3f94' if d('lamp') else '#d9681a',.8),(2.85,-2.7,3.45),(pi/2,0,0),bv=.004); extr([[((.2 if i%2==0 else .09)*sin(i*pi/5),(.2 if i%2==0 else .09)*cos(i*pi/5)) for i in range(10)]],.02,mat('#f6ecd0',.7),(3.24,-2.73,2.98),(pi/2,0,0),bv=.003)
    with tag('mail'): at(lambda:mailbox('#a8321f' if d('mail') else '#1d4d92'),(6.7,-2.2,0),1.15)
    w=WOOD('#8a5630')
    for i in range(3): box((2.2,.13,.05),w,(-6.3,-2.25-i*.16,.5)); 
    for i in range(3): box((2.2,.04,.13),w,(-6.3,-1.98,.66+i*.17),(-.15,0,0))
    for s in(-1,1): box((.08,.55,.5),IRON(),(-6.3+s*.9,-2.3,.25)); box((.08,.07,1.0),IRON(),(-6.3+s*.9,-1.95,.6))
    with tag('rocky'): at(lambda:rocky('#2f86c2' if d('rocky') else '#e0701a'),(-6.3,-2.35,.52),.95,.1)
    with tag('tree'): tree(5.1,-2.35,1.0,['#c4a21e','#e0bd3a','#a8861a'] if d('tree') else AUT,seed=4)
    with tag('car'): at(lambda:car('#2f7a48' if d('car') else '#d8a51d'),(.6,-4.9,-.3),1.12)
    cloud(-2.2,30,10.3,1.0,seed=2); cloud(-12.5,28,9.6,1.35,seed=8); cloud(13,28,10.2,1.25,seed=5)
    cam((.0,-25,6.6),(0,0,2.85),53)
LAB1=dict(cat='The cat in the window',awn='The awning changed color',sign='The bagel sign is spelled wrong',door='The bookshop door',chim='The chimney',bagels='The bagels in the window',clock='The clock',car='The color of the car',mail='The mailbox',box='The flower box',hyd='The fire hydrant',lamp='The banner on the lamp',bird='The bird on the roof',rocky='Rocky’s scarf',tree='The leaves on the tree')
def rocks(pts,m):
    for i,(x,y,z,s) in enumerate(pts): blob(s,m,(x,y,z),.5,1.3,(1.2,1,.7),i+3,3)
def hill(y,h,cols,seed,x0=-26,x1=26,n=60):
    v=[];f=[]; m=lambda x:h*(.55+.45*mn.noise(Vector((x*.09,seed,0)))+.2*mn.noise(Vector((x*.3,seed,2))))
    for i in range(n+1):
        x=x0+(x1-x0)*i/n
        for k in range(9): t=k/8; v.append((x,y-3*(1-t),m(x)*t**.7+.25*mn.noise(Vector((x*.8,k,seed)))*t))
    for i in range(n):
        for k in range(8): a=i*9+k; f.append((a,a+9,a+10,a+1))
    P(mk(v,f,80),mat(cols[0],1,bump=1,scale=3)); r=R0(seed); pts=[]
    for _ in range(1000): x=r.uniform(x0,x1); t=r.random(); pts.append((x,y-3*(1-t)-.1,m(x)*t**.7,r.uniform(.28,.55)))
    leaves(pts,.21,cols,seed,60000); return m
def river():
    sky([(0,'#f2a35e'),(.35,'#f7b56a'),(.46,'#ee8c6c'),(.62,'#a8688f'),(1,'#3f4a86')],.8); sun((.12,.9,.26),2.2,(1,.62,.36),4); light((-8,-16,12),(0,0,1),9,1500,(1,.82,.7)); light((12,-12,7),(0,0,1),7,500,(.7,.75,1))
    w=D.materials.new('water'); w.use_nodes=True; nt=w.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=lin('#1d3f5c'); b.inputs['Roughness'].default_value=.07; b.inputs['Specular IOR Level'].default_value=.8; g=nt.nodes.new('ShaderNodeNewGeometry'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.55,1.5,1); no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.5; no.inputs['Detail'].default_value=5; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.33; bp.inputs['Distance'].default_value=.25
    for a,c in((g.outputs['Position'],mp.inputs[0]),(mp.outputs[0],no.inputs['Vector']),(no.outputs['Fac'],bp.inputs['Height']),(bp.outputs[0],b.inputs['Normal'])): nt.links.new(a,c)
    P(mk([(-60,-20,0),(60,-20,0),(60,60,0),(-60,60,0)],[(0,1,2,3)],0),w)
    ball(2.6,mat('#ffdf8a',.5,emit=5),(3.2,58,6.4)); m=hill(38,4.6,['#6d4a4a','#8a4f3c','#7a5a45'],3); hill(30,2.9,['#5a4538','#9a5a2c','#6d6236'],8)
    def hs(c): box((1.3,.9,.9),mat(c,.7),(0,0,.45)); lathe([(.0,0)],mat('#5a2c2c',.7)) if False else None; extr([[(-.8,0),(.8,0),(0,.7)]],1.1,mat('#5a2c2c',.7),(0,0,.9),(pi/2,0,0)); [box((.25,.03,.3),mat('#ffd27a',.5,emit=3),(s*.33,-.47,.5),bv=0) for s in(-1,1)]
    at(lambda:hs('#e8dcc4'),(-9.5,26.6,1.45),1.3)
    with tag('hill'):
        if not d('hill'): at(lambda:hs('#c46a4a'),(-5.6,26.6,1.35),1.4)
    # bridge
    st=mat('#cfd3d6',.5,.2); box((46,.7,.22),st,(14,22,2.3),bv=.02)
    for i in range(26): cyl(.1,2.3,st,(-7+i*1.7,22,0),seg=10)
    for k,x in enumerate((1.2,9.2)):
        for s in(-1,1): tube([(x+s*.55,22,0),(x+s*.2,22,7.2)],.16,st)
        for z in(3.3,5.2): box((.95,.2,.18),st,(x,22,z))
        for j in range(1,9): 
            for s in(-1,1): tube([(x,22,7-.35*j*.6),(x+s*j*.47,22,2.35)],.018,st)
        if k==0: ball(.2,mat('#ff3a2a',.4,emit=5),(x,22,7.35))
        else:
            with tag('tower'): ball(.2,mat('#38f0a0' if d('tower') else '#ff3a2a',.4,emit=5),(x,22,7.35))
    with tag('boat2'):
        if not d('boat2'): at(lambda:sailboat(R0(1)),(7.4,13,-.12),1.15,.2)
    # lighthouse
    rk=mat('#5c534c',.9,bump=1.4,scale=4); rocks([(-6.2,3,0,1.3),(-5.0,2.4,-.1,.95),(-7.6,2.6,0,1.1),(-4.2,3,-.2,.7),(-6.4,1.7,-.1,.9),(-7.6,4,.2,1.2)],rk); wh=mat('#f0ebe0',.6,bump=.2); L=lambda z:.85-.075*z
    lathe([(L(0),0),(L(5.4),5.4)],wh,(-6.2,3,.7))
    with tag('light'):
        c=mat('#1f5f7f' if d('light') else '#a92420',.55); [lathe([(L(z)+.012,z),(L(z+1)+.012,z+1)],c,(-6.2,3,.7)) for z in(1.0,3.2)]
    lathe([(.62,0),(.66,.1),(.62,.16)],IRON(),(-6.2,3,6.05)); [tube([(-6.2+.6*cos(a),3+.6*sin(a),6.2),(-6.2+.6*cos(a),3+.6*sin(a),6.55)],.015,IRON()) for a in [i*.52 for i in range(12)]]; tor(.6,.02,IRON(),(-6.2,3,6.55)); cyl(.3,.75,mat('#ffe39a',.3,emit=5),(-6.2,3,6.2)); [box((.04,.04,.8),IRON(),(-6.2+.34*cos(a),3+.34*sin(a),6.58)) for a in [i*pi/3 for i in range(6)]]; lathe([(.5,0),(.2,.35),(.05,.5),(.04,.7),(0,.7)],mat('#8f1f1c',.5),(-6.2,3,6.95)); box((.5,.1,1.0),WOOD('#4a2c18'),(-6.1,2.15,1.25))
    def gull(): w=mat('#f4f1ea',.7); ball(.14,w,(0,0,0),(1.7,.9,.85)); ball(.09,w,(.24,0,.06)); lathe([(.03,0),(0,.1)],mat('#e59a22',.4),(.31,0,.05),(0,pi/2,0)); [P(mk([(.2,0,.05),(-.2,0,.05),(-.12,s*.5,.36),(.22,s*.55,.38),(-.2,s*1.25,.2)],[(0,1,2,3),(3,2,4)],60),w) for s in(-1,1)]
    at(gull,(-2.9,2,7.0),1.0,1.35,0,-.8); 
    with tag('gull'):
        if not d('gull'): at(gull,(-1.0,1,6.0),1.15,1.8,0,-.8)
    # sailboat
    def boat():
        h=mat('#7c1f28',.2,kind='paint'); v=[];f=[]; N=18
        for i in range(N+1):
            t=i/N; x=-2.1+4.4*t; wd=.78*(sin(min(1,t*1.12+.32)*pi*.5) if t<.5 else math.sqrt(max(0,1-((t-.5)/.5)**2.4))); dp=.62*(1-.35*t)
            for k in range(9): a=k/8*pi; v.append((x,-wd*cos(a),.55+.18*t*t-(dp+.0)*sin(a)**.8))
        for i in range(N):
            for k in range(8): a=i*9+k; f.append((a,a+1,a+10,a+9))
        P(mk(v,f,50),h); P(mk([(v[i*9][0],v[i*9][1]*.95,v[i*9][2]-.05) for i in range(N+1)]+[(v[i*9+8][0],v[i*9+8][1]*.95,v[i*9+8][2]-.05) for i in range(N+1)],[(i,i+1,N+2+i,N+1+i) for i in range(N)],0),tex('plank','#b98650','#6d4a28',2.6,.5)); tube([(v[i*9][0],v[i*9][1],v[i*9][2]) for i in range(N+1)],.035,mat('#f0ead8',.4)); tube([(v[i*9+8][0],v[i*9+8][1],v[i*9+8][2]) for i in range(N+1)],.035,mat('#f0ead8',.4)); cyl(.055,5.4,WOOD('#a9713a'),(.25,0,.4)); tube([(.25,0,1.15),(-1.95,0,1.1)],.045,WOOD('#a9713a')); box((.9,.75,.35),mat('#f0ead8',.4),(.75,0,.7),bv=.08)
    def sail(a,bv,c,h,s,cv):
        v=[];f=[];n=12
        for i in range(n+1):
            for k in range(n+1): t=i/n;u=k/n; x=a[0]+(bv[0]-a[0])*u*(1-t)+(cv[0]-a[0])*t; z=a[1]+(cv[1]-a[1])*t+(bv[1]-a[1])*u*(1-t); v.append((x,-s*sin(u*pi)*(1-t)*.9*(.4+t),z))
        for i in range(n):
            for k in range(n): q=i*(n+1)+k; f.append((q,q+1,q+n+2,q+n+1))
        P(mk(v,f,80),mat(c,.85,bump=.2,scale=6))
    B=(1.9,1.2,-.08); at(boat,B,1.0,.12)
    at(lambda:sail((.18,1.3),(-1.9,1.25),'#f3ead4',0,.35,(.2,5.6)),B,1,.12); 
    with tag('sail'): at(lambda:sail((.4,1.1),(2.2,.95),'#2a8a7a' if d('sail') else '#c4502a',0,.3,(.3,5.1)),B,1,.12)
    with tag('num'): at(lambda:text('42' if d('num') else '24',.75,mat('#6d1f2b',.7),(-.62,-.42,2.55),(pi/2,0,0),.004),B,1,.12)
    at(lambda:rocky('#2f86c2'),(1.05,.85,.42),.78,-.1)
    with tag('hat'):
        if not d('hat'):
            def hh(): cyl(.32,.18,mat('#f4f2ec',.6),(0,-.02,1.33),(-.08,0,0),r2=.39); tor(.32,.035,mat('#1c2a44',.5),(0,-.03,1.35)); ball(.2,mat('#1c2a44',.2),(0,-.3,1.35),(1.2,.9,.16)); ball(.05,GOLD(),(0,-.4,1.43))
            at(hh,(1.05,.85,.42),.78,-.1)
    def fish(): m=mat('#c9762c',.2,.4,kind='paint'); ball(.3,m,(0,0,0),(1.75,.55,.8)); extr([[(-.45,0),(-.95,.33),(-.78,0),(-.95,-.33)]],.05,m,(0,0,0),(pi/2,0,0)); extr([[(-.2,.18),(.15,.2),(-.1,.45)]],.03,m,(0,0,0),(pi/2,0,0)); ball(.045,BLACK(),(.36,-.13,.06)); ball(.2,mat('#f0dcb8',.3),(.05,-.03,-.1),(1.7,.6,.6))
    with tag('fish'):
        if not d('fish'): at(fish,(-1.7,-2.6,.75),1.15,.1,0,-.55); [ball(R0(i).uniform(.02,.05),GLASS(),(-2.3+R0(i).uniform(-.4,.5),-2.6,R0(i+50).uniform(.05,.5))) for i in range(16)]
    with tag('buoy'):
        c=mat('#1f8a58' if d('buoy') else '#b8231d',.35,kind='paint'); at(lambda:(cyl(.55,.3,c),lathe([(.42,.28),(.2,1.25),(.18,1.3)],c),lathe([(.335,.62),(.275,.92)],mat('#f4f1ea',.4),sc=(1.02,1.02,1)),ball(.14,mat('#fff0b0',.3,emit=4),(0,0,1.45))),(5.6,-.2,-.08),1.05,0,.05,.1)
    def kayak(): lathe([(0,-1.6),(.2,-1.1),(.34,0),(.2,1.1),(0,1.6)],mat('#d9a51d',.25,kind='paint'),(0,0,.1),(0,pi/2,0),(.62,1,1)); ball(.3,BLACK(),(0,0,.22),(1.4,.8,.35)); tube([(-1.0,-.5,.42),(1.0,.4,.5)],.03,WOOD('#a9713a')); [ball(.17,mat('#1d4d92',.4),(s*1.12,-.05+s*.46,.46+s*.04),(1.5,.7,.2),(0,0,.42)) for s in(-1,1)]
    with tag('kayak'):
        if not d('kayak'): at(kayak,(4.6,-3.9,0),1.05,.25)
    # dock
    pk=tex('plankx','#8f6a45','#4d3520',1.35,.85,.6); box((6.6,2.3,.16),pk,(-6.2,-4.5,.95),bv=.02); [cyl(.16,1.7,WOOD('#5a3c24'),(x,y,-.3)) for x in(-6.6,-4.9,-3.1) for y in(-5.5,-3.5)]
    cyl(.05,2.5,WOOD('#5a3c24'),(-6.35,-3.9,1.0)); 
    def flag(c): v=[(x*.13,.07*sin(x*.75),z) for x in range(11) for z in(0,.85)]; P(mk(v,[(i*2,i*2+2,i*2+3,i*2+1) for i in range(10)],80),mat(c,.8))
    with tag('flag'): at(lambda:flag('#d9681a' if d('flag') else '#1d5f9c'),(-6.3,-3.9,2.6))
    cyl(.09,1.1,WOOD('#5a3c24'),(-4.3,-3.8,1.0))
    with tag('ring'):
        if not d('ring'):
            for i in range(8): tor(.36,.11,mat(['#b8231d','#f4f1ea'][i%2],.5),(-4.3,-3.98,1.62),(pi/2,0,0),a0=i*pi/4,a1=(i+1)*pi/4)
    def crab(): m=mat('#b8351d',.35,kind='paint'); ball(.24,m,(0,0,.17),(1.35,.95,.6)); [(tube([(s*.25,-.08,.18),(s*.45,-.22,.3),(s*.4,-.38,.34)],.045,m),ball(.11,m,(s*.38,-.42,.36),(.9,1.3,.7)),tube([(s*.07,-.18,.25),(s*.08,-.22,.36)],.015,m),ball(.035,BLACK(),(s*.08,-.22,.38))) for s in(-1,1)]; [tube([(s*.25,.02+k*.09,.15),(s*.44,.05+k*.13,.2),(s*.52,.06+k*.15,0)],.025,m) for s in(-1,1) for k in range(3)]
    with tag('crab'):
        if not d('crab'): at(crab,(-4.75,-4.95,1.03),1.15,.2)
    cloud(-3,40,16.2,1.5,'#f0a99a',3); cloud(12.5,42,15.2,1.3,'#e39a9a',9)
    cam((0,-17.5,5.2),(0,2,2.65),37)
LAB2=dict(sail='The sail changed color',num='The number on the sail',light='The lighthouse stripes',gull='A seagull',buoy='The buoy',fish='The jumping fish',flag='The flag on the dock',ring='The life ring',tower='A light on the bridge',hill='A house on the hill',crab='The crab',kayak='The kayak',hat='Rocky’s captain hat',boat2='The far-off boat')
def station():
    sky([(0,'#c9d6df'),(.34,'#cfe9f6'),(.46,'#7dbdec'),(.7,'#2f80d2')],.9); sun((-.6,-.8,.75),3.7,(1,.9,.75),2.5); light((9,-10,6),(0,0,2),6,300,(.8,.88,1))
    box((40,30,.3),LEAF('#5b7f3a'),(0,0,-.2),bv=0); grass(-10,-5.9,-8,1,5000,['#5f8a3a','#7aa048','#4b7230']); grass(6.6,10,-8,1,5000,['#5f8a3a','#7aa048','#4b7230']); box((12.6,14,.3),tex('check','#b8b3aa','#aca69c',.3,.9,.3),(.3,-7,-.13),bv=.02)
    bk=tex('brick','#8f3526','#a4432f',2.6); box((11.2,4,5.6),bk,(.3,2.3,2.8)); st=mat('#ddd2ba',.7,bump=.2); box((11.6,.6,.34),st,(.3,.2,5.65)); extr([[(-2.6,0),(2.6,0),(1.6,.95),(-1.6,.95)]],.6,bk,(.3,.5,5.8),(pi/2,0,0),bv=.01); box((3.6,.75,.18),st,(.3,.45,6.82)); cyl(.4,.12,st,(.3,.24,6.28),(pi/2,0,0)); text('24',.42,mat('#8f1f1c',.5),(.3,.1,6.28),(pi/2,0,0),.02)
    box((7.6,.3,.75),st,(.3,.22,4.95)); text('WNFD STATION 24',.5,mat('#7c1a1a',.4),(.3,.05,4.95),(pi/2,0,0),.025)
    window(-4.4,3.75,.95,1.25,.28,cur='#e8dcc0')
    with tag('window'): window(5.0,3.75,.95,1.25,.28,cur='#2c7a72' if d('window') else '#d9a02a')
    box((6.6,.5,4.3),mat('#5b534c',.9),(.3,.25,2.15),bv=0); [(extr([[(-.3,.0),(.3,.0),(.27,.75),(.42,.2),(.55,.28),(.3,1.0),(.1,1.08),(-.1,1.08),(-.3,1.0),(-.55,.28),(-.42,.2),(-.27,.75)]],.12,mat(['#c9a227','#23242a'][i%2],.8),(-2.3+i*1.05,-.08,2.45),(pi/2,0,0),bv=.03),box((.62,.03,.09),mat('#e9e4d0',.4),(-2.3+i*1.05,-.16,2.72),bv=0)) for i in range(6)]; box((6.2,.08,.1),WOOD('#6b4522'),(.3,-.03,3.52)); 
    for x in(-3.05,3.65): box((.24,.5,4.3),st,(x,.12,2.15))
    box((6.9,.5,.26),st,(.3,.12,4.3)); [box((6.4,.12,.42),mat('#8c9196',.5,.3),(.3,.1,4.05-i*.44),bv=.03) for i in range(2)]; light((.3,1.2,3.3),(.3,-3,1),2,60,(1,.8,.55))
    box((1.1,.12,2.3),mat('#7c1a1a',.35,kind='paint'),(-4.55,.24,1.15)); box((.75,.05,.9),mat('#e8a95c',.4,emit=.38),(-4.55,.17,1.55)); ball(.05,GOLD(),(-4.12,.13,1.1)); box((1.4,.8,.16),st,(-4.55,-.1,.08))
    def ll(): box((.2,.1,.3),IRON(),(0,0,0)); tube([(0,-.05,.05),(0,-.3,.15)],.03,IRON()); lathe([(.14,0),(.17,.35),(.13,.4)],mat('#ffe2a0',.3,emit=3.5),(0,-.32,-.22)); lathe([(.2,0),(.06,.14),(0,.16)],IRON(),(0,-.32,.16))
    with tag('lampw'):
        if not d('lampw'): at(ll,(-3.62,.24,2.15),1.15)
    with tag('bell'):
        if not d('bell'): box((.12,.6,.12),IRON(),(4.18,.05,2.85)); at(lambda:(lathe([(.42,0),(.4,.05),(.3,.2),(.25,.42),(.12,.55),(0,.57)],GOLD()),ball(.08,IRON(),(0,0,.0))),(4.18,-.2,2.2),1.05)
    with tag('hose'):
        c=mat('#2f6fa8' if d('hose') else '#cfae52',.8,bump=.8,scale=40); cyl(.13,.35,IRON(),(5.42,.3,1.75),(pi/2,0,0)); [tor(.2+i*.105,.055,c,(5.42,.12,1.75),(pi/2,0,0)) for i in range(4)]; tube([(5.92,.12,1.75),(5.98,.05,1.1),(5.9,0,.72)],.055,c); lathe([(.06,0),(.08,.1),(.045,.3)],BRASS(),(5.9,0,.72),(pi,0,0))
    cyl(.06,7.6,SILVER(),(-6.25,-.6,0)); ball(.13,GOLD(),(-6.25,-.6,7.65))
    def flag(c): v=[(x*.16,.09*sin(x*.8),z) for x in range(13) for z in(0,1.2)]; P(mk(v,[(i*2,i*2+2,i*2+3,i*2+1) for i in range(12)],80),mat(c,.8)); text('24',.75,mat('#f6ecd0',.7),(.95,-.13,.6),(pi/2,0,0),.004)
    with tag('flagc'): at(lambda:flag('#1d4d92' if d('flagc') else '#a3211c'),(-6.2,-.6,6.3))
    with tag('tree'): tree(7.45,-.4,1.35,AUT if d('tree') else GRN,seed=6)
    tree(-8.6,2.4,1.5,GRN,seed=9)
    # fire engine
    def eng():
        m=mat('#a81613',.1,.1,kind='paint'); ch=SILVER(); box((4.0,1.75,1.45),m,(-.95,0,1.22),bv=.05); box((1.75,1.75,2.0),m,(2.0,0,1.5),bv=.14); box((5.95,1.9,.2),ch,(-.05,0,.55),bv=.03); g=mat('#131c26',.04,kind='ceramic'); box((.95,1.78,.72),g,(2.2,0,1.98),bv=.05); box((.05,1.5,.75),g,(2.87,0,1.98),bv=.02); box((5.75,1.765,.1),mat('#f1ead8',.4),(-.05,0,.98),bv=.005); box((5.75,1.768,.035),GOLD(),(-.05,0,1.08),bv=.003)
        for i in range(2): box((.95,.03,.8),mat('#b9bdc2',.35,.8),(-2.3+i*1.05,-.885,1.45),bv=.01); [box((.93,.035,.02),IRON(),(-2.3+i*1.05,-.9,1.12+k*.11),bv=0) for k in range(7)]
        for x in(-1.75,2.0):
            for s in(-1,1): cyl(.52,.3,mat('#131316',.85,bump=.5),(x,s*.78+.15,.5),(pi/2,0,0),bv=.07); cyl(.33,.32,ch,(x,s*.78+.16,.5),(pi/2,0,0),bv=.05); [ball(.03,GOLD(),(x+.2*cos(a),s*.95,.5+.2*sin(a))) for a in [k*pi/4 for k in range(8)]]
        for s in(-1,1): cyl(.15,.06,mat('#fff3d0',.1,emit=1.5),(2.86,s*.62,1.0),(0,pi/2,0)); tor(.16,.025,ch,(2.92,s*.62,1.0),(0,pi/2,0))
        box((.05,.8,.5),ch,(2.9,0,1.1),bv=.02); box((.25,1.85,.24),ch,(2.95,0,.5),bv=.06); [tor(.12,.03,ch,(.75,-.92,1.3+k*.32),(pi/2,0,0)) for k in range(3)]; box((.5,.05,1.1),mat('#c9ccd2',.3,.9),(.75,-.87,1.5),bv=.01); [cyl(.07,.03,mat('#f4f1ea',.4),(.62+.26*(k%2),-.9,1.15+.24*(k//2)),(pi/2,0,0)) for k in range(6)]
    E=(.15,-2.6,.02); at(eng,E,1.12)
    with tag('num'): at(lambda:text('74' if d('num') else '24',.72,mat('#f3cf6a',.4),(-.12,-.89,1.52),(pi/2,0,0),.015),E,1.12)
    def lad(n): 
        L=n*.33; [tube([(-2.85,y,2.22),(-2.85+L,y,2.22)],.045,SILVER()) for y in(-.62,-.18)]; [tube([(-2.7+i*.33,-.62,2.22),(-2.7+i*.33,-.18,2.22)],.03,SILVER()) for i in range(n)]; [box((.08,.6,.28),IRON(),(x,-.4,2.07)) for x in((-2.4,-2.4+L*.7))]
    with tag('ladder'): at(lambda:lad(6 if d('ladder') else 12),E,1.12)
    with tag('siren'): at(lambda:(box((.7,1.3,.08),SILVER(),(2.1,0,2.54)),box((.42,1.2,.24),mat('#ffae1a' if d('siren') else '#2a6cff',.15,emit=1.6),(2.1,0,2.68),bv=.09)),E,1.12)
    # dalmatian and gear
    def dog():
        w=FUR('#f2efe8'); k=FUR('#1d1d20'); ball(.36,w,(0,.12,.52),(.85,1,1.15)); ball(.27,w,(0,-.1,1.12),(1,1.05,.95)); ball(.15,w,(0,-.34,1.04),(1,1.3,.8)); ball(.06,BLACK(),(0,-.52,1.08)); [(ball(.1,k,(s*.25,-.04,1.1),(.55,1,1.9)),ball(.035,BLACK(),(s*.1,-.34,1.19)),tube([(s*.17,-.12,.6),(s*.18,-.24,.08)],.09,w),ball(.1,w,(s*.18,-.3,.07),(1,1.4,.7)),ball(.2,w,(s*.27,.15,.2),(.7,1.3,.9))) for s in(-1,1)]; tube([(0,.45,.2),(.25,.6,.3),(.42,.55,.55)],.05,w); tor(.21,.04,mat('#a81613',.5),(0,-.06,.86),(.25,0,0)); ball(.05,GOLD(),(0,-.29,.8))
    G=(5.0,-5.3,.02); at(dog,G,1.2,-.35)
    with tag('dog'):
        if not d('dog'):
            def sp(): k=FUR('#1d1d20'); [ball(q,k,(x,y,z),(1,.5,1)) for x,y,z,q in((-.12,-.23,.62,.075),(.13,-.24,.72,.06),(.03,-.25,.45,.07),(-.2,-.12,.38,.06),(.22,-.12,.5,.065),(-.24,-.05,.72,.06),(.1,-.2,.3,.05))]
            at(sp,G,1.2,-.35)
    with tag('bowl'): at(lambda:(lathe([(.42,0),(.32,.26),(.28,.26),(.3,.1),(0,.09)],mat('#c9681d' if d('bowl') else '#1f6a97',.25,kind='ceramic')),blob(.24,mat('#6b4426',.9,bump=1,scale=30),(0,0,.16),.4,3,(1,1,.45),2,3)),(3.45,-6.1,.02),1.05)
    def boot(): m=mat('#1b1c20',.35); lathe([(.19,0),(.17,.35),(.2,.8),(.17,.8),(.14,.4)],m); ball(.19,m,(0,-.2,.12),(.95,1.5,.72)); tor(.2,.035,mat('#e0b422',.5),(0,0,.76)); box((.36,.62,.06),mat('#4a3a2a',.8),(0,-.12,.03))
    at(boot,(-4.9,-4.7,.02),1.1,.25)
    with tag('boot'):
        if not d('boot'): at(boot,(-4.3,-4.85,.02),1.1,-.1)
    with tag('helmet'): at(lambda:(ball(.36,mat('#e0a51a' if d('helmet') else '#a81613',.2,kind='paint'),(0,0,.12),(1,1.15,.95)),lathe([(.3,.08),(.5,.04),(.5,.0),(.3,.03)],mat('#e0a51a' if d('helmet') else '#a81613',.2,kind='paint'),sc=(1,1.25,1)),extr([[(-.15,0),(.15,0),(.18,.3),(0,.4),(-.18,.3)]],.04,mat('#f1ead8',.4),(0,-.42,.1),(1.3,0,0)),text('24',.17,mat('#7c1a1a',.5),(0,-.415,.26),(1.3,0,0),.01),[box((.03,.75,.03),GOLD(),(0,0,.46),(0,0,a)) for a in(0,1.57)]),(-3.0,-5.7,.03),1.25,.3)
    def cone(): lathe([(.3,.05),(.06,.85),(.03,.86)],mat('#d9561a',.55)); box((.72,.72,.06),mat('#d9561a',.6),(0,0,.03)); lathe([(.222,.33),(.155,.55)],mat('#f4f1ea',.4),sc=(1.03,1.03,1))
    at(cone,(-1.35,-6.3,.02),1.05)
    with tag('cone'):
        if not d('cone'): at(cone,(.3,-6.5,.02),1.05)
    cloud(-6.4,26,10.3,1.1,seed=4); 
    with tag('cloud'):
        if not d('cloud'): cloud(10,26,9.7,1.3,seed=7)
    cam((0,-24,6.4),(0.2,0,2.95),55)
LAB3=dict(num='The number on the truck',ladder='The ladder',siren='The light on top',dog='The dog’s spots',bell='The bell',boot='The fire boot',flagc='The flag',window='The curtains',hose='The hose on the wall',helmet='The helmet color',cone='A traffic cone',cloud='A cloud',tree='The tree',bowl='The dog bowl',lampw='The lamp by the door')
