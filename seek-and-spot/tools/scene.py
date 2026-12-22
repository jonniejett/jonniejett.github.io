import sys,json,time
from lib import *
import lib, bmesh
kind,seed,out,W,SPP=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5])
reset(); r=random.Random(seed); sc=bpy.context.scene; ITEMS=[]
def add(fn,x,y,z,rz=0,s=1,lean=None,tag=True):
    e,ps,(lab,hw,hd,h)=group(fn,r); e.scale=(s,)*3
    if lean is None: e.location=(x,y,z); e.rotation_euler=(0,0,rz)
    else:
        m=Matrix.Translation((x,y,z))@Matrix.Rotation(lean,4,'X')@Matrix.Rotation(rz,4,'Z')@Matrix.Scale(s,4); e.matrix_world=m
    ITEMS.append([lab if tag else '',fn.__name__,ps,e]); return e
def area(loc,to,size,pw,col):
    l=D.lights.new('a','AREA'); l.size=size; l.energy=pw; l.color=col; o=D.objects.new('a',l); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
def cam(loc,to,lens):
    c=D.cameras.new('c'); c.lens=lens; o=D.objects.new('c',c); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o); sc.camera=o
def world(top,bot,s):
    w=D.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; b=nt.nodes['Background']; tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); rp=nt.nodes.new('ShaderNodeValToRGB'); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=-1
    nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs['Z'],mr.inputs[0]); nt.links.new(mr.outputs[0],rp.inputs[0]); rp.color_ramp.elements[0].color=lin(bot); rp.color_ramp.elements[1].color=lin(top); nt.links.new(rp.outputs[0],b.inputs[0]); b.inputs[1].default_value=s
def deck(pool,extra=1):
    q=[]
    def nxt():
        if not q: q.extend(r.sample(pool,len(pool)))
        return q.pop()
    return nxt
big,small,flat,tool=deck(BIG),deck(SMALL),deck(FLAT),deck(TOOLS)
size=lambda fn:SZ[fn.__name__]
SZ=dict(key=(.95,.3),watch=(.75,.6),magnifier=(.95,.45),compass=(.46,.6),button=(.25,.25),coin=(.27,.27),domino=(.22,.42),card=(.4,.56),scissors=(.42,.95),pin=(.5,.14),gear=(.47,.47),star=(.42,.42),horseshoe=(.48,.54),anchor=(.6,.68),wrench=(.28,1.05),hammer=(.5,.95),screwdriver=(.14,.8),brush=(.13,.8),dice=(.45,.35),pawn=(.28,.28),king=(.34,.34),spool=(.27,.27),marble=(.2,.2),acorn=(.2,.2),ring=(.24,.1),thimble=(.18,.18),whistle=(.45,.15),matchbox=(.38,.35),harmonica=(.54,.16),baseball=(.36,.36),padlock=(.33,.16),bell=(.42,.42),teacup=(.5,.5),duck=(.5,.35),shell=(.55,.55),apple=(.37,.37),toycar=(.54,.27),glasses=(.6,.4),raccoon=(.55,.4),bulb=(.3,.3),candle=(.45,.45),hourglass=(.42,.42),globe=(.66,.6),teapot=(.95,.6),camera=(.6,.45),phone=(.92,.65),lantern=(.48,.45),bottle=(.28,.28),quill=(.45,.3),tin=(.44,.44),firetruck=(.76,.3),binoc=(.56,.28),radio=(.76,.34),alarm=(.48,.22),mug=(.45,.36),sailboat=(.68,.25),jar=(.38,.38))
def leaner(x,y,z,maxh=9,lim=99):
    for _ in range(9):
        f=flat(); w,h=size(f)
        rz=r.uniform(-.2,.2) if f in(card,watch,compass,scissors,anchor,horseshoe,domino,star,coin,button,gear) else pi/2+r.uniform(-.25,.25) if r.random()<.5 else r.uniform(-.1,.1)
        hh=abs(w*sin(rz))+abs(h*cos(rz)); ww=abs(w*cos(rz))+abs(h*sin(rz))
        if 2*hh<maxh and x+2*ww<lim: add(f,x+ww,y,z+hh*.96,rz,1,1.25); return 2*ww
    return .3
