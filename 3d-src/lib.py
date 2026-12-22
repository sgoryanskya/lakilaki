import bpy, bmesh, math, numpy as np, re, sys, os
from mathutils import Vector, Matrix, Euler
from svgelements import Path, Move
HERE=os.path.dirname(os.path.abspath(__file__))
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
PEACH,PEACH2,TERRA,INK,CREAM,BEIGE='#FFC5A4','#FFD9C4','#C97F58','#141212','#F9ECDF','#EBDAC7'
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
_m={}
def mat(name,color,rough=.28,coat=.5,metal=0,sss=.12,trans=0,sheen=0,emit=0,ior=1.47,bump=None,coat_rough=.06):
    if name in bpy.data.materials: return bpy.data.materials[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; i=b.inputs
    c=lin(color); i['Base Color'].default_value=c; i['Roughness'].default_value=rough; i['Metallic'].default_value=metal
    i['Coat Weight'].default_value=coat; i['Coat Roughness'].default_value=coat_rough; i['IOR'].default_value=ior
    i['Transmission Weight'].default_value=trans
    if sss and not metal and not trans:
        i['Subsurface Weight'].default_value=sss; i['Subsurface Radius'].default_value=(.3,.2,.14); i['Subsurface Scale'].default_value=.25
    if sheen: i['Sheen Weight'].default_value=sheen; i['Sheen Roughness'].default_value=.4; i['Sheen Tint'].default_value=c
    if emit: i['Emission Color'].default_value=c; i['Emission Strength'].default_value=emit
    if bump:
        sc,st=bump; n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=3
        tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],n.inputs['Vector'])
        bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=st; bp.inputs['Distance'].default_value=.02
        nt.links.new(n.outputs['Fac'],bp.inputs['Height']); nt.links.new(bp.outputs['Normal'],i['Normal'])
    if trans:  # let light through glass instead of casting an opaque shadow
        lp=nt.nodes.new('ShaderNodeLightPath'); tr=nt.nodes.new('ShaderNodeBsdfTransparent'); mx=nt.nodes.new('ShaderNodeMixShader'); ad=nt.nodes.new('ShaderNodeMath'); ad.operation='MAXIMUM'
        tr.inputs[0].default_value=tuple(1-(1-x)*.35 for x in c[:3])+(1,)
        nt.links.new(lp.outputs['Is Shadow Ray'],ad.inputs[0]); nt.links.new(lp.outputs['Is Diffuse Ray'],ad.inputs[1]); nt.links.new(ad.outputs[0],mx.inputs[0])
        nt.links.new(b.outputs[0],mx.inputs[1]); nt.links.new(tr.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],nt.nodes['Material Output'].inputs['Surface'])
    return m
def M(k):
    return {'peach':lambda:mat('peach',PEACH),'peach2':lambda:mat('peach2',PEACH2),'cream':lambda:mat('cream',CREAM,rough=.3,sss=.2),
     'terra':lambda:mat('terra',TERRA,rough=.25),'ink':lambda:mat('ink',INK,rough=.3,coat=.55,sss=0),
     'gold':lambda:mat('gold','#F6BE9C',rough=.16,metal=1,coat=0),'beige':lambda:mat('beige',BEIGE,rough=.4,sss=.15),
     'steel':lambda:mat('steel','#FFE6D6',rough=.17,metal=1,coat=0),
     'white':lambda:mat('white','#FBF1E7',rough=.32,sss=.25),
     'glass':lambda:mat('glass','#FFF3EA',rough=.02,coat=0,trans=1,sss=0,ior=1.45),
     'gloss':lambda:mat('gloss','#FFBE99',rough=.08,coat=1,sss=.2),
     'honey':lambda:mat('honey','#EFA066',rough=.07,coat=1,sss=.3),
     'cloth':lambda:mat('cloth',CREAM,rough=.9,coat=0,sss=.1,sheen=.6,bump=(60,.9)),
     'clothp':lambda:mat('clothp',PEACH,rough=.9,coat=0,sss=.1,sheen=.6,bump=(60,.9)),
     'wood':lambda:mat('wood','#E9BE93',rough=.5,coat=.15),
     'skin':lambda:mat('skin','#FFCBAE',rough=.33,coat=.35,sss=.3)}[k]()
