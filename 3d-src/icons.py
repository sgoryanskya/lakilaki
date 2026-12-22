import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
def polish():
    r=empty('root')
    b=lathe('glass',[(0,0),(.86,0,.2),(.92,1.12,.34),(.36,1.36,.12),(.33,1.5),(0,1.5)],'glass'); b.parent=r
    l=lathe('liq',[(0,.09),(.76,.09,.16),(.81,1.06,.28),(.28,1.27,.08),(0,1.27)],'gloss'); l.parent=r
    c=lathe('collar',[(0,1.42),(.4,1.42,.05),(.4,1.6,.05),(0,1.6)],'gold'); c.parent=r
    k=lathe('cap',[(0,1.58),(.37,1.58,.05),(.3,3.0,.13),(0,3.02)],'ink'); k.parent=r
    f=flower(.5,'cream',h=.26); put(f,(0,-.93,.62),(90,8,0),parent=r)
    put(r,(0,0,0),(0,13,0))
    put(drop('d',.27,'gloss'),(1.38,-.3,.42),(0,10,0)); put(flower(.3,'terra',h=.26),(-1.25,-.2,2.35),(75,-15,-10))
    return dict(elev=10)
def slipper(col,strap,fl):
    r=empty('sl'); t=np.linspace(0,2*np.pi,200,endpoint=False)
    y=np.sin(t)*1.55; w=.56+.09*np.sin(y*1.15+.2); x=np.sign(np.cos(t))*np.abs(np.cos(t))**.75*w+.07*np.sin(y*1.3)
    O=np.c_[x,y]
    s=pillow('sole',O,.17,strap,power=5,rings=30,flat=.55); s.parent=r
    p=pillow('bed',O*[.87,.94],.1,col,power=3,flat=.5); put(p,(0,0,.15),parent=r)
    U=np.linspace(0,np.pi,72); V=np.linspace(0,1,44); P=np.zeros((72,44,3))
    for j,v in enumerate(V):
        yy=.12+v*.86; ww=.43; hh=.54-.18*v
        P[:,j,0]=ww*np.sign(np.cos(U))*np.abs(np.cos(U))**.75+.07*np.sin(yy*1.3); P[:,j,1]=yy-.16*np.cos(U)**2*(1-2*v)*.6; P[:,j,2]=.06+hh*np.sin(U)**.8
    st=grid('strap',P,strap)
    st.parent=r
    m=st.modifiers.new('s','SOLIDIFY'); m.thickness=.16; m.offset=1
    m=st.modifiers.new('b','BEVEL'); m.width=.07; m.segments=6; m.limit_method='ANGLE'; m.angle_limit=math.radians(50)
    f=flower(.40,fl,h=.28); put(f,(.05,.52,.80),(-11,0,0),parent=r); return r
def foot():
    put(slipper('cloth','peach','cream'),(-.70,-.1,0),(0,0,192)); put(slipper('cloth','peach','terra'),(.78,.35,0),(0,0,163))
    return dict(elev=40,azim=-14)
def cream_swirl(R,H,mat_,turns=2.6,amp=.11):
    a=np.linspace(0,2*np.pi,220,endpoint=False); q=np.linspace(0,1,150); A,Q=np.meshgrid(a,q,indexing='ij')
    ph=(Q*turns*2*np.pi+A); rid=np.abs(np.sin(ph/2))**.7
    Z=H*(1-Q)**1.25+amp*(rid-.5)*np.minimum(1,(1-Q)*6)*np.minimum(1,Q*5)
    lean=(1-Q)**3*.22; rr=R*Q*(1+.0*rid)
    return grid('swirl',np.stack([rr*np.cos(A)+lean,rr*np.sin(A),Z],-1),mat_,cu=True)