if kind=='shop':
    wd=WOOD('#5a3419'); H=2.28; NR=7; X=11.3
    box((2*X+2,.2,H*NR+2),WOOD('#6a4526'),(0,1.5,H*NR/2),bv=0)
    for i in range(NR+1): box((2*X+1,3.3,.16),wd,(0,0,i*H-.08),bv=.03)
    for x in(-X-.1,X+.1,-3.6 if seed%2 else 3.9): box((.2,3.2,H*NR+.2),wd,(x,0,H*NR/2),bv=.03)
    div=-3.6 if seed%2 else 3.9
    for i in range(NR):
        z=i*H; x=-X+.15
        while x<X-.4:                                        # back row
            if abs(x-div)<.16: x=div+.18
            lim=(div if x<div else X)-.1; k=r.random()
            if k<.3:
                n=r.randint(2,6)
                for _ in range(n):
                    w=r.uniform(.16,.34)
                    if x+w>lim: break
                    a=0 if r.random()<.9 else .0; add(lambda q:book1(q,w,r.uniform(1.25,1.95)),x+w/2,.72,z,a,1,None,False); x+=w+.012
                x+=.06
            elif k<.38 and x+1.75<lim: add(bookstack,x+.87,.55,z,r.uniform(-.05,.05),1,None,False); f=small(); add(f,x+.87,.45,z+max(v.dimensions.z for v in ITEMS[-1][2])*0+ITEMS[-1][3].get('h',0)+0,0) if False else None; x+=1.8
            elif k<.42 and x+1.3<lim: add(frame,x+.62,1.05,z,0,1,-.12,False); x+=1.3
            else:
                f=big(); w=size(f)[0]
                if x+2*w>lim: 
                    f=r.choice([bottle,tin,jar]); w=size(f)[0]
                    if x+2*w>lim: x=lim+.12; continue
                add(f,x+w,.35+r.uniform(-.1,.2),z,r.uniform(-.35,.35)); x+=2*w+.05
        x=-X+.2+r.uniform(0,.2)
        while x<X-.5:                                        # front row of small things
            if abs(x-div)<.2: x=div+.2
            lim=(div if x<div else X)-.1
            if r.random()<.42: x+=leaner(x,-.62+r.uniform(-.08,.1),z,1.75,lim)+r.uniform(.0,.14)
            else:
                f=small(); w=size(f)[0]
                if x+2*w>lim: x=lim+.12; continue
                add(f,x+w,-.95+r.uniform(-.15,.2),z,r.uniform(-.5,.5)); x+=2*w+r.uniform(.0,.14)
    tiny=deck([marble,thimble,acorn,ring,ring,spool,dice,whistle,marble,pawn,toycar,matchbox])
    for i in range(NR):
        x=-X+r.uniform(.2,1.2)
        while x<X-.6:
            if abs(x-div)<.7: x=div+.5
            f=tiny(); w=size(f)[0]; add(f,x+w,-1.42+r.uniform(-.04,.05),i*H,r.uniform(-.6,.6)); x+=2*w+r.uniform(.5,2.0)
    world('#8b97ad','#4a3323',.6)
    for i in range(NR):
        for x in(-8.4,-2.8,2.8,8.4):
            l=D.lights.new('s','AREA'); l.shape='RECTANGLE'; l.size=5; l.size_y=.12; l.energy=62; l.color=(1,.77,.5); o=D.objects.new('s',l); o.location=(x,-1.35,(i+1)*H-.2); o.rotation_euler=(.55,0,0); sc.collection.objects.link(o)
    area((-9,-15,H*NR+5),(-1,0,6),6,4600,(1,.82,.62)); area((13,-14,5),(2,0,5),8,1150,(.62,.76,1)); area((0,-20,3),(0,0,5),10,800,(1,.9,.8))
    cam((0,-46,H*NR/2+4.2),(0,0,H*NR/2-.03),74)