def obj(name,me,material,smooth=True):
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
    if smooth:
        for p in me.polygons: p.use_smooth=True
    if material: me.materials.append(M(material) if isinstance(material,str) else material)
    return o
def mesh(name,v,f,material,smooth=True):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,x)) for x in v],[],f); me.update()
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    return obj(name,me,material,smooth)
def grid(name,P,material,cu=False,cv=False):
    nu,nv=P.shape[:2]; f=[]
    for a in range(nu if cu else nu-1):
        for b in range(nv if cv else nv-1):
            f.append((a*nv+b,((a+1)%nu)*nv+b,((a+1)%nu)*nv+(b+1)%nv,a*nv+(b+1)%nv))
    return mesh(name,P.reshape(-1,3),f,material)
def fillet(pts,n=8):
    """pts: (r,z[,radius]) -> rounded polyline"""
    out=[]
    for i,p in enumerate(pts):
        q=np.array(p[:2],float); r=p[2] if len(p)>2 else 0
        if r==0 or i in(0,len(pts)-1): out.append(q); continue
        a=np.array(pts[i-1][:2],float)-q; b=np.array(pts[i+1][:2],float)-q; la,lb=np.linalg.norm(a),np.linalg.norm(b); a/=la;b/=lb
        ang=math.acos(np.clip(a@b,-1,1)); d=min(r/math.tan(ang/2),la*.499,lb*.499)
        s,e=q+a*d,q+b*d
        for t in np.linspace(0,1,n+1): out.append((1-t)**2*s+2*t*(1-t)*q+t*t*e)
    return np.array(out)
def lathe(name,pts,material,seg=128,n=10):
    pr=fillet(pts,n); th=np.linspace(0,2*np.pi,seg,endpoint=False)
    P=np.zeros((seg,len(pr),3)); P[...,0]=np.cos(th)[:,None]*pr[:,0]; P[...,1]=np.sin(th)[:,None]*pr[:,0]; P[...,2]=pr[:,1]
    return grid(name,P,material,cu=True)
def resample(P,n):
    P=np.asarray(P,float); Q=np.vstack([P,P[:1]]); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]
    t=np.linspace(0,d[-1],n,endpoint=False); return np.c_[np.interp(t,d,Q[:,0]),np.interp(t,d,Q[:,1])]
def pillow(name,outline,h,material,rings=26,power=2.0,center=None,back=1.0,flat=0):
    """inflated star-shaped 2D outline in XY; height along +Z. flat: fraction of plateau"""
    O=resample(outline,160); c=np.array(center) if center is not None else O.mean(0)
    s=np.sin(np.linspace(0,np.pi/2,rings)); P=[]
    for sign in (1,-1):
        layer=[]
        for t in s:
            u=max(0,(t-flat)/(1-flat)); z=h*(1-u**power)**(1/power)*(1 if sign>0 else -back)
            layer.append(np.c_[c+(O-c)*t,np.full(len(O),z)])
        P.append(layer if sign>0 else layer[::-1])
    A=np.array(P[0]+P[1][1:]); A=np.transpose(A,(1,0,2)); return grid(name,A,material,cu=True)
_fl=None
def flower_paths():
    global _fl
    if _fl is None:
        f=HERE+'/fl.npy'
        if os.path.exists(f): _fl=list(np.load(f))
        else:
            d=re.search(r'd="([^"]*)"',open(HERE+'/fl.txt').read()).group(1); out=[]
            for sp in Path(d).as_subpaths():
                L=[]
                for sg in sp:
                    n=type(sg).__name__
                    if n in('Move','Close'): continue
                    for t in np.linspace(0,1,10,endpoint=False):
                        q=sg.point(t); L.append((q.x,q.y))
                out.append(resample(L,200))
            A=np.vstack(out); c=(A.max(0)+A.min(0))/2; k=(A.max(0)-A.min(0)).max()/2
            _fl=[(o-c)/k for o in out]; np.save(f,np.array(_fl))
    return _fl