def jar():
    r=empty('r')
    j=lathe('jar',[(0,0),(1.08,0,.22),(1.12,.95,.2),(1.0,1.0,.06),(.98,1.12),(.88,1.12,.04),(.86,.8),(0,.8)],'glass'); j.parent=r
    i=lathe('in',[(0,.1),(.9,.1,.2),(.94,.86,.1),(0,.86)],'gloss'); i.parent=r
    n=lathe('neck',[(.84,.9),(1.0,.9,.05),(1.0,1.16,.05),(.86,1.16,.04),(.86,1.0)],'white'); n.parent=r
    s=cream_swirl(.88,.72,'white'); put(s,(0,0,1.08),parent=r)
    f=flower(.42,'cream',h=.26); put(f,(0,-1.13,.5),(90,0,0),parent=r)
    lid=empty('lid'); l=lathe('l',[(0,0),(1.12,0,.1),(1.12,.42,.14),(0,.42)],'ink'); l.parent=lid
    fl=flower(.55,'peach',h=.2); put(fl,(0,0,.44),parent=lid); put(lid,(1.35,-.55,.98),(78,0,38))
    return dict(elev=17)
def halfsc(sign):
    r=empty('h')
    b=np.array([(-.17,-.25),(.17,-.25),(.21,.2),(.17,1.0),(.03,2.05),(-.03,2.1),(-.12,1.4),(-.17,.4)])
    b[:,0]*=sign; p=pillow('blade',round_poly(b,.12),.10,'steel',power=1.5,flat=0,center=(0,.6)); put(p,(0,0,sign*.065),parent=r)
    t=tube('sh',[(0,-.1,sign*.05),(.05*sign,-.55,sign*.04),(.2*sign,-.95,0)],[.15,.12,.12],'peach'); t.parent=r
    a=np.linspace(0,2*np.pi,24,endpoint=False); ring=[(.36*sign+.42*math.cos(q),-1.42+.54*math.sin(q),0) for q in a]
    k=tube('ring',ring,.135,'peach',cyc=True,res=6); k.parent=r; return r
def scissors():
    g=empty('g'); a=halfsc(1); b=halfsc(-1); put(a,rot=(0,0,21),parent=g); put(b,rot=(0,0,-21),parent=g)
    f=flower(.27,'cream',h=.34); put(f,(0,0,.18),parent=g)
    put(g,(-.1,-.12,0),(90,-22,0))
    # comb behind
    c=empty('c'); sp=pillow('sp',round_poly([(-1.5,-.2),(1.5,-.2),(1.5,.2),(-1.5,.2)],.16),.1,'ink',power=4,flat=.6); sp.parent=c
    for i in range(23):
        x=-1.38+i*.1255; t=tube(f't{i}',[(x,-.1,0),(x,-.5,0),(x,-.86+.04*math.cos(i*.28),0)],[.048,.043,.03],'ink',res=4); t.parent=c
    put(c,(.55,.55,-.1),(90,52,0))
    return dict(elev=8,azim=-14)
