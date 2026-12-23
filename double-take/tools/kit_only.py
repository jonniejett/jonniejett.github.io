import sys,json,time,contextlib
from lib import *
import lib, bmesh
from mathutils import noise as mn
TAG={}; VAR=[0]
R0=lambda s:random.Random(s)
class S: sc=None
def begin(var): reset(); TAG.clear(); VAR[0]=var; S.sc=bpy.context.scene
def d(i): TAG.setdefault(i,[]); return i in VAR[0]
@contextlib.contextmanager
def tag(i):
    n=len(lib.PARTS); yield; TAG.setdefault(i,[]).extend(lib.PARTS[n:])
def at(fn,loc,s=1,rz=0,rx=0,ry=0):
    n=len(lib.PARTS); fn(); ps=lib.PARTS[n:]; e=D.objects.new('E',None); S.sc.collection.objects.link(e)
    for p in ps:
        if p.parent is None: p.parent=e
    e.location=loc; e.scale=(s,)*3 if not hasattr(s,'__len__') else s; e.rotation_euler=(rx,ry,rz); lib.PARTS.append(e) if False else None; return e
def light(loc,to,size,pw,col):
    l=D.lights.new('a','AREA'); l.size=size; l.energy=pw; l.color=col; o=D.objects.new('a',l); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); S.sc.collection.objects.link(o)
def sun(dir,pw,col,ang=3):
    l=D.lights.new('s','SUN'); l.energy=pw; l.color=col; l.angle=math.radians(ang); o=D.objects.new('s',l); o.rotation_euler=(-Vector(dir)).to_track_quat('-Z','Y').to_euler(); S.sc.collection.objects.link(o)
def cam(loc,to,lens):
    c=D.cameras.new('c'); c.lens=lens; c.clip_end=500; o=D.objects.new('c',c); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); S.sc.collection.objects.link(o); S.sc.camera=o
def sky(stops,s):
    w=D.worlds.new('w'); S.sc.world=w; w.use_nodes=True; nt=w.node_tree; b=nt.nodes['Background']; tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); rp=nt.nodes.new('ShaderNodeValToRGB'); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=-.35; mr.inputs['From Max'].default_value=.65
    nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs['Z'],mr.inputs[0]); nt.links.new(mr.outputs[0],rp.inputs[0]); e=rp.color_ramp.elements
    while len(e)<len(stops): e.new(.5)
    for q,(p,c) in zip(e,stops): q.position=p; q.color=lin(c)
    nt.links.new(rp.outputs[0],b.inputs[0]); b.inputs[1].default_value=s