elif kind=='desk':
    box((26,20,.6),WOOD('#4c2a14'),(0,0,-.3),bv=.05)
    box((9.5,6.4,.05),mat('#1f3a2d',.75,bump=.4,scale=50),(.3,-.6,.02),bv=.02)
    def sheet(x,y,a,k,z):
        w,h=r.choice([(2.6,3.4),(3.6,2.6),(2.2,2.9)]); c=Matrix.Rotation(a,3,'Z'); box((w,h,.008),PAPER(r.choice(['#e2d3ae','#d6c294','#e9dec4'])),(x,y,z),(0,0,a),0); ink=mat('#4a3a2c',.8)
        if k%3==0:
            for i in range(int(h/.2)-3): q=c@Vector((r.uniform(-.1,0),h/2-.4-i*.2,0)); box((w*r.uniform(.55,.82),.03,.002),ink,(x+q.x,y+q.y,z+.006),(0,0,a),0)
        elif k%3==1:
            for i in range(5): tube([(x+(c@Vector(p)).x,y+(c@Vector(p)).y,z+.006) for p in [(-w/2+.1+j*(w-.2)/16,(i-2)*h/6+.25*sin(j*.7+i*1.3)+r.uniform(-.05,.05),0) for j in range(17)]],.014,mat(['#3d6a86','#8a4a2a','#5a7a4a'][i%3],.7))
            q=c@Vector((.5,.3,0)); 
            for s in(-1,1): box((.4,.05,.003),mat('#b3241f',.6),(x+q.x,y+q.y,z+.008),(0,0,a+s*.785),0)
        else:
            tor(.6,.012,ink,(x,y,z+.006)); tor(.4,.012,ink,(x,y,z+.006))
            for i in range(6): t=i*pi/6; box((1.3,.018,.002),ink,(x,y,z+.006),(0,0,a+t),0)
    for i in range(24): sheet(r.uniform(-8,8),r.uniform(-5.5,5.5),r.uniform(-.7,.7),i,.05+i*.0022)
    B=.09; placed=[]
    def fits(x,y,w,h,pad=.0): return all(((x-a)/(w+c+pad))**2+((y-b)/(h+d+pad))**2>=1.0 for a,b,c,d in placed)
    def put(f,n,rot,lab=True,yr=(-6.1,6.5),pad=0,sh=.8):
        w,h=size(f) if lab else (.85,.62)
        for _ in range(n):
            x,y=r.uniform(-8.3,8.3),r.uniform(*yr); a=r.uniform(-rot,rot); ww=(abs(w*cos(a))+abs(h*sin(a)))*sh; hh=(abs(w*sin(a))+abs(h*cos(a)))*sh
            if fits(x,y,ww,hh,pad): add(f,x,y,B,a,1,None,lab); placed.append((x,y,ww,hh)); return 1
        return 0
    for _ in range(6): put(bookstack,60,3.1,False,(0,6.4),0,1)
    for _ in range(26): put(big(),90,.6,True,(-5.2,6.4),0,.95)
    for _ in range(74): put(small(),110,1.2,sh=.74)
    for _ in range(10): put(tool(),60,3.1,sh=.66)
    for _ in range(110): put(flat(),160,3.1,sh=.62)
    for _ in range(75): put(r.choice([button,coin,marble,thimble,acorn,pin,ring,domino]),80,3.1,sh=.9)
    world('#7a8bab','#4a3626',.6); area((-7,5,11),(0,0,0),1.8,1500,(1,.72,.42)); area((11,3,9),(1,0,0),6,900,(.55,.72,1)); area((0,-12,10),(0,0,0),7,380,(1,.88,.76))
    cam((0,-23,25.5),(0,.15,.3),80)
else:
    box((34,.3,22),mat('#8f7a58',.8,bump=.2),(0,2.2,9),bv=0)
    dot=mat('#241c12',.9)
    import itertools
    v=[];f=[]
    for i,j in itertools.product(range(52),range(29)):
        x=-13.1+i*.515;z=1.2+j*.515;n=len(v); v+=[(x+.055*cos(k*pi/4),2.04,z+.055*sin(k*pi/4)) for k in range(8)]; f.append(tuple(range(n,n+8)))
    P(mk(v,f,0),dot)
    box((34,5.4,.4),WOOD('#8a5c30'),(0,-.6,-.2),bv=.06); box((34,.3,3),WOOD('#5b3a1e'),(0,-3.1,-1.9),bv=.03)
    for x in(-12,-6,0,6,12): box((5.4,.1,1.5),WOOD('#7a4c26'),(x,-3.28,-1.35),bv=.05); tube([(x-.5,-3.35,-1.2),(x-.45,-3.55,-1.2),(x+.45,-3.55,-1.2),(x+.5,-3.35,-1.2)],.05,BRASS())
    SZs=(4.05,7.75)
    for z in SZs: box((28,1.25,.16),WOOD('#6b4320'),(0,1.5,z),bv=.03)
    occ=[]
    def hang(f,n=60,lo=9.75,hi=15.4):
        w,h=size(f)
        for _ in range(n):
            a=r.choice([0,0,.0,pi/2]) if f in(key,pin,magnifier) else r.uniform(-.16,.16); ww=abs(w*cos(a))+abs(h*sin(a)); hh=abs(w*sin(a))+abs(h*cos(a)); x=r.uniform(-11.4+ww,11.4-ww); z=r.uniform(lo+hh,hi-hh) if hi-lo>2*hh else (lo+hi)/2
            if all(abs(x-p)>ww+c+.05 or abs(z-q)>hh+d+.05 for p,q,c,d in occ):
                add(f,x,2.0,z,a,1,pi/2); occ.append((x,z,ww,hh)); cyl(.03,.25,STEEL(),(x,2.05,z+hh*.8),(pi/2,0,0),bv=.005,seg=10); return
    for _ in range(20): hang(tool())
    for _ in range(18): hang(r.choice([wrench,scissors,horseshoe,anchor,gear,magnifier,hammer]))
    for _ in range(130): hang(flat(),90)
    for _ in range(50): hang(r.choice([button,coin,star,pin]))
    for q in range(76): hang(r.choice([key,watch,gear,compass,card,horseshoe,star,domino,button,scissors,pin,magnifier,brush,screwdriver]),90,*((1.5,3.85) if q%2 else (5.75,7.5)))
    def row(y,z,pool,gap,x0=-11.2,x1=11.2,leanp=0,maxh=9):
        x=x0+r.uniform(0,.3)
        while x<x1:
            if r.random()<leanp: x+=leaner(x,y,z,maxh)+r.uniform(0,gap); continue
            f=pool(); w=size(f)[0]
            if x+2*w>x1+.3: break
            add(f,x+w,y+r.uniform(-.12,.12),z,r.uniform(-.45,.45)); x+=2*w+r.uniform(0,gap)
    
    for z in SZs: row(1.55,z+.08,big,.06); row(1.02,z+.08,small,.55,leanp=.2,maxh=1.2)
    row(1.2,0,big,.08); row(.1,0,lambda:r.choice([big,small,small])(),.15,leanp=.15,maxh=1.6); row(-1.0,0,small,.2,leanp=.12,maxh=1.3)
    placed=[]
    for _ in range(130):
        f=r.choice([flat,flat,tool,small])(); w,h=size(f)
        for _ in range(60):
            a=r.uniform(-3.1,3.1) if f in FLAT+TOOLS else r.uniform(-.5,.5); ww=(abs(w*cos(a))+abs(h*sin(a)))*.8; hh=(abs(w*sin(a))+abs(h*cos(a)))*.8; x=r.uniform(-10.9,10.9); y=r.uniform(-3+hh,-1.55-min(hh,.4))
            if all(((x-p)/(ww+c))**2+((y-q)/(hh+d))**2>=1 for p,q,c,d in placed): add(f,x,y,0,a); placed.append((x,y,ww,hh)); break
    world('#7d8da6','#33261a',.42); area((8,-13,19),(1,0,6),4.5,4300,(1,.82,.6)); area((-15,-11,10),(0,0,6),8,1700,(.6,.75,1)); area((0,-24,8),(0,0,6),10,950,(1,.92,.84))
    cam((0,-42,17.5),(0,0,6.05),74)