def bowl():
    r=empty('r')
    b=lathe('b',[(0,0),(.55,0,.06),(.5,.16,.08),(1.0,.5,.4),(1.28,1.25,.0),(1.33,1.3,.04),(1.3,1.34,.04),(1.2,1.3,.03),(.95,.62,.4),(0,.45)],'cream'); b.parent=r
    a=np.linspace(0,2*np.pi,200,endpoint=False); q=np.linspace(0,1,90); A,Q=np.meshgrid(a,q,indexing='ij')
    Z=1.1+.085*np.sin(Q*11-A*1)*np.minimum(1,(1-Q)*3)*np.minimum(1,Q*3)+.05*(1-Q)
    s=grid('dye',np.stack([1.165*Q*np.cos(A),1.165*Q*np.sin(A),Z],-1),mat('dye','#C4602E',rough=.12,coat=1),cu=True); s.parent=r
    # drip over the lip
    d=mat('dye','#C4602E'); dr=tube('dr',[(-.42,-1.08,1.22),(-.45,-1.22,1.36),(-.47,-1.30,1.2),(-.44,-1.17,.92),(-.42,-1.08,.74)],[.1,.12,.12,.10,.15],d); dr.parent=r
    d2=tube('dr2',[(-.12,-1.12,1.24),(-.13,-1.27,1.36),(-.13,-1.35,1.24),(-.12,-1.26,1.08)],[.08,.09,.09,.12],d); d2.parent=r
    br=empty('br')
    h=pillow('h',round_poly([(-.1,0),(.1,0),(.15,1.2),(.12,2.3),(-.12,2.3),(-.15,1.2)],.1),.07,'ink',power=3,flat=.3,center=(0,1.15)); put(h,(0,0,.0),(90,0,0),parent=br)
    fe=pillow('fe',round_poly([(-.36,-.32),(.36,-.32),(.3,.12),(-.3,.12)],.06),.12,'gold',power=5,flat=.6); put(fe,(0,0,0),(90,0,0),parent=br)
    bs=pillow('bs',round_poly([(-.34,-.95),(.34,-.95),(.34,-.25),(-.34,-.25)],.06),.1,'ink',power=4,flat=.5); put(bs,(0,0,0),(90,0,0),parent=br)
    ti=pillow('ti',round_poly([(-.4,-1.05),(.4,-1.05),(.38,-.62),(-.38,-.62)],.12),.16,d,power=3,flat=.3); put(ti,(0,0,0),(90,0,0),parent=br)
    put(br,(.62,.05,1.88),(8,38,8))
    f=flower(.42,'peach',h=.26); put(f,(.42,-1.12,.62),(68,0,20),parent=r)
    return dict(elev=26)
def lash():
    a=np.linspace(0,2*np.pi,160,endpoint=False); X=1.55; ZU,ZL=1.0,.46; Y=.8
    th=np.linspace(0,2*np.pi,140,endpoint=False); ph=np.linspace(-np.pi/2,np.pi/2,80); T,F=np.meshgrid(th,ph,indexing='ij')
    sz=np.sin(F); Z=np.where(sz>0,ZU*sz,ZL*sz)+0; c=np.cos(F)
    x=X*np.cos(T)*c; grid('lid',np.stack([x,Y*np.sin(T)*c,Z+.05*(x/X)**2],-1),'skin',cu=True)
    def pt(x,f):  # f: signed height fraction -1..1 on the front surface
        w=math.sqrt(max(0,1-(x/X)**2)); z=f*(ZU if f>0 else ZL)*w; y=-Y*math.sqrt(max(0,1-(x/X)**2-f*f*w*w)); return np.array([x,y,z+.05*(x/X)**2])
    xs=np.linspace(-1.5,1.5,60); tube('line',[pt(x,-.62) for x in xs],[.03+.05*math.sin(i/59*math.pi)**.6 for i in range(60)],'ink',res=2)
    for i,u in enumerate(np.linspace(-1,1,13)):
        p=pt(1.42*math.sin(u*1.35),-.66); ln=.60+.22*math.cos(u*1.3-.5); side=u*.95+.08
        d=np.array([math.sin(side),-.62,-.55*math.cos(side)]); d/=np.linalg.norm(d)
        q=[p,p+d*ln*.45+np.array([0,0,-.10]),p+d*ln*.88+np.array([0,-.02,-.04]),p+d*ln*1.12+np.array([.08*u,-.02,.20*abs(u)-.02])]
        tube(f'l{i}',q,[.07,.06,.04,.006],'ink')
    tube('cr',[pt(x,.42) for x in np.linspace(-1.18,1.18,24)],[.008+.02*math.sin(i/23*math.pi) for i in range(24)],'terra',res=3)
    rng=np.random.default_rng(4); B=np.array([(-1.4,-.35,1.36),(-.75,-.5,1.60),(0,-.55,1.72),(.75,-.5,1.70),(1.55,-.3,1.34)]); tt=np.linspace(0,1,200)
    C=np.stack([np.interp(tt,np.linspace(0,1,5),B[:,k]) for k in range(3)],1); k=np.ones(41)/41; C=np.stack([np.convolve(np.pad(C[:,j],20,mode='reflect',reflect_type='odd'),k,'valid') for j in range(3)],1)
    at=lambda t:np.array([np.interp(t,tt,C[:,j]) for j in range(3)])
    for i in range(46):
        t=i/45*.86; w=.17*(1-t**2.2); o=(i%3-1)*w*.75; L=.17+.03*rng.random()
        up=.16*(1-t)*(1 if o<=0 else .5)
        P=[at(t)+[0,rng.random()*.06-.03,o],at(t+L*.4)+[0,-.04,o*.7+up*.5],at(min(1,t+L))+[0,-.02,o*.2+up*.6]]
        tube(f'b{i}',P,[.035,.06,.006],mat('brow','#6B4330',rough=.35,coat=.5),res=8)
    put(flower(.42,'cream',h=.28),(1.42,-.72,.78),(82,0,22))
    return dict(elev=5,azim=-8)