def flower(size,material,h=.2,cup=.0,name='flower'):
    e=empty(name)
    for k,o in enumerate(flower_paths()):
        c=o.mean(0); p=pillow(f'{name}{k}',o*size,h*size,material,back=.7); p.parent=e
        if cup:
            ax=Vector((-c[1],c[0],0)).normalized(); p.matrix_local=Matrix.Rotation(-cup,4,ax)
    return e
def empty(name='e'):
    e=bpy.data.objects.new(name,None); bpy.context.scene.collection.objects.link(e); return e
def put(o,loc=(0,0,0),rot=(0,0,0),s=1,parent=None):
    o.location=loc; o.rotation_euler=[math.radians(a) for a in rot]; o.scale=(s,s,s) if not hasattr(s,'__len__') else s
    if parent: o.parent=parent
    return o
def tube(name,pts,rad,material,cyc=False,res=12,n=64):
    """catmull-rom tube with per point radius"""
    P=np.array(pts,float); R=np.array(rad if hasattr(rad,'__len__') else [rad]*len(P),float)
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=1; cu.bevel_resolution=8; cu.use_fill_caps=True
    N=len(P); out=[]; rr=[]
    segs=N if cyc else N-1
    for i in range(segs):
        g=lambda k:(P[k%N],R[k%N]) if cyc else (P[min(max(k,0),N-1)],R[min(max(k,0),N-1)])
        (a,ra),(b,rb),(c,rc),(d,rd)=g(i-1),g(i),g(i+1),g(i+2)
        for t in np.linspace(0,1,res,endpoint=False):
            f=lambda a,b,c,d:.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)
            out.append(f(a,b,c,d)); rr.append(max(1e-4,f(ra,rb,rc,rd)))
    if not cyc: out.append(P[-1]); rr.append(R[-1])
    if not cyc: # round caps
        def cap(p,q,r):
            v=(p-q)/max(1e-9,np.linalg.norm(p-q)); return [(p+v*r*math.sin(a),max(1e-4,r*math.cos(a))) for a in np.linspace(0,np.pi/2,8)[1:]]
        s=cap(out[0],out[1],rr[0]); e=cap(out[-1],out[-2],rr[-1])
        out=[x for x,_ in s[::-1]]+out+[x for x,_ in e]; rr=[x for _,x in s[::-1]]+rr+[x for _,x in e]
    sp=cu.splines.new('POLY'); sp.points.add(len(out)-1); sp.use_cyclic_u=cyc; sp.use_smooth=True
    for q,p,r in zip(sp.points,out,rr): q.co=(*p,1); q.radius=r
    o=bpy.data.objects.new(name,cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(M(material) if isinstance(material,str) else material); return o
def ellipsoid(name,s,material,wob=0,seed=0):
    th=np.linspace(0,2*np.pi,96,endpoint=False); ph=np.linspace(-np.pi/2,np.pi/2,49); T,F=np.meshgrid(th,ph,indexing='ij')
    k=1+wob*(np.sin(2*T+seed)+.6*np.sin(3*T+seed*2.1))*np.cos(F)
    return grid(name,np.stack([s[0]*np.cos(T)*np.cos(F)*k,s[1]*np.sin(T)*np.cos(F)*k,s[2]*np.sin(F)],-1),material,cu=True)
def drop(name,s,material,point=1.6):
    # teardrop pointing +Z
    t=np.linspace(0,np.pi,60); r=np.sin(t)*np.sin(t/2)**point; z=np.cos(t)
    pr=[(max(1e-5,a)*s,b*s) for a,b in zip(r,z)]
    return lathe(name,pr,material,seg=64)
def star_outline(r1,r2,n=5,round_=.35):
    pts=[]
    for i in range(2*n):
        a=math.pi/2+i*math.pi/n; r=r1 if i%2==0 else r2; pts.append((r*math.cos(a),r*math.sin(a)))
    return round_poly(pts,[r1*.16 if i%2==0 else r1*.10 for i in range(2*n)])
def round_poly(pts,rad,n=10):
    N=len(pts); out=[]; rad=rad if hasattr(rad,'__len__') else [rad]*N
    for i in range(N):
        q=np.array(pts[i],float); a=np.array(pts[i-1],float)-q; b=np.array(pts[(i+1)%N],float)-q; la,lb=np.linalg.norm(a),np.linalg.norm(b)
        d=min(rad[i]*1.6,la*.49,lb*.49); s,e=q+a/la*d,q+b/lb*d
        for t in np.linspace(0,1,n): out.append((1-t)**2*s+2*t*(1-t)*q+t*t*e)
    return np.array(out)
def heart_outline(s):
    t=np.linspace(0,2*np.pi,200,endpoint=False); return np.c_[16*np.sin(t)**3,13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t)]*s/16