sc.render.engine='CYCLES'; c=sc.cycles; c.samples=SPP; c.use_adaptive_sampling=True; c.adaptive_threshold=.05; c.use_denoising=True; c.max_bounces=7; c.diffuse_bounces=2; c.glossy_bounces=3; c.transmission_bounces=6; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4; sc.render.use_persistent_data=False
sc.render.resolution_x=W; sc.render.resolution_y=W*3//4; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.35
sc.render.filepath=out+'.png'; print('items',len(ITEMS)); t=time.time()
if SPP: bpy.ops.render.render(write_still=True); print('beauty',round(time.time()-t),'s',flush=True)
# ---- which pixel belongs to which object
from bpy_extras.object_utils import world_to_camera_view as wv
def em(R,Gc,Bc=0):
    m=D.materials.new('id'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); e=nt.nodes.new('ShaderNodeEmission'); o=nt.nodes.new('ShaderNodeOutputMaterial'); e.inputs[0].default_value=(R/255,Gc/255,Bc/255,1); nt.links.new(e.outputs[0],o.inputs[0]); return m
z0=em(0,0); done=set()
dg=bpy.context.evaluated_depsgraph_get(); meta=[]
for i,(lab,fn,ps,e) in enumerate(ITEMS):
    pts=[]
    for p in ps:
        for cn in p.bound_box: q=wv(sc,sc.camera,p.matrix_world@Vector(cn)); pts.append((q.x,1-q.y))
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; meta.append([lab,fn,min(xs),min(ys),max(xs),max(ys)])
    m=em((i+1)%16*16+8,(i+1)//16%16*16+8,(i+1)//256*16+8)
    for p in ps: done.add(p.name); p.data.materials.clear(); p.data.materials.append(m)
for o in sc.objects:
    if o.type in('MESH','CURVE','FONT') and o.name not in done: o.data.materials.clear(); o.data.materials.append(z0)
c.samples=1; c.use_denoising=False; c.max_bounces=0; c.use_adaptive_sampling=False; c.pixel_filter_type='BOX'; c.filter_width=.01; sc.render.dither_intensity=0; sc.view_settings.look='None'; sc.view_settings.exposure=0; sc.view_settings.view_transform='Raw'; sc.world.node_tree.nodes['Background'].inputs[1].default_value=0
for o in list(sc.objects):
    if o.type=='LIGHT': D.objects.remove(o)
sc.render.resolution_x=960; sc.render.resolution_y=720; sc.render.filepath=out+'_id.png'; bpy.ops.render.render(write_still=True); json.dump(meta,open(out+'.json','w'))