def stones():
    z=0
    for i,(s,m,dx) in enumerate([((1.35,1.05,.36),'ink',0),((1.08,.9,.32),'terra',.1),((.82,.7,.28),'peach',-.06),((.55,.48,.22),'cream',.05)]):
        z+=s[2]*.96; put(ellipsoid(f's{i}',s,m,wob=.02,seed=i*1.7),(dx,0,z),(2*(-1)**i,3*(-1)**i,20*i)); z+=s[2]*.96
    put(flower(.62,'peach',h=.26,cup=.12),(.05,-.12,z+.42),(66,8,0))
    put(flower(.36,'cream',h=.26,cup=.2),(1.25,-.75,.22),(30,18,0)); put(drop('d',.2,'honey'),(-1.35,-.6,.2))
    return dict(elev=14)
def towel(R,L,m):
    t=np.linspace(0,1,260); turns=3.6; a=t*turns*2*np.pi; rr=.08+(R-.08)*t
    x=np.linspace(-L/2,L/2,70); P=np.zeros((260,70,3)); e=.03*np.sin(np.linspace(0,9,260))
    P[...,0]=x[None,:]+e[:,None]*np.sign(x)[None,:]; P[...,1]=(rr*np.cos(a))[:,None]; P[...,2]=(rr*np.sin(a))[:,None]
    o=grid('towel',P,m); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=R/turns*.72; q=o.modifiers.new('b','BEVEL'); q.width=.05; q.segments=5; q.limit_method='ANGLE'; q.angle_limit=math.radians(50)
    return o
def candle():
    r=empty('r')
    g=lathe('g',[(0,0),(.82,0,.14),(.86,1.55,.03),(.8,1.57,.03),(.77,.2,.1),(0,.16)],'glass'); g.parent=r
    w=lathe('w',[(0,.17),(.755,.17,.1),(.785,1.1,.06),(.3,1.12,.1),(0,1.07)],'gloss'); w.parent=r
    k=tube('wick',[(0,0,1.0),(.0,0,1.25),(.03,0,1.36)],[.03,.03,.025],'ink'); k.parent=r
    fl=drop('fl',.36,mat('flame','#FF9E55',rough=.5,coat=0,sss=0,emit=.75)); put(fl,(.03,0,1.62),s=(.8,.8,1.25),parent=r)
    fi=drop('fi',.18,mat('flame2','#FFDDB0',rough=.5,coat=0,sss=0,emit=.7)); put(fi,(.03,-.22,1.52),s=(.8,.5,1.2),parent=r)
    f=flower(.42,'cream',h=.26); put(f,(-.08,-.87,.66),(90,0,-3),parent=r); put(r,(-.75,.15,0))
    put(towel(.5,1.5,'cloth'),(.85,-.12,.5),(0,0,62)); put(towel(.42,1.35,'clothp'),(.98,.2,1.34),(0,0,58))
    put(flower(.36,'terra',h=.26,cup=.25),(1.5,-.95,.22),(35,15,0))
    return dict(elev=16)
