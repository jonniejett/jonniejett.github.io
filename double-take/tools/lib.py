import bpy, math, random
from math import pi, sin, cos
from mathutils import Matrix, Vector
D=bpy.data
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    MATS.clear(); global PARTS; PARTS=[]
MATS={}; PARTS=[]
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]+[1]
def mat(col,rough=.5,metal=0,kind='',bump=.0,emit=0,scale=8):
    k=(col,rough,metal,kind,bump,emit,scale)
    if k in MATS: return MATS[k]
    m=D.materials.new('m'+str(len(MATS))); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; N=nt.nodes.new; Lk=nt.links.new
    b.inputs['Base Color'].default_value=lin(col); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if kind=='glass': b.inputs['Transmission Weight'].default_value=1; b.inputs['IOR'].default_value=1.45
    if emit: b.inputs['Emission Color'].default_value=lin(col); b.inputs['Emission Strength'].default_value=emit
    if kind in('paint','ceramic'): b.inputs['Coat Weight'].default_value=.6; b.inputs['Coat Roughness'].default_value=.08
    if kind!='glass' and not emit:
        tc=N('ShaderNodeTexCoord'); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=7
        if kind=='wood':
            mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.55,7,7); Lk(tc.outputs['Object'],mp.inputs[0]); Lk(mp.outputs[0],n.inputs['Vector']); n.inputs['Scale'].default_value=1.6; n.inputs['Distortion'].default_value=.7
            r=N('ShaderNodeValToRGB'); c=lin(col); r.color_ramp.elements[0].position=.32; r.color_ramp.elements[1].position=.68; r.color_ramp.elements[0].color=[x*.38 for x in c[:3]]+[1]; r.color_ramp.elements[1].color=[min(1,x*1.25) for x in c[:3]]+[1]
            Lk(n.outputs['Fac'],r.inputs[0]); Lk(r.outputs[0],b.inputs['Base Color'])
        else:
            Lk(tc.outputs['Object'],n.inputs['Vector']); r=N('ShaderNodeValToRGB'); c=lin(col); q=.55 if metal else .87
            r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.62; r.color_ramp.elements[0].color=[x*(.93 if kind=='paint' else q) for x in c[:3]]+[1]; r.color_ramp.elements[1].color=c
            Lk(n.outputs['Fac'],r.inputs[0]); Lk(r.outputs[0],b.inputs['Base Color'])
            mr=N('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=min(1,rough*1.5+.05); mr.inputs['To Max'].default_value=rough*.75; Lk(n.outputs['Fac'],mr.inputs[0]); Lk(mr.outputs[0],b.inputs['Roughness'])
        bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump or (.12 if kind=='wood' else .05); bp.inputs['Distance'].default_value=.02; Lk(n.outputs['Fac'],bp.inputs['Height']); Lk(bp.outputs[0],b.inputs['Normal'])
    MATS[k]=m; return m
BRASS=lambda:mat('#c99a45',.26,1); GOLD=lambda:mat('#e2b04a',.18,1); SILVER=lambda:mat('#c9ccd2',.24,1); IRON=lambda:mat('#4a4c52',.5,1,bump=.25); COPPER=lambda:mat('#c06f45',.28,1); STEEL=lambda:mat('#9da3ab',.33,1)
BLACK=lambda:mat('#17181c',.35); WHITE=lambda:mat('#efe9dc',.35,0,'ceramic'); WOOD=lambda c='#8a5630':mat(c,.45,0,'wood'); GLASS=lambda c='#f3f8f7':mat(c,.02,0,'glass'); PAPER=lambda c='#e6d8b8':mat(c,.85,bump=.1,scale=3); RUB=lambda c='#222':mat(c if len(c)>4 else '#222222',.7)
def P(ob,m,loc=(0,0,0),rot=(0,0,0),sc=None):
    if ob.name not in bpy.context.scene.collection.objects: bpy.context.scene.collection.objects.link(ob)
    if m: ob.data.materials.clear(); ob.data.materials.append(m)
    ob.location=loc; ob.rotation_euler=rot
    if sc: ob.scale=sc if hasattr(sc,'__len__') else (sc,)*3
    PARTS.append(ob); return ob
def mk(v,f,smooth=35):
    me=D.meshes.new('g'); me.from_pydata(v,[],f); me.update()
    import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    if smooth: me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(smooth))
    return D.objects.new('g',me)
def lathe(p,m,loc=(0,0,0),rot=(0,0,0),sc=None,seg=40):
    v=[];f=[];n=len(p)
    for i in range(seg):
        a=i/seg*2*pi
        for r,z in p: v.append((max(r,1e-4)*cos(a),max(r,1e-4)*sin(a),z))
    for i in range(seg):
        j=(i+1)%seg
        for k in range(n-1): f.append((i*n+k,j*n+k,j*n+k+1,i*n+k+1))
    if p[0][0]>.001: f.append(tuple(i*n for i in range(seg))[::-1])
    if p[-1][0]>.001: f.append(tuple(i*n+n-1 for i in range(seg)))
    return P(mk(v,f),m,loc,rot,sc)
def cyl(r,h,m,loc=(0,0,0),rot=(0,0,0),bv=.02,r2=None,seg=40):
    q=r if r2 is None else r2; bv=min(bv,h/3,r/2); return lathe([(r-bv,0),(r,bv),(q,h-bv),(q-min(bv,q/2),h)],m,loc,rot,seg=seg)
def ball(r,m,loc=(0,0,0),sc=(1,1,1),rot=(0,0,0)):
    return lathe([(r*sin(i/20*pi),-r*cos(i/20*pi)) for i in range(21)],m,loc,rot,sc)
def box(s,m,loc=(0,0,0),rot=(0,0,0),bv=.03):
    x,y,z=[q/2 for q in s]; v=[(a*x,b*y,c*z) for a in(-1,1) for b in(-1,1) for c in(-1,1)]
    o=mk(v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],0)
    if bv: b=o.modifiers.new('b','BEVEL'); b.width=min(bv,min(s)*.3); b.segments=3; o.data.shade_smooth()
    return P(o,m,loc,rot)
def tor(R,r,m,loc=(0,0,0),rot=(0,0,0),sc=None,a0=0,a1=2*pi):
    full=abs(a1-a0-2*pi)<.01; return tube([(R*cos(a0+(a1-a0)*i/36),R*sin(a0+(a1-a0)*i/36),0) for i in range(36 if full else 37)],r,m,full,loc,rot,sc)