def area(loc,size,power,color='#FFFFFF',target=(0,0,0)):
    l=bpy.data.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size,l.size_y=size; l.energy=power; l.color=lin(color)[:3]
    o=bpy.data.objects.new('a',l); bpy.context.scene.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; return o
def world(color='#FFF4EA',s=.55):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']
    # vertical gradient dome for readable reflections
    tc=nt.nodes.new('ShaderNodeTexCoord'); sep=nt.nodes.new('ShaderNodeSeparateXYZ'); r=nt.nodes.new('ShaderNodeValToRGB'); mp=nt.nodes.new('ShaderNodeMapRange')
    mp.inputs['From Min'].default_value=-1; nt.links.new(tc.outputs['Generated'],sep.inputs[0]); nt.links.new(sep.outputs['Z'],mp.inputs['Value']); nt.links.new(mp.outputs[0],r.inputs[0])
    e=r.color_ramp.elements; e[0].position=.2; e[0].color=lin('#F6D3BE'); e[1].position=.75; e[1].color=lin(color); nt.links.new(r.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=s
def studio():
    world(); area((-4.5,-4,5.5),(3.2,3.2),420); area((5,-2.5,2.5),(1.2,4),150,'#FFE9DA'); area((1.5,5,4.5),(4,1.5),330,'#FFF2E8'); area((0,-6,-2.5),(5,1.2),40,'#FFC9AB')
def camera(elev=16,azim=0,lens=95,dist=16,target=(0,0,0)):
    c=bpy.data.cameras.new('c'); c.lens=lens; o=bpy.data.objects.new('c',c); bpy.context.scene.collection.objects.link(o)
    e,a=math.radians(elev),math.radians(azim); t=Vector(target)
    o.location=t+Vector((math.sin(a)*math.cos(e)*dist,-math.cos(a)*math.cos(e)*dist,math.sin(e)*dist)); o.rotation_euler=(t-o.location).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o; return o
def fit(cam,margin=1.06):
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); co=[]
    for o in bpy.context.scene.objects:
        if o.type in('MESH','CURVE','META') and not o.hide_render:
            ev=o.evaluated_get(dg)
            try: me=ev.to_mesh()
            except RuntimeError: continue
            if me is None: continue
            co+= [ev.matrix_world@v.co for v in list(me.vertices)[::4]]; ev.to_mesh_clear()
    bpy.context.scene.render.resolution_x=bpy.context.scene.render.resolution_y=1000
    # iterate: centre on the projected bbox, then set the lens
    from bpy_extras.object_utils import world_to_camera_view as w2c
    sc=bpy.context.scene
    for _ in range(4):
        bpy.context.view_layer.update(); P=np.array([w2c(sc,cam,c)[:2] for c in co]); lo,hi=P.min(0),P.max(0); mid=(lo+hi)/2; span=(hi-lo).max()
        cam.data.shift_x+=mid[0]-.5; cam.data.shift_y+=mid[1]-.5; k=1/(span*margin); cam.data.lens*=k; cam.data.shift_x*=k; cam.data.shift_y*=k
def render(path,res,samples,transparent=True,ry=None,exposure=.08):
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=samples; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.015
    s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.max_bounces=10; s.cycles.transmission_bounces=10; s.cycles.caustics_refractive=False; s.cycles.caustics_reflective=False
    s.render.film_transparent=transparent; s.cycles.film_transparent_glass=True; s.render.resolution_x=res; s.render.resolution_y=ry or res
    s.view_settings.view_transform='Khronos PBR Neutral'; s.view_settings.exposure=exposure
    s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA' if transparent else 'RGB'; s.render.filepath=path; bpy.ops.render.render(write_still=True)