def wax():
    s=empty('s')
    st=pillow('st',round_poly([(-.36,-1.6),(.36,-1.6),(.33,1.6),(-.33,1.6)],.36),.1,'wood',power=4,flat=.5); put(st,rot=(90,0,0),parent=s); put(s,(.55,0,1.0),(0,32,0))
    mb=bpy.data.metaballs.new('h'); mb.resolution=.035; mb.render_resolution=.035; mb.threshold=.35; o=bpy.data.objects.new('h',mb); bpy.context.scene.collection.objects.link(o); mb.materials.append(M('honey'))
    def el(x,y,z,r):
        e=mb.elements.new(); e.co=(x,y,z); e.radius=r
    ax=np.array([math.sin(math.radians(32)),0,math.cos(math.radians(32))]); base=np.array([.55,0,1.0])
    for t in np.linspace(-1.6,-.35,12): p=base+ax*t; el(p[0],-.03,p[2],.80-.1*(t+1.6))
    for i,(t,L) in enumerate([(-1.38,1.0),(-.95,.75),(-.55,.38)]):
        p=base+ax*t
        for q in np.linspace(0,1,9): el(p[0]-.05,-.05,p[2]-.3-L*q,.36-.10*math.sin(q*3.0)+.12*(q>.9))
    put(drop('d',.24,'honey'),(-.32,-.05,-2.12)) 
    put(flower(.5,'peach',h=.26),(-.55,-.1,1.15),(82,-14,-12)); put(flower(.3,'cream',h=.26),(.85,-.2,-.6),(82,18,0))
    return dict(elev=8)
def cup():
    r=empty('r')
    b=lathe('b',[(0,.12),(.5,.12,.06),(.52,.2,.05),(1.0,.75,.45),(1.1,1.5,.0),(1.12,1.56,.03),(1.06,1.58,.03),(1.02,1.5,.02),(.9,.8,.4),(0,.4)],'peach'); b.parent=r
    c=lathe('c',[(0,1.36),(1.03,1.36)],mat('cof','#A9562C',rough=.12,coat=1)); c.parent=r
    fm=lathe('f',[(.86,1.355),(.93,1.40,.03),(1.03,1.36)],'cream'); fm.parent=r
    f=flower(.66,'white',h=.09); put(f,(0,0,1.375),(0,0,0),parent=r)
    aa=np.linspace(math.radians(118),math.radians(-128),14); h=tube('h',[(1.16+.46*math.cos(q)*(1.0),0,.98+.44*math.sin(q)) for q in aa],.115,'peach'); h.parent=r
    s=lathe('s',[(0,.0),(.75,0,.05),(1.55,.2,.1),(1.68,.3,.05),(1.62,.33,.04),(.8,.12,.1),(0,.12)],'cream'); s.parent=r
    for k,(x,y) in enumerate([(-.28,.1),(.22,.05)]):
        tube(f'st{k}',[(x,y,1.75),(x+.16,y,2.05),(x-.10,y,2.4),(x+.10,y,2.75),(x+.03,y,2.98)],[.03,.085,.095,.07,.015],mat('steam','#F1DAC7',rough=.5,coat=.2,sss=.4))
    put(flower(.4,'terra',h=.26,cup=.2),(-1.05,-1.02,.42),(28,-8,0)); put(r,rot=(0,0,-24))
    return dict(elev=28)