def tex(kind,c1,c2,scale,rough=.8,bump=.4,c3='#cdbfae',**k):
    key=('tex',kind,c1,c2,scale)
    if key in MATS: return MATS[key]
    m=D.materials.new('tx'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; N=nt.nodes.new; K=nt.links.new; b.inputs['Roughness'].default_value=rough; g=N('ShaderNodeNewGeometry'); mp=N('ShaderNodeMapping'); K(g.outputs['Position'],mp.inputs[0]); no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2.2; no.inputs['Detail'].default_value=8; K(g.outputs['Position'],no.inputs['Vector'])
    mx=N('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.55; rr=N('ShaderNodeValToRGB'); rr.color_ramp.elements[0].position=.3; rr.color_ramp.elements[0].color=(.62,.62,.62,1); rr.color_ramp.elements[1].position=.65; K(no.outputs['Fac'],rr.inputs[0]); K(rr.outputs[0],mx.inputs[7]); bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.03
    if kind=='brick':
        sx=N('ShaderNodeSeparateXYZ'); cx=N('ShaderNodeCombineXYZ'); ad=N('ShaderNodeMath'); K(g.outputs['Position'],sx.inputs[0]); K(sx.outputs[0],ad.inputs[0]); K(sx.outputs[1],ad.inputs[1]); K(ad.outputs[0],cx.inputs[0]); K(sx.outputs[2],cx.inputs[1]); t=N('ShaderNodeTexBrick'); t.inputs['Scale'].default_value=scale; t.inputs['Color1'].default_value=lin(c1); t.inputs['Color2'].default_value=lin(c2); t.inputs['Mortar'].default_value=lin(c3); t.inputs['Mortar Size'].default_value=.018; K(cx.outputs[0],t.inputs['Vector']); K(t.outputs['Color'],mx.inputs[6]); iv=N('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1; K(t.outputs['Fac'],iv.inputs[1]); K(iv.outputs[0],bp.inputs['Height'])
    elif kind=='check':
        mp.inputs['Rotation'].default_value=(0,0,k.get('rot',0)); mp.inputs['Location'].default_value=(.01,.01,.3); t=N('ShaderNodeTexChecker'); t.inputs['Scale'].default_value=scale; t.inputs['Color1'].default_value=lin(c1); t.inputs['Color2'].default_value=lin(c2); K(mp.outputs[0],t.inputs['Vector']); K(t.outputs['Color'],mx.inputs[6]); K(no.outputs['Fac'],bp.inputs['Height'])
    else: # siding / plank / shingle bands
        t=N('ShaderNodeTexWave'); t.wave_type='BANDS'; t.bands_direction={'siding':'Z','plank':'Y','plankx':'X','shingle':'Z'}[kind]; t.wave_profile='SAW'; t.inputs['Scale'].default_value=scale; t.inputs['Distortion'].default_value=0; K(g.outputs['Position'],t.inputs['Vector']); cr=N('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].color=lin(c2); e[1].position=.12; e[1].color=lin(c1); K(t.outputs['Fac'],cr.inputs[0]); K(cr.outputs[0],mx.inputs[6]); K(t.outputs['Fac'],bp.inputs['Height'])
    K(mx.outputs[2],b.inputs['Base Color']); K(bp.outputs[0],b.inputs['Normal']); MATS[key]=m; return m
def blob(rad,m,loc=(0,0,0),amp=.28,f=1.7,sc=(1,1,1),seed=0,sub=4):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1); o=Vector((seed*3.1,seed*1.7,seed*2.3))
    for v in bm.verts: n=v.co.normalized(); v.co=n*(1+amp*mn.noise(n*f+o)+amp*.75*mn.noise(n*f*3.3+o)+amp*.5*mn.noise(n*f*8+o))*rad
    me=D.meshes.new('b'); bm.to_mesh(me); bm.free(); me.shade_smooth(); return P(D.objects.new('b',me),m,loc,(0,0,0),sc)
LEAF=lambda c:mat(c,.85,bump=.9,scale=14)
def leaves(pts,size,cols,seed,n):      # thousands of little leaves on a set of round clumps
    r=R0(seed)
    for ci,c in enumerate(cols):
        v=[];f=[]
        for _ in range(n//len(cols)):
            x,y,z,q=r.choice(pts); a=Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized(); p=Vector((x,y,z))+a*q*r.uniform(.86,1.1); t=a.orthogonal().normalized(); t.rotate(Matrix.Rotation(r.random()*6.3,3,a)); u=(a.cross(t)+a*r.uniform(-.5,.7)).normalized(); s=size*r.uniform(.6,1.3); k=len(v); v+=[p-t*s*.5,p+u*s*.5,p+t*s*.6,p-u*s*.5]; f.append((k,k+1,k+2,k+3))
        P(mk([tuple(q) for q in v],f,0),mat(c,.7))
def tree(x,y,s,cols,z=0,seed=1,n=13000,bare='#5b4330'):
    def f():
        r=R0(seed); lathe([(.2,0),(.13,.25),(.1,1.2),(.07,2.0)],mat(bare,.9,bump=1,scale=9)); pts=[(0,0,2.5,.78)]
        for i in range(8): a=i*2.4+seed; q=r.uniform(.45,.75); pts.append((q*cos(a),q*sin(a),1.85+i*.17,r.uniform(.42,.6)))
        for p in pts[:6]: tube([(0,0,1.1),(p[0]*.6,p[1]*.6,p[2]-.1)],.04,mat(bare,.9,bump=1,scale=9))
        for i,p in enumerate(pts): blob(p[3]*.9,LEAF(cols[i%len(cols)]),p[:3],.25,seed=seed+i,sub=3)
        leaves(pts,.115,cols,seed,n)
    return at(f,(x,y,z),s)
def pine(x,y,s,z=0,col='#2c5c3c',seed=1,snow=False,n=6000):
    def f():
        cyl(.1,.5,mat('#4d3626',.9)); pts=[]
        for i in range(7): q=.95-i*.125; zz=.35+i*.38; lathe([(q,0),(q*.55,.28),(.03,.62)],LEAF(col),(0,0,zz),seg=26); pts+=[((q*.8)*cos(a),(q*.8)*sin(a),zz+.06,.15) for a in [k*.52+i for k in range(12)]]+[((q*.45)*cos(a),(q*.45)*sin(a),zz+.28,.13) for a in [k*.9+i for k in range(7)]]
        leaves(pts,.12,[col,'#3d7a50','#244c33']+(['#eef4fa'] if snow else []),seed,n)
    return at(f,(x,y,z),s)
def grass(x0,x1,y0,y1,n,cols,zf=lambda x,y:0,h=.2,seed=3):
    r=R0(seed)
    for c in cols:
        v=[];f=[]
        for _ in range(n//len(cols)):
            x,y=r.uniform(x0,x1),r.uniform(y0,y1); z=zf(x,y)
            if z is None: continue
            a=r.random()*6.3; q=h*r.uniform(.5,1.3); w=.018; k=len(v); lx,ly=r.uniform(-.5,.5)*q,r.uniform(-.5,.5)*q; v+=[(x-w*cos(a),y-w*sin(a),z),(x+w*cos(a),y+w*sin(a),z),(x+lx,y+ly,z+q)]; f.append((k,k+1,k+2))
        P(mk(v,f,0),mat(c,.75))
def cloud(x,y,z,s,col='#f6f4f0',seed=1):
    m=mat(col,1,emit=.42); r=R0(seed)
    for i in range(7): blob(r.uniform(.45,.85)*s,m,(x+(i-3)*.55*s,y+r.uniform(-.2,.2),z+r.uniform(0,.45)*s*(1-abs(i-3)/4)),.13,1.6,(1.15,.8,.8),seed+i,4)
FUR=lambda c:mat(c,.9,bump=.9,scale=26)
def rocky(scarf='#e0701a',hat='',wink=False,phones=''):
    g,k,w=FUR('#85868d'),FUR('#26262c'),FUR('#e9e4d8')
    ball(.4,g,(0,0,.42),(1,.9,1.1)); ball(.32,w,(0,-.14,.4),(.85,.8,1.05)); ball(.36,g,(0,-.03,1.02),(1.12,.98,.88)); ball(.2,w,(0,-.27,.93),(1.15,1.05,.75)); ball(.055,mat('#111114',.12,kind='ceramic'),(0,-.49,.98),(1.25,.9,.85))
    for s in(-1,1):
        ball(.13,k,(s*.17,-.27,1.08),(1.25,.65,.85),(0,s*.45,0)); ball(.062,mat('#111114',.06,kind='ceramic'),(s*.145,-.365,1.09)) if not(wink and s>0) else tube([(s*.08,-.385,1.08),(s*.145,-.4,1.115),(s*.21,-.375,1.08)],.016,mat('#ffffff',.5))
        if not(wink and s>0): ball(.018,mat('#ffffff',.2,emit=.4),(s*.13,-.42,1.115))
        lathe([(.12,0),(.1,.1),(.04,.2),(0,.21)],g,(s*.25,.02,1.24),(0,s*.35,0)); ball(.06,mat('#d9938a',.8),(s*.265,-.07,1.32),(.8,.5,1.2)); ball(.13,k,(s*.2,-.26,.09),(1,1.5,.65)); tube([(s*.33,-.04,.68),(s*.42,-.2,.5),(s*.3,-.36,.42)],.085,g); ball(.09,k,(s*.29,-.38,.42))
    for i in range(7): ball(.17-.006*i,g if i%2==0 else k,(.36+.07*i,.18,.18+.11*i),(1,1,.62),(0,.5,0))
    if scarf: c=mat(scarf,.9,bump=.8,scale=30); tor(.27,.085,c,(0,-.03,.76),(.12,0,0),(1.1,1,1)); box((.17,.07,.42),c,(.13,-.35,.56),(.2,.12,0),.03)
    if hat=='captain': cyl(.3,.16,mat('#f4f2ec',.6),(0,-.02,1.33),(-.08,0,0),r2=.36); tor(.3,.035,mat('#1c2a44',.5),(0,-.03,1.35)); ball(.2,mat('#1c2a44',.2),(0,-.28,1.35),(1.2,.9,.16)); ball(.05,GOLD(),(0,-.37,1.43))
    if hat=='santa':
        c=mat('#a81d22',.9,bump=.5,scale=20); lathe([(.31,0),(.27,.15),(.17,.35),(.09,.5)],c,(0,0,1.3)); tube([(0,0,1.76),(.14,-.02,1.86),(.3,-.05,1.76),(.36,-.06,1.6)],.075,c); ball(.09,mat('#f6f3ee',1,bump=1,scale=20),(.37,-.06,1.55))
        for i in range(16): a=i*pi/8; ball(.075,mat('#f6f3ee',1,bump=1,scale=20),(.31*cos(a),.31*sin(a),1.32))
    if phones:
        c=mat(phones,.25,kind='paint'); tube([(.44*cos(a),-.02,1.04+.44*sin(a)) for a in [i/14*pi for i in range(15)]],.035,BLACK()); 
        for s in(-1,1): cyl(.17,.12,c,(s*.38-(.0 if s>0 else .12),-.02,1.04),(0,pi/2,0)); tor(.13,.04,BLACK(),(s*.38,-.02,1.04),(0,pi/2,0))
def window(x,z,w,h,y,fr='#efe9dc',glow='#e8a95c',e=.42,cur=None):
    f=mat(fr,.5); box((w,.05,h),mat(glow,.6,emit=e) if e else mat('#24303c',.08),(x,y+.05,z),bv=0)
    for a,b,c,q in((0,h/2,w+.16,.1),(0,-h/2,w+.24,.12),(0,0,w,.045)): box((c,.14,q),f,(x+a,y,z+b),bv=.01)
    for s in(-1,1): box((.09,.14,h),f,(x+s*w/2,y,z),bv=.01)
    box((.045,.12,h),f,(x,y,z),bv=.005); box((w,.01,h),GLASS(),(x,y-.02,z),bv=0) if False else None
    if cur:
        for s in(-1,1): extr([[(s*w*.48,h*.48),(s*w*.05,h*.48),(s*w*.36,-h*.1),(s*w*.4,-h*.48),(s*w*.48,-h*.48)]],.03,mat(cur,.9),(x,y+.01,z),(pi/2,0,0),bv=.005)
def car(c):
    m=mat(c,.12,.15,kind='paint'); g=mat('#141d26',.04,kind='ceramic'); side=[(-1.55,.28),(-1.6,.62),(-1.45,.82),(-.95,.9),(-.62,1.32),(.42,1.34),(.86,.92),(1.45,.8),(1.6,.6),(1.58,.28)]
    extr([side],1.3,m,(0,0,0),(pi/2,0,0),bv=.09); extr([[(-.8,.93),(-.55,1.25),(-.1,1.26),(-.1,.93)],[(-.02,.93),(-.02,1.26),(.38,1.27),(.68,.93)]],1.32,g,(0,0,0),(pi/2,0,0),bv=.005); box((1.1,1.05,.02),m,(-.1,0,1.4),bv=.01)
    for s in(-1,1): box((3.24,.03,.05),SILVER(),(0,s*.66,.56),bv=.01); box((.12,1.42,.16),SILVER(),(s*1.62,0,.38),bv=.05); box((.16,.03,.035),SILVER(),(-.0+s*.3,-.67,.82),bv=.005)
    for x in(-.98,1.0):
        for y in(-.6,.6): cyl(.31,.2,mat('#151518',.8),(x,y+.1,.31),(pi/2,0,0),bv=.05); cyl(.2,.22,SILVER(),(x,y+.11,.31),(pi/2,0,0),bv=.03); ball(.07,SILVER(),(x,y+(-.12 if y<0 else .12),.31))
    for s in(-1,1): ball(.11,mat('#fff3d0',.1,emit=1.2),(1.6,s*.46,.64),(.5,1,1)); ball(.08,mat('#b01818',.2),(-1.6,s*.48,.66),(.5,1,1))
def lamp(h=3.6):
    m=mat('#1d2b26',.4,.6); lathe([(.2,0),(.2,.12),(.1,.3),(.06,.5),(.05,h-.4),(.1,h-.35),(.05,h-.25),(.14,h-.18)],m); ball(.2,mat('#ffedc4',.3,emit=3),(0,0,h)); lathe([(.14,0),(.05,.12),(0,.18)],m,(0,0,h+.16))
def hydrant(c='#b8231d'):
    m=mat(c,.35,kind='paint'); lathe([(.2,0),(.2,.06),(.14,.1),(.14,.5),(.18,.52),(.18,.57),(.13,.68),(.05,.74),(.05,.8),(0,.8)],m); 
    for s in(-1,1): cyl(.07,.1,m,(s*.13,0,.4),(0,s*pi/2,0))
    cyl(.09,.12,m,(0,-.12,.36),(pi/2,0,0)); ball(.03,GOLD(),(0,-.25,.36))
def mailbox(c):
    m=mat(c,.35,kind='paint'); box((.62,.5,.6),m,(0,0,.52),bv=.03); cyl(.25,.62,m,(-.31,0,.82),(0,pi/2,0),bv=.02); box((.44,.02,.05),mat('#101418',.5),(0,-.255,.78),bv=0); box((.3,.015,.14),WHITE(),(0,-.256,.55),bv=0); [box((.07,.07,.24),IRON(),(a*.25,b*.19,.12)) for a in(-1,1) for b in(-1,1)]
def bird(c='#2f5f9c'):
    m=FUR(c); ball(.17,m,(0,0,.2),(1.35,.9,.95)); ball(.115,m,(.19,0,.35)); lathe([(.035,0),(0,.11)],mat('#e59a22',.4),(.29,0,.34),(0,pi/2,0)); box((.26,.12,.03),m,(-.28,0,.23),(0,.35,0),.01); ball(.02,BLACK(),(.24,-.09,.38)); ball(.12,mat('#e8c9a4',.9),(.05,-.03,.15),(1.2,.9,.8)); [tube([(a,-.03,.08),(a,-.03,0)],.012,BLACK()) for a in(-.03,.05)]
def catsit(c='#c8772c'):
    m=FUR(c); ball(.24,m,(0,0,.24),(.9,.9,1.15)); ball(.17,m,(0,-.05,.6)); [lathe([(.06,0),(0,.13)],m,(s*.09,-.03,.71),(0,s*.2,0)) for s in(-1,1)]; [ball(.025,mat('#d8e23a',.1,emit=.3),(s*.06,-.205,.63)) for s in(-1,1)]; ball(.02,mat('#d98a80',.5),(0,-.22,.58)); tube([(.2,.05,.06),(.34,-.05,.1),(.28,-.2,.08)],.045,m); ball(.13,FUR('#f1e6d4'),(0,-.12,.33),(.8,.8,1.1))
def bagel(r=.16,top='#c98a3f'): tor(r,r*.55,mat(top,.4,bump=.3,scale=20))
def run(fn,var,out,A,W,SPP,ex=.2,look='AgX - Medium High Contrast'):
    begin({var}); fn(); sc=S.sc; bpy.context.view_layer.update()
    from bpy_extras.object_utils import world_to_camera_view as wv
    J={}
    for i,ps in TAG.items():
        q=[wv(sc,sc.camera,p.matrix_world@Vector(c)) for p in ps for c in p.bound_box]; J[i]=[min(a.x for a in q),1-max(a.y for a in q),max(a.x for a in q),1-min(a.y for a in q)] if q else None
    json.dump(J,open(out+'.json','w')); c=sc.cycles if False else None
    sc.render.engine='CYCLES'; c=sc.cycles; c.samples=SPP; c.seed=7; c.use_adaptive_sampling=True; c.adaptive_threshold=.04; c.use_denoising=True; c.max_bounces=6; c.diffuse_bounces=2; c.glossy_bounces=3; c.transmission_bounces=6; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=3
    ja=json.load(open(A)); q=[b for b in(ja.get(var),J.get(var)) if b]; q=[[b[0],.5+(b[1]-.5)*.75 if b is ja.get(var) else .5+(b[1]-.5)*.75,b[2],.5+(b[3]-.5)*.75] for b in q]; m=.07; x0,y0,x1,y1=[f(v) for f,v in((min,[b[0] for b in q]),(min,[b[1] for b in q]),(max,[b[2] for b in q]),(max,[b[3] for b in q]))]
    sc.render.use_border=True; sc.render.use_crop_to_border=False; sc.render.border_min_x=max(0,x0-m); sc.render.border_max_x=min(1,x1+m); sc.render.border_min_y=max(0,1-y1-m); sc.render.border_max_y=min(1,1-y0+m); json.dump([max(0,x0-m),max(0,y0-m),min(1,x1+m),min(1,y1+m)],open(out+'.json','w'))
    sc.render.resolution_x=W; sc.render.resolution_y=W*3//4; sc.view_settings.view_transform='AgX'; sc.view_settings.look=look; sc.view_settings.exposure=ex; sc.render.filepath=out+'.png'; t=time.time(); bpy.ops.render.render(write_still=True); print('OK',out,round(time.time()-t),'s',flush=True)
