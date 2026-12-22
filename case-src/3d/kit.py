import sys,os
D=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(D+'/../..')+'/'; sys.path.insert(0,ROOT+'3d-src')
from lib import *
import lib
HERE_=D; A=D+'/art/'
def pm(name,color,rough=.5,coat=0,metal=0,sss=0,bump=None,bump2=None,sheen=0,decals=(),axis='XZ',emit=0,spec=.5,var=0,front=True):
    """материал; decals: (файл, cx, cy, ширина[, поворот]) в координатах объекта, axis: плоскость печати"""
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links.new; b=N['Principled BSDF']; i=b.inputs; c=lin(color)
    i['Base Color'].default_value=c; i['Roughness'].default_value=rough; i['Coat Weight'].default_value=coat; i['Coat Roughness'].default_value=.08; i['Metallic'].default_value=metal; i['Specular IOR Level'].default_value=spec
    if sss: i['Subsurface Weight'].default_value=sss; i['Subsurface Radius'].default_value=(.3,.2,.14); i['Subsurface Scale'].default_value=.12
    if sheen: i['Sheen Weight'].default_value=sheen; i['Sheen Roughness'].default_value=.4; i['Sheen Tint'].default_value=c
    tc=N.new('ShaderNodeTexCoord'); out=None
    rgb=N.new('ShaderNodeRGB'); rgb.outputs[0].default_value=c; col=rgb.outputs[0]
    if var:
        n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.55; n.inputs['Detail'].default_value=6; L(tc.outputs['Object'],n.inputs['Vector'])
        h=N.new('ShaderNodeHueSaturation'); mr=N.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=1-var; mr.inputs['To Max'].default_value=1+var; L(n.outputs[0],mr.inputs[0]); L(mr.outputs[0],h.inputs['Value']); L(col,h.inputs['Color']); col=h.outputs[0]
    sep=N.new('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sep.inputs[0])
    for d in decals:
        f,cx,cy,w=d[:4]; im=bpy.data.images.load(f if '/' in f else A+f+'.png',check_existing=True); asp=im.size[1]/im.size[0]
        cb=N.new('ShaderNodeCombineXYZ'); L(sep.outputs[axis[0]],cb.inputs[0]); L(sep.outputs[axis[1]],cb.inputs[1])
        mp=N.new('ShaderNodeMapping'); mp.vector_type='TEXTURE'; mp.inputs['Location'].default_value=(cx,cy,0); mp.inputs['Rotation'].default_value=(0,0,math.radians(d[4]) if len(d)>4 else 0); mp.inputs['Scale'].default_value=(w,w*asp,1); L(cb.outputs[0],mp.inputs[0])
        ad=N.new('ShaderNodeVectorMath'); ad.inputs[1].default_value=(.5,.5,0); L(mp.outputs[0],ad.inputs[0])
        t=N.new('ShaderNodeTexImage'); t.image=im; t.extension='CLIP'; t.interpolation='Cubic'; L(ad.outputs[0],t.inputs[0]); al=t.outputs['Alpha']
        if front:
            g=N.new('ShaderNodeMath'); g.operation='LESS_THAN' if axis=='XZ' else 'GREATER_THAN'; g.inputs[1].default_value=0; geo=N.new('ShaderNodeSeparateXYZ'); L(tc.outputs['Normal'],geo.inputs[0]); L(geo.outputs['Y' if axis=='XZ' else 'Z'],g.inputs[0])
            mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; L(al,mu.inputs[0]); L(g.outputs[0],mu.inputs[1]); al=mu.outputs[0]
        mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L(al,mx.inputs['Factor']); s=[x for x in mx.inputs if x.type=='RGBA']; L(col,s[0]); L(t.outputs[0],s[1]); col=[x for x in mx.outputs if x.type=='RGBA'][0]
    L(col,i['Base Color'])
    if emit: L(col,i['Emission Color']); i['Emission Strength'].default_value=emit
    prev=None
    for q in (bump,bump2):
        if not q: continue
        n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=q[0]; n.inputs['Detail'].default_value=q[3] if len(q)>3 else 4; L(tc.outputs['Object'],n.inputs['Vector']); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=q[1]; bp.inputs['Distance'].default_value=q[2]; L(n.outputs[0],bp.inputs['Height'])
        if prev: L(prev.outputs[0],bp.inputs['Normal'])
        prev=bp
    if prev: L(prev.outputs[0],i['Normal'])
    return m
def plaster(c,name='pl',k=1,var=.05): return pm(name,c,rough=.92,spec=.2,bump=(1.4,.35*k,.12,5),bump2=(16,.22*k,.03,6),var=var)
def bev(o,w=.02,seg=4):
    m=o.modifiers.new('b','BEVEL'); m.width=w; m.segments=seg; m.limit_method='ANGLE'; m.angle_limit=math.radians(30); return o
def slab(name,poly,h,material,b=.02,z=0):  # контур XY -> плита высотой h
    poly=np.asarray(poly,float); n=len(poly); v=[(*p,z) for p in poly]+[(*p,z+h) for p in poly]
    f=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    o=mesh(name,v,f,material,smooth=False); 
    if b: bev(o,b)
    for p in o.data.polygons: p.use_smooth=True
    o.modifiers.new('w','WEIGHTED_NORMAL').keep_sharp=True; return o
def rrect(w,h,r,n=10): return round_poly([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],r/1.6*1.0,n) if r else np.array([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)])
def arch(w,h,n=40):
    a=np.linspace(0,np.pi,n); r=w/2; return np.vstack([[(-r,0),(r,0)],np.c_[r*np.cos(a),h-r+r*np.sin(a)]])