def bubble():
    a=np.linspace(0,2*np.pi,240,endpoint=False); n=3.4
    x=1.6*np.sign(np.cos(a))*np.abs(np.cos(a))**(2/n); y=1.22*np.sign(np.sin(a))*np.abs(np.sin(a))**(2/n)
    r=empty('r'); b=pillow('b',np.c_[x,y],.42,'peach',power=2.6); put(b,rot=(90,0,0),parent=r)
    t=tube('t',[(-.74,.02,-.98),(-.86,.0,-1.25),(-1.06,-.02,-1.5),(-1.32,-.03,-1.68)],[.30,.25,.15,.04],'peach'); t.parent=r
    s=pillow('s',star_outline(.98,.50),.3,'cream',power=1.7); put(s,(0,-.36,.0),(90,6,0),parent=r)
    put(r,rot=(0,-6,-20)); put(flower(.5,'terra',h=.26),(1.5,-.62,1.12),(84,12,-10)); 
    for k,(x_,z_,s_) in enumerate([(-1.72,1.32,.26),(1.72,-.95,.2)]): put(pillow(f'k{k}',star_outline(s_,s_*.5),s_*.35,'ink',power=1.7),(x_,-.5,z_),(88,12*(-1)**k,0))
    return dict(elev=6)
def phone():
    r=empty('r'); W,H=.92,1.85
    b=pillow('b',round_poly([(-W,-H),(W,-H),(W,H),(-W,H)],.34,n=16),.16,'ink',power=6,flat=.8); put(b,rot=(90,0,0),parent=r)
    m=mat('scr',PEACH2,rough=.2,coat=.6,sss=0); nt=m.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); mp=nt.nodes.new('ShaderNodeMapRange'); cr=nt.nodes.new('ShaderNodeValToRGB')
    mp.inputs['From Min'].default_value=-H; mp.inputs['From Max'].default_value=H; nt.links.new(tc.outputs['Object'],sp.inputs[0]); nt.links.new(sp.outputs['Y'],mp.inputs['Value']); nt.links.new(mp.outputs[0],cr.inputs[0])
    cr.color_ramp.elements[0].color=lin('#F4925E'); cr.color_ramp.elements[1].color=lin('#FFE3D2'); nt.links.new(cr.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
    s=pillow('s',round_poly([(-W+.1,-H+.1),(W-.1,-H+.1),(W-.1,H-.1),(-W+.1,H-.1)],.27,n=16),.03,m,power=8,flat=.9); put(s,(0,-.155,0),(90,0,0),parent=r)
    for i in range(3):
        x=-.48+i*.48; p=tube(f'p{i}',[(x-.18,-.2,H-.3),(x,-.2,H-.3),(x+.18,-.2,H-.3)],.028,'white' if i<2 else mat('dim','#FFD3BB',rough=.4)); p.parent=r
    f=flower(.72,'cream',h=.3); put(f,(0,-.26,.22),(90,0,0),parent=r)
    pl=pillow('pl',round_poly([(-.55,-.15),(.55,-.15),(.55,.15),(-.55,.15)],.15),.09,'white',power=3,flat=.4); put(pl,(0,-.24,-1.22),(90,0,0),parent=r)
    put(r,rot=(0,-9,-24))
    h=empty('hb'); q=pillow('q',round_poly([(-.6,-.42),(.6,-.42),(.6,.42),(-.6,.42)],.36),.22,'terra',power=2.6); q.parent=h
    hh=pillow('hh',heart_outline(.27),.13,'white',power=2,center=(0,-.02)); put(hh,(0,.02,.2),parent=h); put(h,(1.15,-.75,.98),(86,8,-6))
    put(flower(.34,'peach',h=.26),(-1.22,-.5,-1.0),(84,-12,0))
    return dict(elev=6)
ALL=dict(manikyur=polish,pedikyur=foot,kosmetologiya=jar,strizhki=scissors,okrashivanie=bowl,**{'brovi-resnicy':lash},massazh=stones,spa=candle,depilyaciya=wax,kofe=cup,otzyvy=bubble,storis=phone)
if __name__=='__main__':
    out,res,smp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); names=sys.argv[4:] or list(ALL)
    for n in names:
        reset(); kw=ALL[n](); studio(); c=camera(**kw); fit(c); render(f'{os.path.abspath(out)}/{n}.png',res,smp)