def tube(pts,r,m,cyc=False,loc=(0,0,0),rot=(0,0,0),sc=None,radii=None):
    c=D.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=5; c.use_fill_caps=True; s=c.splines.new('POLY'); s.points.add(len(pts)-1)
    for i,p in enumerate(pts): s.points[i].co=(*p,1); s.points[i].radius=radii[i] if radii else 1
    s.use_cyclic_u=cyc; s.use_smooth=True; return P(D.objects.new('c',c),m,loc,rot,sc)
def extr(polys,h,m,loc=(0,0,0),rot=(0,0,0),bv=.012,sc=None):
    c=D.curves.new('e','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=max(.001,h/2-bv); c.bevel_depth=bv; c.bevel_resolution=2
    for pts in polys:
        s=c.splines.new('POLY'); s.points.add(len(pts)-1)
        for i,p in enumerate(pts): s.points[i].co=(p[0],p[1],0,1)
        s.use_cyclic_u=True
    return P(D.objects.new('e',c),m,(loc[0],loc[1],loc[2]+h/2) if rot==(0,0,0) else loc,rot,sc)
def text(t,size,m,loc=(0,0,0),rot=(0,0,0),h=.01):
    c=D.curves.new('t','FONT'); c.body=t; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=h; return P(D.objects.new('t',c),m,loc,rot)
circ=lambda r,x=0,y=0,n=36:[(x+r*cos(i/n*2*pi),y+r*sin(i/n*2*pi)) for i in range(n)]
rect=lambda x,y,w,h:[(x,y),(x+w,y),(x+w,y+h),(x,y+h)]
def bez(a,b,c,d,n=14): return [tuple((1-t)**3*a[i]+3*(1-t)**2*t*b[i]+3*(1-t)*t*t*c[i]+t**3*d[i] for i in range(len(a))) for t in [k/n for k in range(n+1)]]
def group(fn,*a):
    n=len(PARTS); info=fn(*a); ps=PARTS[n:]; e=D.objects.new('E',None); bpy.context.scene.collection.objects.link(e)
    for p in ps:
        if p.parent is None: p.parent=e
    return e,ps,info

# ---------- objects. Each returns (label, half-width, half-depth, height). FLAT ones lie face up. ----------
def candle(r):
    lathe([(.0,0),(.42,0),(.45,.05),(.4,.09),(.12,.14),(.09,.35),(.16,.42),(.2,.55),(.17,.56),(0,.5)],BRASS()); h=r.uniform(.6,1.05); c=mat(r.choice(['#efe3c4','#b23a35']),.5)
    lathe([(.13,.5),(.135,.5+h*.9),(.12,.5+h),(.05,.47+h),(0,.47+h)],c); tube([(0,0,.46+h),(.01,0,.55+h)],.012,BLACK()); lathe([(0,.5+h),(.045,.56+h),(.05,.61+h),(.02,.72+h),(0,.8+h)],mat('#ffb347',.5,emit=14)); return 'candlestick',.45,.45,.8+h
def hourglass(r):
    w=WOOD('#6b3d22')
    for z in(0,1.42): cyl(.42,.1,w,(0,0,z))
    for i in range(3): a=i*2.094; lathe([(.03,.1),(.05,.4),(.03,.76),(.05,1.1),(.03,1.42)],w,(.34*cos(a),.34*sin(a),0))
    lathe([(.24,.12),(.29,.3),(.22,.58),(.04,.76),(.22,.94),(.29,1.22),(.24,1.4)],GLASS()); s=mat('#d9b27a',.9); lathe([(0,.13),(.22,.13),(.25,.28),(.12,.44),(0,.5)],s); lathe([(.02,.79),(.16,.95),(.2,1.06),(0,1.04)],s); return 'hourglass',.42,.42,1.52
def globe(r):
    lathe([(0,0),(.42,0),(.42,.06),(.1,.14),(.07,.3),(0,.34)],WOOD('#5a3218')); m=mat('#3f7f95',.35,kind='paint'); nt=m.node_tree
    g=m.copy(); nt=g.node_tree; b=nt.nodes['Principled BSDF']; n=[x for x in nt.nodes if x.type=='TEX_NOISE'][0]; n.inputs['Scale'].default_value=2.1; rr=[x for x in nt.nodes if x.type=='VALTORGB'][0]; e=rr.color_ramp; e.interpolation='CONSTANT'; e.elements[0].color=lin('#3b7d96'); e.elements[0].position=0; e.elements[1].position=.53; e.elements[1].color=lin('#c9a763')
    ball(.58,g,(0,0,.98),rot=(.4,0,r.random()*6)); tor(.66,.035,BRASS(),(0,0,.98),(pi/2,0,.0)); ball(.05,BRASS(),(0,0,1.66)); return 'globe',.66,.6,1.7
def teapot(r):
    c=r.choice([('white','#ece5d6'),('blue','#2f5f8a'),('green','#4b7a5c')]); m=mat(c[1],.18,kind='ceramic'); lathe([(.28,0),(.5,.12),(.6,.35),(.54,.62),(.33,.8),(.3,.82)],m); lathe([(.32,.82),(.26,.9),(.06,.96),(.05,1),(.1,1.05),(.07,1.12),(0,1.14)],m)
    tube(bez((.5,0,.28),(.85,0,.3),(.72,0,.68),(1,0,.8)),.1,m,radii=[1.25-.65*i/14 for i in range(15)]); tube(bez((-.5,0,.62),(-1.05,0,.85),(-1.05,0,.1),(-.52,0,.22)),.05,m); tor(.555,.012,GOLD(),(0,0,.55)); return c[0]+' teapot',.95,.6,1.14
def teacup(r):
    m=WHITE(); lathe([(0,0),(.46,.04),(.5,.08),(.2,.05),(0,.05)],m); lathe([(.14,.06),(.17,.09),(.3,.25),(.35,.47),(.33,.47),(.27,.25),(.1,.13),(0,.12)],m); lathe([(0,.36),(.305,.36)],mat('#5b2f14',.1)); tor(.345,.01,GOLD(),(0,0,.47)); tor(.12,.028,m,(.4,0,.3),(pi/2,0,0)); return 'teacup',.5,.5,.5
def key(r):
    c=r.choice([('brass',BRASS()),('silver',SILVER()),('rusty',mat('#7a4326',.75,.6,bump=.5))]); m=c[1]; s=1
    for x,y in((-.62,.13),(-.62,-.13),(-.8,0)): tor(.13,.035,m,(x,y,.05))
    lathe([(.05,0),(.05,1.05),(.065,1.06),(.065,1.12),(.04,1.15)],m,(-.5,0,.05),(0,pi/2,0)); tor(.07,.025,m,(-.42,0,.05),(0,pi/2,0)); extr([[(.35,0),(.35,-.27),(.43,-.27),(.43,-.17),(.49,-.17),(.49,-.27),(.6,-.27),(.6,0)]],.05,m,(0,0,.025)); return c[0]+' key',.95,.3,.1
def watch(r):
    lathe([(0,0),(.4,0),(.46,.05),(.46,.11),(.4,.15),(.38,.13),(0,.13)],GOLD()); cyl(.37,.012,mat('#f5efdf',.5),(0,0,.128)); K=BLACK()
    for i in range(12): a=i*pi/6; box((.02,.07,.008),K,(.31*sin(a),.31*cos(a),.143),(0,0,-a),0)
    box((.022,.2,.01),K,(.05,.08,.15),(0,0,-.55),0); box((.016,.28,.01),K,(-.06,.12,.152),(0,0,.45),0); cyl(.05,.1,GOLD(),(0,.46,.07),(-pi/2,0,0)); tor(.09,.02,GOLD(),(0,.62,.07))
    for i in range(13): t=i/12; tor(.05,.014,GOLD(),(.1+t*.75,.7+.16*sin(t*7),.04),(0 if i%2 else 1.1,0,t*3),(1.5,1,1))
    return 'pocket watch',.65,.6,.16
def magnifier(r):
    tor(.42,.045,BRASS(),(-.3,0,.07)); lathe([(0,-.03),(.25,-.025),(.41,0),(.25,.025),(0,.03)],GLASS(),(-.3,0,.07)); lathe([(.035,0),(.05,.15),(.08,.2),(.09,.5),(.065,.85),(0,.88)],WOOD('#3a2014'),(.12,0,.07),(0,pi/2,0)); lathe([(.06,0),(.06,.12)],BRASS(),(.12,0,.07),(0,pi/2,0)); return 'magnifying glass',.95,.45,.14
def compass(r):
    lathe([(0,0),(.42,0),(.45,.05),(.45,.16),(.4,.18),(.38,.12),(0,.12)],BRASS()); cyl(.37,.01,mat('#efe6cf',.6),(0,0,.12)); extr([[(0,.3),(.06,0),(-.06,0)]],.02,mat('#b8241f',.3),(0,0,.135),bv=.002); extr([[(0,-.3),(.06,0),(-.06,0)]],.02,BLACK(),(0,0,.135),bv=.002); ball(.03,BRASS(),(0,0,.155))
    for t,x,y in(('N',0,.32),('S',0,-.32),('E',.32,0),('W',-.32,0)): text(t,.11,BLACK(),(x,y,.133),h=.001)
    tor(.12,.025,BRASS(),(0,.55,.08)); return 'compass',.46,.6,.18
def dice(r):
    c=r.choice([('red','#b3241f','#ffffff'),('white','#f1ece0','#17181c')]); m=mat(c[1],.18,kind='ceramic'); d=mat(c[2],.4)
    for x,y,a in((-.2,0,.3),(.24,.1,1.1)):
        o=box((.36,.36,.36),m,(x,y,.18),(0,0,a),.05); F=[(0,0,1,r.randint(1,6)),(0,-1,0,r.randint(1,6)),(1,0,0,r.randint(1,6))]
        for nx,ny,nz,k in F:
            for u,v in {1:[(0,0)],2:[(-1,1),(1,-1)],3:[(-1,1),(0,0),(1,-1)],4:[(-1,1),(1,1),(-1,-1),(1,-1)],5:[(-1,1),(1,1),(-1,-1),(1,-1),(0,0)],6:[(-1,1),(1,1),(-1,-1),(1,-1),(-1,0),(1,0)]}[k]:
                u*=.095;v*=.095; q=Vector((u,v,.177) if nz else ((u,-.177,v) if ny else (.177,u,v))); q.rotate(Matrix.Rotation(a,3,'Z')); ball(.034,d,(x+q.x,y+q.y,.18+q.z),(1,1,.35) if nz else (1,1,1))
    return c[0]+' dice',.45,.35,.36
def pawn(r):
    c=r.choice([('white',mat('#e9dcc0',.3,kind='ceramic')),('black',mat('#1d1a18',.25,kind='ceramic'))]); lathe([(0,0),(.27,0),(.28,.08),(.2,.16),(.1,.32),(.08,.52),(.17,.56),(.08,.6),(.15,.68),(.17,.77),(.12,.88),(0,.92)],c[1]); return c[0]+' chess pawn',.28,.28,.92
def king(r):
    c=r.choice([('white',mat('#e9dcc0',.3,kind='ceramic')),('black',mat('#1d1a18',.25,kind='ceramic'))]); m=c[1]; lathe([(0,0),(.33,0),(.34,.1),(.22,.2),(.12,.45),(.1,.8),(.22,.86),(.1,.92),(.14,1),(.21,1.22),(.1,1.28),(0,1.3)],m); box((.05,.05,.24),m,(0,0,1.4),bv=.01); box((.17,.05,.05),m,(0,0,1.43),bv=.01); return c[0]+' chess king',.34,.34,1.52
def spool(r):
    c=r.choice([('red','#b02a30'),('blue','#2b5fa6'),('green','#2f7d4f'),('yellow','#d9a520')]); w=WOOD('#c79a63')
    for z in(0,.6): cyl(.26,.08,w,(0,0,z))
    cyl(.1,.6,w,(0,0,.05)); m=mat(c[1],.75)
    for i in range(13): tor(.19,.026,m,(0,0,.11+i*.039))
    return c[0]+' spool of thread',.27,.27,.68
def button(r):
    c=r.choice([('red','#c2312f'),('blue','#2f6fb0'),('green','#3c8a55'),('black','#1a1b20')]); extr([circ(.24)]+[circ(.035,x,y,12) for x in(-.065,.065) for y in(-.065,.065)],.07,mat(c[1],.25,kind='paint'),bv=.02); tor(.21,.025,mat(c[1],.25,kind='paint'),(0,0,.07)); return c[0]+' button',.25,.25,.1
def coin(r):
    m=r.choice([('gold',GOLD()),('silver',SILVER())]); cyl(.27,.05,m[1],bv=.01); tor(.24,.014,m[1],(0,0,.05)); text(r.choice(['$','5','1']),.3,m[1],(0,0,.05),h=.012); return m[0]+' coin',.27,.27,.06
def marble(r):
    c=r.choice([('blue','#5a9ff0'),('green','#62d08a'),('amber','#f0a040')]); ball(.19,GLASS(c[1]),(0,0,.19)); extr([[(-.04,-.12),(.07,-.02),(.03,.12),(-.07,.03)]],.03,mat('#ffffff',.4),(0,0,.17),bv=.01); return c[0]+' marble',.2,.2,.38
def bulb(r):
    lathe([(.13,.0),(.14,.1),(.24,.3),(.3,.5),(.25,.7),(.12,.8),(0,.82)],GLASS(),(0,0,.32)); lathe([(0,0),(.05,0),(.09,.06),(.14,.08)]+[(.14+.012*(i%2),.1+i*.03) for i in range(8)]+[(.14,.34)],BRASS()); tube([(-.05,0,.4),(-.09,0,.72),(-.04,0,.8),(0,0,.72),(.04,0,.8),(.09,0,.72),(.05,0,.4)],.012,COPPER()); return 'light bulb',.3,.3,1.14
def camera(r):
    box((1.15,.38,.68),mat('#1f1d1c',.65,bump=.5,scale=40),(0,0,.36)); box((1.16,.39,.12),SILVER(),(0,0,.74)); box((.36,.36,.16),SILVER(),(0,0,.86)); lathe([(.3,0),(.3,.12),(.26,.13),(.26,.3),(.28,.31),(.28,.4),(.23,.4),(.2,.3),(0,.3)],SILVER(),(0,-.19,.38),(pi/2,0,0)); lathe([(.2,0),(.12,.05),(0,.07)],mat('#20304a',.03),(0,-.47,.38),(pi/2,0,0)); cyl(.09,.08,SILVER(),(.4,0,.8)); cyl(.12,.07,SILVER(),(-.4,0,.8)); box((.16,.02,.1),GLASS('#a8c0d0'),(.3,-.2,.74)); return 'camera',.6,.45,.95
def phone(r):
    m=mat('#15161a',.16,kind='ceramic'); lathe([(.72,0),(.72,.08),(.6,.3),(.42,.5),(0,.52)],m,sc=(1,.85,1)); lathe([(.36,0),(.38,.05),(.3,.09),(0,.09)],BRASS(),(0,-.3,.33),(.75,0,0)); 
    for i in range(10): a=.5+i*.52; q=Vector((.27*cos(a),.27*sin(a),.1)); q.rotate(Matrix.Rotation(.75,3,'X')); ball(.045,mat('#f1ead8',.5),(q.x,-.3+q.y,.33+q.z),(1,1,.5))
    for x in(-.35,.35): box((.1,.3,.22),m,(x,.05,.55))
    tube([(-.7,.05,.72),(-.4,.05,.78),(.4,.05,.78),(.7,.05,.72)],.09,m); 
    for s in(-1,1): lathe([(.2,0),(.22,.08),(.12,.2),(0,.22)],m,(s*.7,.05,.55))
    return 'rotary phone',.92,.65,.9
def lantern(r):
    m=r.choice([IRON(),mat('#9c2b24',.4,.3)]); lathe([(0,0),(.4,0),(.42,.2),(.3,.26),(.28,.3)],m); lathe([(.27,.3),(.36,.55),(.3,.85),(.24,.95)],GLASS()); lathe([(.3,.95),(.33,1),(.2,1.18),(.12,1.2),(.12,1.28),(0,1.3)],m); lathe([(0,.36),(.05,.44),(.055,.52),(.02,.68),(0,.74)],mat('#ffb347',.5,emit=20))
    for s in(-1,1): tube([(s*.4,0,.15),(s*.46,0,.6),(s*.33,0,1.02)],.025,m)
    tor(.44,.02,m,(0,0,1.05),(pi/2,0,0),a0=0,a1=pi); return 'lantern',.48,.45,1.5
def bell(r):
    lathe([(.42,0),(.4,.05),(.3,.2),(.25,.42),(.16,.55),(.05,.58)],GOLD()); lathe([(.05,.56),(.07,.62),(.05,.68),(.1,.85),(.08,1.02),(0,1.05)],WOOD('#3a2014')); return 'hand bell',.42,.42,1.05
def bottle(r):
    c=r.choice([('green','#4aa06a'),('blue','#3f74d0'),('amber','#c97a2a'),('clear','#eef6f4')]); lathe([(.24,0),(.27,.04),(.27,.7),(.2,.86),(.09,.98),(.09,1.18),(.12,1.2),(.12,1.26),(.07,1.26),(.07,.98),(.17,.84),(.235,.7),(.235,.07),(0,.05)],GLASS(c[1])); lathe([(0,1.18),(.068,1.18),(.08,1.36),(0,1.37)],mat('#b98d5b',.9,bump=.5,scale=20)); return c[0]+' bottle',.28,.28,1.37
def quill(r):
    lathe([(.0,0),(.28,0),(.3,.05),(.3,.2),(.13,.3),(.13,.38),(.17,.4),(.1,.4),(.08,.2),(0,.12)],mat('#1c2a44',.08,kind='ceramic')); lathe([(0,.2),(.08,.2)],BLACK()); p=bez((0,0,.2),(.1,0,.7),(.25,0,1.2),(.6,0,1.6)); tube(p,.016,mat('#f3ead6',.5)); v=[];f=[]
    for i in range(5,15):
        x,_,z=p[i]; t=(i-5)/9; w=.17*sin(min(1,t*1.15+.12)*pi)**.6; v+=[(x-w*.8,.03,z+w*.5),(x,0,z),(x+w*.8,.03,z-w*.5)]
    for i in range(9): f+=[(i*3,i*3+1,i*3+4,i*3+3),(i*3+1,i*3+2,i*3+5,i*3+4)]
    P(mk(v,f,60),mat(r.choice(['#f0ece2','#7b3036','#3c5c74']),.8)); return 'feather quill',.4,.3,1.6
def domino(r):
    m=mat('#f0e9d8',.25,kind='ceramic'); box((.42,.82,.12),m,(0,0,.06),bv=.04); box((.34,.015,.01),BLACK(),(0,0,.122),bv=0)
    for s in(-1,1):
        for u,v in {2:[(-1,1),(1,-1)],3:[(-1,1),(0,0),(1,-1)],4:[(-1,1),(1,1),(-1,-1),(1,-1)],5:[(-1,1),(1,1),(-1,-1),(1,-1),(0,0)]}[r.randint(2,5)]: cyl(.034,.006,BLACK(),(u*.1,s*.2+v*.1,.12),bv=0,seg=16)
    return 'domino',.22,.42,.12
def card(r):
    s=r.choice([('ace of hearts','A','#c0221f','h'),('king of spades','K','#17181c','s'),('queen of diamonds','Q','#c0221f','d')]); box((.8,1.12,.02),mat('#f7f3e9',.45,scale=2),(0,0,.01),bv=.004); m=mat(s[2],.5); text(s[1],.24,m,(-.29,.42,.021),h=.001); text(s[1],.24,m,(.29,-.42,.021),(0,0,pi),h=.001)
    if s[3]=='d': g=[(0,.3),(.2,0),(0,-.3),(-.2,0)]
    else:
        g=[(0,-.26)]+bez((0,-.26),(.45,.05),(.25,.35),(0,.12))[1:]+bez((0,.12),(-.25,.35),(-.45,.05),(0,-.26))[1:-1]
        if s[3]=='s': g=[(x,-y) for x,y in g]; extr([[(-.09,-.3),(.09,-.3),(.02,-.05),(-.02,-.05)]],.004,m,(0,0,.02),bv=0)
    extr([g],.004,m,(0,0,.02),bv=0); return s[0],.4,.56,.03
def padlock(r):
    c=r.choice([BRASS(),STEEL()]); box((.62,.26,.52),c,(0,0,.26),bv=.06); tube([(-.2,0,.45),(-.2,0,.72)]+[(.2*-cos(i/10*pi),0,.72+.2*sin(i/10*pi)) for i in range(11)]+[(.2,0,.45)],.05,STEEL()); cyl(.07,.02,BLACK(),(0,-.13,.28),(pi/2,0,0)); box((.05,.02,.14),BLACK(),(0,-.14,.2),bv=0); return 'padlock',.33,.16,.98
def scissors(r):
    m=STEEL(); h=r.choice([BLACK(),mat('#b3241f',.3,kind='paint')])
    for s in(-1,1): extr([[(-.05,-.1),(.07,-.1),(.05,.4),(0,.95),(-.04,.4)]],.03,m,(0,0,.03+.03*(s>0)),bv=.005).rotation_euler=(0,0,s*.2); a=s*.2; tube([(0,-.05,.05),(s*.09,-.3,.05)],.04,h); tor(.17,.045,h,(s*.18,-.48,.05),sc=(1,1.25,1))
    cyl(.05,.05,m,(0,.03,.05)); return 'scissors',.42,.95,.1
def wrench(r):
    o=[(-.09,-.6),(.09,-.6),(.08,.55)]+[(.24,.66),(.28,.85),(.2,1.05),(.1,1.08),(.1,.84),(-.1,.84),(-.1,1.08),(-.2,1.05),(-.28,.85),(-.24,.66),(-.08,.55)]; extr([o],.09,STEEL(),bv=.02); extr([circ(.23,0,-.72),circ(.13,0,-.72,6)],.1,STEEL(),bv=.02); return 'wrench',.28,1.05,.1
def hammer(r):
    lathe([(.06,0),(.08,.1),(.07,.5),(.05,1),(.06,1.5)],WOOD('#b5803f'),(0,-.75,.14),(-pi/2,0,0)); lathe([(.13,0),(.14,.03),(.14,.12),(.09,.18),(.09,.5)],IRON(),(.42,.72,.14),(0,-pi/2,0)); extr([[(-.05,.62),(-.05,.82),(-.3,.8),(-.5,.62),(-.28,.66)]],.12,IRON(),(0,0,.08),bv=.02); return 'hammer',.5,.95,.28
def screwdriver(r):
    c=r.choice([('red','#c02a22'),('yellow','#e0a81c'),('blue','#2a62b0')]); lathe([(0,0),(.09,.02),(.12,.1),(.1,.3),(.12,.5),(.06,.58)],mat(c[1],.15,kind='paint'),(0,-.75,.12),(-pi/2,0,0)); cyl(.035,.9,STEEL(),(0,-.2,.12),(-pi/2,0,0),bv=.005); box((.09,.14,.025),STEEL(),(0,.72,.12)); return c[0]+' screwdriver',.14,.8,.24
def brush(r):
    c=r.choice(['#d8a328','#2f7fb8','#c23a34']); lathe([(0,0),(.04,.02),(.06,.3),(.045,.7)],WOOD('#a8692f'),(0,-.8,.09),(-pi/2,0,0)); box((.2,.2,.1),SILVER(),(0,0,.09)); box((.21,.32,.09),mat('#4a3324',.9,bump=.8,scale=40),(0,.24,.09)); box((.2,.16,.08),mat(c,.3),(0,.42,.09),bv=.035); return 'paintbrush',.13,.8,.16
def tin(r):
    c=r.choice([('TEA','#2f6b52'),('NAILS','#8a2f28'),('COFFEE','#3a2a5a'),('PAINT','#c98a2a')]); cyl(.42,.9,mat(c[1],.35,.3,kind='paint')); 
    for z in(0,.87): tor(.42,.022,STEEL(),(0,0,z+.02))
    cyl(.3,.03,STEEL(),(0,0,.9)); box((.55,.02,.34),PAPER(),(0,-.415,.45),bv=.004); text(c[0],.17,BLACK(),(0,-.428,.45),(pi/2,0,0),h=.002); return c[0].lower()+' tin',.44,.44,.95
def toycar(r):
    c=r.choice([('green','#2f7a4a'),('blue','#2a5fae'),('yellow','#dba51e')]); m=mat(c[1],.15,.1,kind='paint'); box((1.05,.46,.2),m,(0,0,.22),bv=.08); box((.55,.4,.2),m,(-.04,0,.4),bv=.08); box((.45,.415,.12),mat('#1b2733',.05),(-.04,0,.4),bv=.03)
    for x in(-.33,.33):
        for y in(-.23,.23): cyl(.13,.08,BLACK(),(x,y+.04,.13),(pi/2,0,0)); cyl(.07,.09,SILVER(),(x,y+.045,.13),(pi/2,0,0))
    for y in(-.15,.15): ball(.04,SILVER(),(.52,y,.25))
    return c[0]+' toy car',.54,.27,.5
def firetruck(r):
    m=mat('#b81f1c',.15,.1,kind='paint'); box((1.0,.5,.36),m,(-.2,0,.34),bv=.04); box((.42,.48,.52),m,(.53,0,.42),bv=.06); box((.2,.485,.2),mat('#1b2733',.05),(.6,0,.54),bv=.02); box((1.42,.505,.05),mat('#f3eede',.4),(0,0,.3),bv=.005)
    for x in(-.45,.5):
        for y in(-.25,.25): cyl(.15,.09,BLACK(),(x,y+.045,.15),(pi/2,0,0)); cyl(.08,.1,GOLD(),(x,y+.05,.15),(pi/2,0,0))
    for y in(-.09,.09): tube([(-.68,y,.58),(.3,y,.58)],.018,SILVER())
    for i in range(9): tube([(-.64+i*.115,-.09,.58),(-.64+i*.115,.09,.58)],.012,SILVER())
    box((.12,.2,.07),mat('#3f78e0',.2,emit=1.5),(.5,0,.71),bv=.02); text('24',.24,GOLD(),(-.2,-.256,.42),(pi/2,0,0),h=.004); return 'toy fire truck',.76,.3,.75
def duck(r):
    m=mat('#efbe1a',.25,kind='paint'); ball(.38,m,(0,0,.29),(1.15,.85,.75)); ball(.24,m,(.24,0,.68)); lathe([(.12,0),(.06,.15),(0,.2)],m,(-.36,0,.4),(0,-.9,0)); ball(.1,mat('#e06a18',.3,kind='paint'),(.47,0,.65),(1.3,1,.45))
    for s in(-1,1): ball(.035,BLACK(),(.38,s*.13,.76)); ball(.2,m,(-.04,s*.27,.35),(1.2,.4,.7))
    return 'rubber duck',.5,.35,.92
def acorn(r): lathe([(0,0),(.04,.03),(.15,.16),(.17,.34)],mat('#9a5a24',.25,kind='paint'),(0,0,0)); lathe([(.19,.32),(.2,.38),(.14,.47),(.04,.5),(.03,.6),(0,.6)],mat('#5b3a1e',.9,bump=1,scale=30)); return 'acorn',.2,.2,.6
def shell(r):
    n=90; p=[];rd=[]
    for i in range(n): t=i/n; a=t*7*pi; q=.05+.34*t; p.append((q*cos(a),q*sin(a),.65*(1-t)+.18*t)); rd.append(.12+t*1.1)
    tube(p,.17,mat('#e2b79a',.3,kind='ceramic',scale=5),radii=rd); return 'seashell',.55,.55,.75
def ring(r):
    c=r.choice([('ruby','#d0163a'),('emerald','#12a05a'),('sapphire','#2450d8')]); tor(.19,.03,GOLD(),(0,0,.22),(pi/2,0,0)); cyl(.08,.05,GOLD(),(0,0,.42)); lathe([(0,0),(.12,.1),(.08,.15),(0,.15)],GLASS(c[1]),(0,0,.44),seg=8); return c[0]+' ring',.24,.1,.6
def glasses(r):
    m=r.choice([BLACK(),GOLD(),mat('#6b3518',.2,kind='paint')])
    for s in(-1,1): tor(.24,.03,m,(s*.31,0,.28),(pi/2,0,0)); lathe([(0,0),(.23,0)],GLASS(),(s*.31,0,.28),(pi/2,0,0)); tube([(s*.55,0,.33),(s*.57,.1,.34),(s*.5,.75,.3),(s*.47,.9,.16)],.022,m)
    tube([(-.09,0,.32),(0,-.02,.37),(.09,0,.32)],.022,m); return 'eyeglasses',.6,.5,.55
def whistle(r):
    m=r.choice([('silver',SILVER()),('red',mat('#c02a22',.2,kind='paint'))]); cyl(.2,.24,m[1],(0,.12,.2),(pi/2,0,0)); box((.42,.22,.14),m[1],(.26,0,.32),bv=.02); box((.08,.2,.06),BLACK(),(.12,0,.38),bv=0); tor(.07,.018,SILVER(),(-.24,0,.24),(pi/2,0,0)); return m[0]+' whistle',.45,.15,.42
def anchor(r):
    m=IRON(); tube([(0,-.55,.06),(0,.45,.06)],.05,m); tor(.11,.03,m,(0,.57,.06)); tube([(-.26,.3,.06),(.26,.3,.06)],.04,m); tube([(.48*sin(a),-.12-.45*cos(a),.06) for a in[i/10*1.35 for i in range(-10,11)]],.05,m)
    for s in(-1,1): extr([[(s*.36,-.2),(s*.6,-.24),(s*.52,.06)]],.06,m,(0,0,.03),bv=.01)
    return 'anchor',.6,.68,.12
def horseshoe(r):
    a=[.6+i/20*(2*pi-1.2)-pi/2 for i in range(21)]; o=[(.46*cos(t),.52*sin(t)) for t in a]+[(.29*cos(t),.34*sin(t)) for t in a[::-1]]; extr([o],.09,mat('#6b5a4c',.55,1,bump=.5),bv=.02)
    for t in a[2:-2:3]: cyl(.03,.02,BLACK(),(.375*cos(t),.43*sin(t),.085),bv=0,seg=10)
    return 'horseshoe',.48,.54,.1
def baseball(r):
    ball(.36,mat('#ece4d2',.6,bump=.2,scale=30),(0,0,.36),rot=(.5,.3,0)); p=[]
    for i in range(60): t=i/60*2*pi; v=Vector((cos(t)+.42*cos(3*t),sin(t)-.42*sin(3*t),1.3*sin(2*t))).normalized()*.362; v.rotate(Matrix.Rotation(.6,3,'X')); p.append((v.x,v.y,v.z+.36))
    tube(p,.013,mat('#b3241f',.6),True); return 'baseball',.36,.36,.72
def harmonica(r):
    box((1.05,.26,.09),SILVER(),(0,0,.25),bv=.03); box((1.0,.25,.12),mat('#7a2320',.4),(0,0,.15),bv=.005); box((1.05,.26,.09),SILVER(),(0,0,.05),bv=.03)
    for i in range(10): box((.06,.02,.07),BLACK(),(-.43+i*.095,-.125,.15),bv=0)
    return 'harmonica',.54,.16,.3
def matchbox(r):
    box((.62,.4,.18),mat('#c2341f',.6),(0,0,.09),bv=.01); box((.5,.3,.004),mat('#f0c94a',.6),(0,0,.182),bv=0); text('MATCHES',.105,mat('#7a1410',.5),(0,0,.186),h=.001); w=mat('#e2c48e',.7)
    for i in range(3): tube([(-.2+i*.2,-.3-.05*i,.02),(.25+i*.12,-.42+.02*i,.02)],.018,w); ball(.03,mat('#a81f18',.6),(.25+i*.12,-.42+.02*i,.025))
    return 'matchbox',.38,.35,.19
def thimble(r): lathe([(.17,0),(.18,.03),(.15,.08),(.13,.28),(.08,.36),(0,.38)],mat('#c9ccd2',.28,1,bump=.8,scale=60)); return 'thimble',.18,.18,.38
def pin(r): tube([(-.42,.09,.04),(.38,.09,.04)]+[(.38+.09*sin(i/8*pi),.09*cos(i/8*pi),.04) for i in range(1,9)]+[(-.36,-.06,.04)],.022,SILVER()); box((.16,.24,.07),SILVER(),(-.42,.01,.04)); return 'safety pin',.5,.14,.08
def gear(r):
    n=r.choice([10,12,14]); o=[]
    for i in range(n):
        a=i/n*2*pi; w=2*pi/n
        for q,u in((.36,.0),(.36,.22),(.47,.3),(.47,.6),(.36,.7)): o.append((q*cos(a+u*w),q*sin(a+u*w)))
    c=r.choice([('brass',BRASS()),('iron',IRON()),('copper',COPPER())]); extr([o,circ(.09)]+[circ(.075,.22*cos(k*pi/2.5),.22*sin(k*pi/2.5),20) for k in range(5)],.12,c[1],bv=.015); return c[0]+' gear',.47,.47,.12
def apple(r): 
    c=r.choice([('red','#a81e1c'),('green','#7fa52a')]); lathe([(0,.05),(.12,0),(.3,.14),(.37,.36),(.3,.58),(.14,.65),(.03,.58),(0,.57)],mat(c[1],.2,kind='paint',scale=4)); tube([(0,0,.56),(.03,0,.75)],.02,WOOD('#4a2f18')); extr([[(0,0),(.12,.07),(.27,.02),(.13,-.06)]],.01,mat('#3f7a2f',.5),(.02,0,.7),bv=.002).rotation_euler=(0,-.3,.4); return c[0]+' apple',.37,.37,.78
def star(r): extr([[((.42 if i%2==0 else .18)*sin(i*pi/5),(.42 if i%2==0 else .18)*cos(i*pi/5)) for i in range(10)]],.12,GOLD(),bv=.04); text('SHERIFF',.085,BLACK(),(0,0,.13),h=.002); return 'sheriff badge',.42,.42,.14
def binoc(r):
    m=mat('#1c1b1a',.6,bump=.6,scale=40)
    for s in(-1,1): lathe([(.17,0),(.17,.05),(.15,.1),(.17,.5),(.25,.62),(.27,1),(.25,1.02),(.22,.95),(0,.95)],m,(s*.28,0,0)); tor(.262,.018,BRASS(),(s*.28,0,1)); lathe([(0,.97),(.22,.96)],mat('#24405a',.03),(s*.28,0,0)); tor(.17,.02,BRASS(),(s*.28,0,.06))
    box((.3,.14,.3),m,(0,0,.4)); cyl(.06,.5,BRASS(),(0,0,.18)); return 'binoculars',.56,.28,1.03
def radio(r):
    w=WOOD('#7a4522'); box((1.5,.6,1.0),w,(0,0,.5),bv=.12); box((.72,.02,.62),mat('#b99a62',.9,bump=1,scale=60),(-.28,-.3,.54),bv=.02)
    for i in range(5): box((.035,.03,.62),w,(-.52+i*.12,-.31,.54),bv=.005)
    cyl(.2,.03,mat('#f0d99a',.4,emit=.8),(.4,-.29,.66),(pi/2,0,0)); box((.012,.02,.17),mat('#a81f18',.4),(.43,-.33,.72),(0,.5,0),0); tor(.2,.02,BRASS(),(.4,-.31,.66),(pi/2,0,0))
    for x in(.25,.55): cyl(.08,.09,BLACK(),(x,-.29,.28),(pi/2,0,0))
    return 'old radio',.76,.34,1.02
def alarm(r):
    c=r.choice([('red','#b3241f'),('teal','#2a7f80'),('black','#1c1d22')]); m=mat(c[1],.2,.2,kind='paint'); cyl(.46,.3,m,(0,.15,.58),(pi/2,0,0),bv=.06); cyl(.39,.01,mat('#f5efdf',.5),(0,-.15,.58),(pi/2,0,0),bv=.002); tor(.41,.03,SILVER(),(0,-.15,.58),(pi/2,0,0)); K=BLACK()
    for i in range(12): a=i*pi/6; box((.03,.01,.07),K,(.32*sin(a),-.163,.58+.32*cos(a)),(0,a,0),0)
    box((.035,.01,.22),K,(.07,-.17,.65),(0,.75,0),0); box((.025,.01,.3),K,(-.08,-.172,.69),(0,-.6,0),0)
    for s in(-1,1): ball(.17,SILVER(),(s*.27,0,1.1),(1,1,.65),(0,s*.5,0)); tube([(s*.25,0,.2),(s*.36,0,0)],.04,SILVER())
    tor(.15,.02,SILVER(),(0,0,1.18),(pi/2,0,0),a0=0,a1=pi); return c[0]+' alarm clock',.48,.22,1.33
def mug(r):
    c=r.choice([('blue','#2c4f78'),('green','#41684a'),('red','#96322c')]); m=mat(c[1],.2,kind='ceramic'); lathe([(0,0),(.3,0),(.33,.04),(.33,.72),(.3,.74),(.28,.7),(.28,.1),(0,.08)],m); tor(.2,.045,m,(.37,0,.38),(pi/2,0,0))
    for i in range(5):
        a=i*1.3; q=mat(r.choice(['#e0a81c','#c02a22','#2f6fb0','#3c8a55']),.4); t=Matrix.Rotation(.22,3,Vector((cos(a+1.57),sin(a+1.57),0))); top=t@Vector((0,0,1.25+.1*(i%3))); cyl(.035,1.15,q,(.05*cos(a),.05*sin(a),.12),t.to_euler(),bv=.002,seg=6); lathe([(.035,0),(.008,.12),(0,.13)],mat('#e2c48e',.7),tuple(Vector((.05*cos(a),.05*sin(a),.12))+t@Vector((0,0,1.15))),t.to_euler(),seg=6)
    return c[0]+' mug of pencils',.42,.36,1.35
def raccoon(r):
    m=mat('#8a6236',.35,1,bump=.2); ball(.3,m,(0,0,.32),(1,.95,1.1)); ball(.25,m,(0,-.08,.78),(1.1,.95,.9)); ball(.12,m,(0,-.3,.72),(.9,1.1,.75)); ball(.035,BLACK(),(0,-.43,.75))
    for s in(-1,1): lathe([(.09,0),(.05,.13),(0,.17)],m,(s*.17,-.04,.94),(0,s*.3,0)); ball(.09,mat('#241a12',.5,.8),(s*.12,-.25,.83),(1.3,.6,.8)); ball(.028,GOLD(),(s*.11,-.315,.84)); ball(.11,m,(s*.17,-.2,.08),(1,1.4,.7)); 
    for i in range(6): tor(.1,.05 if i%2 else .065,m if i%2 else mat('#241a12',.5,.8),(.3+.05*i,.18,.12+i*.1),(0,.4,0))
    return 'bronze raccoon',.5,.4,1.12
def sailboat(r):
    lathe([(0,-.7),(.14,-.45),(.2,0),(.15,.4),(.12,.5),(0,.5)],WOOD('#7a3a1e'),(0,0,.32),(0,pi/2,0),(1,.95,1)); box((1.0,.26,.03),WOOD('#c79a63'),(-.1,0,.4),bv=.01); cyl(.025,1.3,WOOD('#c79a63'),(0,0,.4)); s=mat('#efe6d2',.85)
    v=[(.04,0,.6),(.04,0,1.62),(.62,.08,.6)]; P(mk(v,[(0,1,2)],0),s); P(mk([(-.05,0,.6),(-.05,0,1.45),(-.55,.06,.6)],[(0,1,2)],0),mat('#a8322c',.85)); box((.5,.3,.06),WOOD('#4a2a16'),(0,0,.03)); box((.06,.2,.12),WOOD('#4a2a16'),(0,0,.1)); return 'toy sailboat',.68,.25,1.7
def jar(r):
    c=['#c2312f','#2f6fb0','#3c8a55','#e0a81c','#e8e0d0']; lathe([(.36,0),(.38,.05),(.38,.75),(.3,.86),(.3,.92),(.27,.92),(.27,.85),(.35,.74),(.35,.07),(0,.05)],GLASS()); cyl(.32,.14,STEEL(),(0,0,.9))
    for i in range(34): a=r.random()*6.28; q=.25*math.sqrt(r.random()); cyl(.075,.03,mat(r.choice(c),.3),(q*cos(a),q*sin(a),.09+i*.016),(r.uniform(-.6,.6),r.uniform(-.6,.6),0),seg=14)
    return 'jar of buttons',.38,.38,1.04
BOOKC=['#6e2320','#23405c','#2f5240','#6b4a22','#3c2a4a','#8a6a2c','#4a1f2c','#22333a','#7a5a3a']
def book1(r,w=None,h=None,d=1.15):
    w=w or r.uniform(.16,.34); h=h or r.uniform(1.25,1.75); c=mat(r.choice(BOOKC),.55,bump=.3,scale=30); box((w,d,h),c,(0,0,h/2),bv=.025); box((w*.78,d-.06,h-.07),PAPER('#ddd0ae'),(0,.05,h/2+.03),bv=0); g=GOLD()
    for z in(.14,.2,h-.2,h-.14): box((w*1.01,.02,.018),g,(0,-d/2,z),bv=0)
    if w>.22: box((w*.6,.012,.3),g if r.random()<.5 else mat('#1b1512',.5),(0,-d/2-.002,h*.66),bv=.002)
    return '',w/2,d/2,h
def bookstack(r):
    z=0
    for i in range(r.randint(2,4)):
        w=r.uniform(.17,.28); L=r.uniform(1.35,1.65); W=r.uniform(.95,1.15); a=r.uniform(-.12,.12); c=mat(r.choice(BOOKC),.55,bump=.3,scale=30); box((L,W,w),c,(0,0,z+w/2),(0,0,a),.025); box((L-.06,W-.04,w*.74),PAPER('#ddd0ae'),(.045*cos(a),.045,z+w/2),(0,0,a),0)
        for x in(-.45,.45): box((.02,.02,w*1.02),GOLD(),(x*cos(a)+W/2*sin(a),-W/2*cos(a)+x*sin(a),z+w/2),(0,0,a),0)
        z+=w
    return '',.85,.62,z
def frame(r):
    m=r.choice([GOLD(),WOOD('#3a2014')]); w,h=r.choice([(.95,1.2),(1.2,.95)]); 
    for x,z,a,b in((0,.05,w,.1),(0,h-.05,w,.1),(-w/2+.05,h/2,.1,h),(w/2-.05,h/2,.1,h)): box((a,.09,b),m,(x,0,z),bv=.025)
    box((w-.12,.03,h-.12),mat(r.choice(['#5f7a86','#8a6f4a','#6a7a55']),.7,scale=1.6),(0,.02,h/2),bv=0); return '',w/2,.08,h
FLAT=[key,key,watch,magnifier,compass,button,button,coin,coin,domino,card,card,scissors,pin,gear,gear,star,horseshoe,anchor]
TOOLS=[wrench,hammer,screwdriver,screwdriver,brush]
SMALL=[dice,pawn,king,spool,spool,marble,marble,acorn,ring,thimble,whistle,matchbox,harmonica,baseball,padlock,bell,teacup,duck,shell,apple,toycar,glasses,raccoon,bulb]
BIG=[candle,hourglass,globe,teapot,camera,phone,lantern,bottle,bottle,quill,tin,tin,firetruck,binoc,radio,alarm,mug,sailboat,jar]