def plane(sx,sy,material,loc=(0,0,0),rot=(0,0,0)):
    return put(mesh('pl',[(-sx/2,-sy/2,0),(sx/2,-sy/2,0),(sx/2,sy/2,0),(-sx/2,sy/2,0)],[(0,1,2,3)],material,smooth=False),loc,rot)
def vec(svgpaths,width,material,depth=.05,b=.008,name='v'):  # векторный знак -> объём, центр в 0, плоскость XY
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=depth/2; cu.bevel_depth=b; cu.bevel_resolution=3; S=[]
    for d in svgpaths:
        for sp in Path(d).as_subpaths():
            L=[]
            for sg in sp:
                t=type(sg).__name__
                if t=='Move': continue
                k=2 if t in('Line','Close') else 12
                for u in np.linspace(0,1,k,endpoint=False): q=sg.point(u); L.append((q.x,q.y))
            Q=[L[0]]; [Q.append(p) for p in L[1:] if math.dist(p,Q[-1])>1e-3]
            if math.dist(Q[0],Q[-1])<1e-3: Q.pop()
            S.append(np.array(Q))
    from shapely.geometry import Polygon; from shapely.ops import unary_union
    PG=[Polygon(q).buffer(0) for q in S]; PG.sort(key=lambda p:-p.area); g=PG[0]
    for p in PG[1:]: g=g.difference(p) if g.buffer(.01).contains(p) else unary_union([g,p])
    g=g.buffer(.12).buffer(-.12).simplify(.012); gs=getattr(g,'geoms',[g]); S=[np.array(r.coords)[:-1] for p in gs for r in [p.exterior,*p.interiors]]
    al=np.vstack(S); lo,hi=al.min(0),al.max(0); k=width/(hi-lo)[0]; c=(lo+hi)/2
    for q in S:
        q=(q-c)*k*[1,-1]; s=cu.splines.new('POLY'); s.points.add(len(q)-1); s.use_cyclic_u=True
        for p,x in zip(s.points,q): p.co=(*x,0,1)
    cu.materials.append(material); o=bpy.data.objects.new(name,cu); bpy.context.scene.collection.objects.link(o); return o
LOGO=re.findall(r' d="([^"]+)"',open(ROOT+'site-src/logo.svg').read())
import json; FLP=[q['d'] for q in json.load(open(ROOT+'site-src/petals.json'))]
def sun(az,el,power=4.5,color='#FFF5EC',ang=.9):
    l=bpy.data.lights.new('sun','SUN'); l.energy=power; l.angle=math.radians(ang); l.color=lin(color)[:3]; o=bpy.data.objects.new('sun',l); bpy.context.scene.collection.objects.link(o)
    a,e=math.radians(az),math.radians(el); v=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e))); o.rotation_euler=v.to_track_quat('Z','Y').to_euler(); return v
def sky(color='#F1F0F6',s=.7):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=lin(color); b.inputs[1].default_value=s
def hide(o): o.visible_camera=False; o.visible_diffuse=False; o.visible_glossy=False; return o
def palm(base,normal,size=6,n=17,spread=.34,curl=.12,seed=1,up=(0,0,1),ang=0):  # ветка-тень вне кадра
    rg=np.random.default_rng(seed); nrm=Vector(normal).normalized(); u=Vector(up); r=u.cross(nrm).normalized(); u=nrm.cross(r); R=Matrix.Rotation(math.radians(ang),3,nrm); r=R@r; u=R@u; V=[];F=[]
    P=lambda x,y:Vector(base)+r*x+u*y
    for k in range(n):
        t=k/(n-1); y=t*size*.72; x0=curl*size*t*t
        for sg in(-1,1):
            a=math.radians(62-34*t+rg.normal(0,3)); ln=size*spread*(.62+1.1*t*(1-t)*1.8)*(1-.35*t)*rg.uniform(.92,1.06); w=size*.022
            dx,dy=sg*math.sin(a),math.cos(a); nx,ny=-dy,dx; i=len(V)
            for q,ww in((0,.2),(.25,.9),(.55,1),(.8,.6),(1,0)):
                V+= [P(x0+dx*ln*q+nx*w*ww,y+dy*ln*q+ny*w*ww-.10*size*spread*q*q*.6),P(x0+dx*ln*q-nx*w*ww,y+dy*ln*q-ny*w*ww-.10*size*spread*q*q*.6)]
            F+=[(i+2*j,i+2*j+1,i+2*j+3,i+2*j+2) for j in range(4)]
    o=mesh('palm',V,F,pm('leaf','#8a7a60'),smooth=False); return hide(o)
def cam(loc,target,lens=70,fs=None,focus=None):
    c=bpy.data.cameras.new('c'); c.lens=lens; o=bpy.data.objects.new('c',c); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o
    if fs: c.dof.use_dof=True; c.dof.aperture_fstop=fs; c.dof.focus_distance=(Vector(focus or target)-Vector(loc)).length
    return o
def go(name,w,h,q,ex=0):
    k=float(os.environ.get('K','1')); s=bpy.context.scene; s.render.resolution_percentage=100; bpy.context.view_layer.update(); render(D+f'/out/{name}.png',round(w*k),max(8,round(q*float(os.environ.get('Q','1')))),False,round(h*k),ex)
