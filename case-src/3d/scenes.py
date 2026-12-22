from kit import *
CS=os.environ['SHOTS'].rstrip('/')+'/'
def cover():  # рельефный цветок на стене и объёмный логотип
    sky(s=.55); v=sun(-52,38,4.6)
    w=plaster('#F9D0BA','wall',.7,.03); plane(60,40,w,(0,0,0),(90,0,0))
    f=empty(); rm=plaster('#FAD4C0','rel',.35,.015)
    for k,o in enumerate(flower_paths()): pillow('p%d'%k,o*5.6,.42,rm,power=2.6,back=.5,flat=.35).parent=f
    put(f,(7.9,-.05,-.9),(90,14,0))
    put(vec(LOGO,10.6,pm('sign','#FFFDFB',rough=.4),.2,.015),(-4.1,-.2,.35),(90,0,0))
    palm(Vector((-12.5,0,-7.5))+v*9,v,9,seed=3,ang=-52); palm(Vector((-3.5,0,9.3))+v*10,v,8,seed=5,ang=118)
    cam((0,-34,.4),(0,0,.1),58); go('cover',2400,1440,90,.12)
def coverm():  # та же стена для телефона
    sky(s=.55); v=sun(-52,38,4.6); plane(60,60,plaster('#F9D0BA','wall',.7,.03),(0,0,0),(90,0,0)); f=empty(); rm=plaster('#FAD4C0','rel',.35,.015)
    for k,o in enumerate(flower_paths()): pillow('p%d'%k,o*5.6,.42,rm,power=2.6,back=.5,flat=.35).parent=f
    put(f,(2.6,-.05,-4.2),(90,14,0)); put(vec(LOGO,9.6,pm('sign','#FFFDFB',rough=.4),.2,.015),(0,-.2,4.1),(90,0,0))
    palm(Vector((-6.5,0,-11))+v*9,v,9,seed=3,ang=-30); cam((0,-34,0),(0,0,0),84); go('coverm',1170,1560,90,.12)
def sign():  # кронштейн на фасаде
    sky(s=.6); v=sun(34,36,4.6)
    plane(60,60,plaster('#EFE6DC','fac',1.4,.05),(0,0,0),(90,0,0))
    blk=pm('iron','#2A1D17',rough=.45,metal=.3)
    d=lathe('disc',[(0,-.28),(2.75,-.28,.08),(2.75,.28,.08),(0,.28)],pm('disc','#FBC3A4',rough=.4,coat=.15,decals=[('logo-ink',0,0,4.35)],axis='XY',front=False),seg=200)
    put(d,(2.6,-3.6,0),(90,0,62))
    rim=lathe('rim',[(2.72,-.34),(2.9,-.34,.05),(2.9,.34,.05),(2.72,.34)],blk,seg=200); put(rim,(2.6,-3.6,0),(90,0,62))
    dx=Vector((math.cos(math.radians(62)),math.sin(math.radians(62)),0)); c=Vector((2.6,-3.6,0)); wl=c+dx*(3.6/dx.y)
    for z in(2.0,-2.0): h=math.sqrt(2.9**2-z*z); tube('arm',[c+dx*h+Vector((0,0,z)),c+dx*(h+1),wl][:1]+[wl+Vector((0,0,z))],.09,blk)
    s=slab('pl',rrect(.7,5.4,.2),.14,blk,.03); s.matrix_world=Matrix.Translation(wl+Vector((0,-.02,0)))@Matrix.Rotation(math.pi/2,4,'X')
    palm(Vector((8.5,0,-7))+v*9,v,9,seed=2,ang=30)
    cam((13.5,-21,-3.0),(1.9,-1.6,-.15),66); go('sign',1500,1800,90,.05)
def cup():
    sky(s=.55); v=sun(-60,30,5.2)
    plane(60,60,plaster('#F4EEE8','tab',.5,.03))
    cer=pm('cer','#FBC2A5',rough=.22,coat=.6,decals=[('logo-ink',0,.74,.98)]); cs=pm('cers','#FBC2A5',rough=.22,coat=.6)
    lathe('sauc',[(0,.05),(.55,.05,.03),(.62,.0,.02),(.7,.05,.05),(1.42,.2,.06),(1.45,.24,.02),(1.38,.25,.04),(.68,.11,.06),(0,.1)],cs,seg=200)
    lathe('cup',[(0,.13),(.42,.13,.03),(.5,.2,.08),(.72,.62,.3),(.78,1.08,.05),(.775,1.12,.015),(.745,1.12,.015),(.735,1.06,.05),(.68,.66,.25),(.45,.26,.1),(0,.24)],cer,seg=200,n=14)
    tube('h',[(.66,0,.9),(.98,0,.98),(1.2,0,.8),(1.12,0,.52),(.62,0,.42)],[.075,.07,.065,.07,.08],cs)
    lathe('cof',[(0,1.0),(.735,1.0)],pm('cof','#8D5230',rough=.18,coat=.4,decals=[('latte',0,0,1.47,20)],axis='XY',front=False),seg=160)
    c=slab('card',rrect(1.8,1.0,.05),.035,pm('card','#FFFCF9',rough=.7,decals=[('card-f',0,0,1.8)],axis='XY'),.004); put(c,(-1.8,-1.15,.036),(0,0,16))
    c=slab('card2',rrect(1.8,1.0,.05),.035,pm('cardb','#FFFCF9',rough=.7,decals=[('card-b',0,0,1.8)],axis='XY'),.004); put(c,(-2.35,.15,0),(0,0,-9))
    f=flower(.42,pm('petal','#FFFCF9',rough=.55,sss=.3),h=.13,cup=.25); put(f,(1.75,-1.25,.06),(0,0,25)); f=flower(.27,pm('petal2','#FFC9AB',rough=.55,sss=.3),h=.13,cup=.3); put(f,(2.25,-.55,.05),(0,0,70))
    palm(Vector((-3,3.2,0))+v*7,v,6,seed=8,ang=60)
    cam((-.75,-9.1,4.8),(-.22,-.1,.42),64,fs=1.6,focus=(0,-.7,.7)); go('cup',2000,1500,100,.05)
def bag(w,h,t,col,decals,loc,rot,cord):
    m=pm('bag'+col+str(w),col,rough=.62,bump=(2.2,.12,.05,3),decals=decals); n=9
    e=empty(); X=lambda s:s*w/2
    V=[];F=[]
    for k in range(n+1):  # корпус слегка расширен книзу, бок с фальцем
        z=h*k/n; tt=t/2*(1-.10*(z/h)); fold=.16*t*(z/h)**1.2
        V+=[(-w/2,-tt,z),(w/2,-tt,z),(w/2-fold,0,z),(w/2,tt,z),(-w/2,tt,z),(-w/2+fold,0,z)]
    for k in range(n):
        for j in range(6): a=k*6+j; b=k*6+(j+1)%6; F.append((a,b,b+6,a+6))
    F.append((5,4,3,2,1,0)); o=mesh('bag',V,F,m,smooth=False); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.03; bev(o,.012,2); o.parent=e
    hole=pm('eye'+col,'#C9A27F',rough=.3,metal=1)
    for sy in(-1,1):
        y=sy*t/2*.9; hw=w*.2
        for sx in(-1,1): r=lathe('ey',[(.035,-.012),(.075,-.012,.01),(.075,.012,.01),(.035,.012),(.035,-.012)],hole,seg=40); put(r,(sx*hw,y-.02*1,h-.32),(90,0,0),parent=e)
        lift=.85 if sy<0 else 1.0
        tube('rope',[(-hw,y+.06,h-.36),(-hw,y-.05,h-.3),(-hw*.95,y-.03,h+.2),(-hw*.55,y+.02*sy,h+lift*.86),(0,y+.04*sy,h+lift),(hw*.55,y+.02*sy,h+lift*.86),(hw*.95,y-.03,h+.2),(hw,y-.05,h-.3),(hw,y+.06,h-.36)],.045,cord).parent=e
    put(e,loc,(0,0,rot)); return e
def bags():
    sky(s=.6); v=sun(-50,33,4.8); p=plaster('#F9D3BF','bg',.6,.03); plane(60,60,p,(0,0,0)); plane(60,40,p,(0,5.2,10),(90,0,0))
    cord=pm('cord','#FFFCF9',rough=.9,bump=(60,.6,.02)); ti=pm('tis','#FFFCF9',rough=.8,sss=.2)
    bag(3.5,4.5,1.5,'#FFFCF9',[('logo-ink',0,2.15,2.5)],(-1.1,.6,0),14,cord)
    bag(2.3,2.9,1.05,'#4B2F24',[('fl-peach',0,1.35,1.15)],(1.95,-1.0,0),-16,cord)
    rg=np.random.default_rng(4)
    for (x,y,z,r,s) in((-1.1,.6,4.45,14,1.0),(1.95,-1.0,2.85,-16,.66)):
        for k in range(7):
            a=rg.uniform(-1,1); q=mesh('t',[(-.5,0,-.5),(.45,.08,-.5),(.62,-.1,.25),(.1,.1,.62),(-.55,.05,.3)],[(0,1,2),(0,2,3),(0,3,4)],ti,smooth=False); so=q.modifiers.new('s','SUBSURF'); so.levels=so.render_levels=3; so.subdivision_type='SIMPLE'
            put(q,(x+a*1.0*s,y+a*.25*s+rg.uniform(-.25,.25)*s,z),(rg.uniform(-22,22),rg.uniform(-22,22),r+rg.uniform(-35,35)),s)
    palm(Vector((-7,5.2,1))+v*9,v,8,seed=6,ang=-18)
    cam((.2,-19,3.7),(.35,0,2.65),66); go('bags',1500,1800,90,.02)
def care():  # уход: флакон, баночка, свеча
    sky(s=.55); v=sun(-55,32,4.8); p=plaster('#F5EFE9','bg',.6,.03); plane(60,60,p); plane(60,40,p,(0,4.2,10),(90,0,0))
    st=pm('trav','#EADFD3',rough=.75,bump=(5,.5,.05,8),bump2=(22,.3,.02,6),var=.09)
    lathe('d1',[(0,0),(2.5,0),(2.5,.7,.05),(0,.7)],st,seg=200).location=(-.9,.3,0); lathe('d2',[(0,0),(1.5,0),(1.5,.35,.05),(0,.35)],st,seg=200).location=(2.45,-.9,0)
    a=slab('ar',arch(3.6,5.6),.7,plaster('#F9CDB6','arp',.6,.03),.04); put(a,(1.6,2.9,0),(90,0,0))
    pe=pm('bot','#FBC2A5',rough=.38,coat=.25,sss=.1,decals=[('logo-ink',0,1.02,.98)]); cap=pm('cap','#FFFCF9',rough=.3,coat=.3)
    b=lathe('bottle',[(0,0),(.68,0,.09),(.68,1.95,.2),(.27,2.12,.06),(.27,2.3),(0,2.3)],pe,seg=200); b.location=(-1.55,.2,.7)
    for q,pr in enumerate(([(0,2.2),(.31,2.2,.02),(.31,2.5,.03),(0,2.5)],[(0,2.5),(.11,2.5),(.11,2.82),(0,2.82)],[(0,2.8),(.22,2.8,.03),(.22,3.0,.04),(0,3.0)])): lathe('p%d'%q,pr,cap,seg=80).location=(-1.55,.2,.7)
    put(tube('noz',[(0,0,0),(.35,0,.02),(.62,0,-.02),(.7,0,-.14)],[.085,.075,.065,.055],cap),(-1.55,.2,3.6),(0,0,-28))
    j=lathe('jar',[(0,0),(.72,0,.1),(.74,.55,.06),(0,.55)],pm('jar','#FFFCF9',rough=.35,coat=.3,sss=.1,decals=[('logo-ink',0,.28,.8)]),seg=200); j.location=(.35,-.75,.7)
    j=lathe('lid',[(0,.56),(.76,.56,.03),(.76,.9,.06),(0,.9)],pm('lid','#4B2F24',rough=.35,coat=.3,decals=[('fl-peach',0,0,.7)],axis='XY'),seg=200); j.location=(.35,-.75,.7)
    g=lathe('gl',[(0,0),(.78,0,.08),(.78,1.25,.03),(.73,1.25,.02),(.73,.1,.08),(0,.1)],pm('glas','#F3D3BE',rough=.25,coat=.5,sss=.4,decals=[('fl-terra',0,.66,.66)]),seg=200); g.location=(2.5,-.95,.35)
    w=lathe('wax',[(0,.95),(.725,.95)],pm('wax','#FFF6EA',rough=.5,sss=.5),seg=100); w.location=(2.5,-.95,.35); put(tube('wick',[(0,0,0),(.01,0,.16)],.018,'ink'),(2.5,-.95,1.3))
    f=flower(.5,pm('petal','#FFFCF9',rough=.55,sss=.3),h=.13,cup=.28); put(f,(-1.1,-1.35,.78),(8,0,20)); 
    palm(Vector((-6.5,4.2,1.5))+v*9,v,7,seed=11,ang=-10)
    cam((.1,-17,3.6),(.45,0,2.25),64); go('care',1500,1800,100,.02)
def phone(e,img,w=2.0,h=4.33):
    b=slab('ph',rrect(w,h,.34,14),.2,pm('body','#E9D9CB',rough=.28,metal=.85),.07,z=0); b.parent=e
    g=slab('gl',rrect(w-.05,h-.05,.32,14),.012,pm('blk','#0d0908',rough=.12,coat=.6),.005,z=.198); g.parent=e
    s=slab('sc',rrect(w-.17,h-.17,.27,14),.004,None,0,z=.2105); s.data.materials.append(pm('scr','#F6F1EB',rough=.16,coat=.35,decals=[(img,0,0,w-.17)],axis='XY',emit=.42,front=False)); s.parent=e
    for x in((w/2+.012,.75,.62),(-w/2-.012,.95,.3),(-w/2-.012,.45,.3)): k=slab('k',rrect(.03,x[2],.01),.06,pm('btn','#D9C4B2',rough=.3,metal=.9),.008,z=.07); put(k,(x[0],x[1],0),parent=e)
def phones():
    sky(s=.62); v=sun(-58,36,3.6); plane(80,80,plaster('#F9D0BA','bg',.5,.03))
    for img,x,y,z,r in((CS+'m-serv.png',-2.75,-.45,.0,0),(CS+'m-hero.png',0,.35,.42,0),(CS+'m-price.png',2.75,-.45,.0,0)):
        e=empty(); phone(e,img); put(e,(x,y,z),(0,0,r))
        if z: 
            st=slab('st',rrect(2.35,4.7,.42,14),.42,plaster('#FBD9C8','st',.4,.02),.05); st.location=(x,y,0)
    palm(Vector((-6,1.8,0))+v*7,v,7,seed=9,ang=80); palm(Vector((6.3,-3.4,0))+v*7,v,5,seed=4,ang=20)
    cam((0,-6.4,18.5),(0,-.18,0),74); go('phones',2400,1440,90,.04)
def laptop():
    sky(s=.62); v=sun(-52,33,3.8); p=plaster('#F4ECE5','bg',.5,.03); plane(60,60,p); plane(60,40,p,(0,5.5,10),(90,0,0))
    al=pm('alu','#EDE4DC',rough=.34,metal=.85); W,H=7.2,4.9
    b=slab('base',rrect(W,H,.32,12),.2,al,.05); kb=slab('well',rrect(W-.9,2.1,.12),.004,pm('well','#D8C6B8',rough=.5,metal=.6),0,z=.2); kb.location=(0,.85,0)
    km=pm('key','#FFFCF9',rough=.6)
    for r in range(6):
        n=14 if r<4 else 13; kw=(W-1.02)/14
        if r==5: xs=[(-2.72,.4),(-2.28,.4),(-1.84,.4),(-1.36,.48),(0,2.1),(1.36,.48),(1.84,.4),(2.28,.4),(2.72,.4)]
        else: xs=[(-W/2+.51+kw*(k+.5),kw-.06) for k in range(14)]
        for x,ww in xs: k=slab('k',rrect(ww,.28,.05,5),.03,km,.008,z=.204); k.location=(x,1.74-r*.345,0)
    t=slab('tp',rrect(2.7,1.55,.1),.003,pm('tp','#E3D3C6',rough=.35,metal=.7),0,z=.2); t.location=(0,-1.35,0)
    e=empty(); SH=4.62; s=slab('scrb',rrect(W,SH,.3,12),.12,al,.04); s.parent=e
    g=slab('bz',rrect(W-.08,SH-.08,.27,12),.006,pm('bz','#120c0a',rough=.15,coat=.5),.002,z=.12); g.parent=e
    iw=W-.3; ih=iw*900/1440; q=slab('im',rrect(iw,ih,.12,8),.003,None,0,z=.127); q.data.materials.append(pm('ls','#F6F1EB',rough=.2,coat=.25,decals=[(CS+'d-hero.png',0,0,iw)],axis='XY',emit=.42,front=False)); q.parent=e
    e.location=(0,H/2-.02,.2); R=Matrix.Translation((0,H/2-.05,.22))@Matrix.Rotation(math.radians(72),4,'X')@Matrix.Translation((0,SH/2,-.12)); e.matrix_world=R
    c=pm('cer','#FBC2A5',rough=.22,coat=.6)
    k=lathe('mug',[(0,0),(.55,0,.08),(.62,1.2,.03),(.58,1.2,.02),(.52,.12,.08),(0,.1)],pm('mg','#FBC2A5',rough=.22,coat=.6,decals=[('fl-milk',0,.62,.52)]),seg=160); k.location=(5.1,-.2,0); lathe('cf',[(0,1.02),(.572,1.02)],pm('cf','#7d4627',rough=.15,coat=.4),seg=80).location=(5.1,-.2,0)
    put(tube('hh',[(.55,0,.95),(.9,0,.95),(1.0,0,.62),(.86,0,.32),(.52,0,.3)],.06,c),(5.1,-.2,0),(0,0,-35))
    for z,y,r,f in((0,-.5,8,'card-b'),(.04,-.3,-4,'card-f')): k=slab('cd'+f,rrect(1.8,1.0,.05),.035,pm('m'+f,'#FFFCF9',rough=.7,decals=[(f,0,0,1.8)],axis='XY'),.004); put(k,(-4.85,y-.5,z),(0,0,r))
    f=flower(.42,pm('petal','#FFFCF9',rough=.55,sss=.3),h=.13,cup=.25); put(f,(5.0,-1.9,.06),(0,0,25))
    palm(Vector((-8,5.5,2))+v*9,v,9,seed=12,ang=-16)
    cam((0,-21,6.2),(0,.4,2.0),62); go('laptop',2400,1440,90,.05)
def flat():  # визитки, пилочки, крафт-пакеты, карта гостя
    sky(s=.55); v=sun(-48,36,4.6); plane(60,60,plaster('#EFE4DA','bg',.7,.04))
    P=lambda n,c,d,**k: pm(n,c,rough=.7,decals=d,axis='XY',**k)
    def card(f,w,h,x,y,r,z=0,t=.04): k=slab('c'+f+str(x),rrect(w,h,.05),t,P('m'+f+str(x),'#FFFCF9',[(f,0,0,w)]),.005); put(k,(x,y,z),(0,0,r))
    for k in range(9): card('card-b' if k<8 else 'card-f',1.8,1.0,-2.55+.012*(k%3),1.35+.01*(k%2),12+(k%4)*.35,z=.04*k)
    card('card-b',1.8,1.0,-2.75,-.25,-7)
    card('guest',1.35,2.16,2.95,.95,-10)
    for k,(x,y,r,c,d) in enumerate(((-.35,.75,6,'#FBC3A6','logo-ink'),(.45,.55,11,'#FFFCF9','logo-ink'))):  # крафт-пакеты для инструментов
        s=slab('sa%d'%k,rrect(1.25,3.1,.03),.05,P('sm%d'%k,c,[(d,0,-.2,.86,90),],bump=(1.6,.25,.05,3)),.012,z=.05*k); put(s,(x,y,0),(0,0,r)); fl_=slab('fp%d'%k,rrect(1.25,.42,.03),.03,pm('fm%d'%k,'#4B2F24' if k else '#FCD9C7',rough=.7),.008,z=.05*k+.05); put(fl_,(x-math.sin(math.radians(r))*1.34,y+math.cos(math.radians(r))*1.34,0),(0,0,r))
    for k,(x,y,r,c,d) in enumerate(((-.2,-1.75,-14,'#FFFCF9','logo-ink'),(.05,-2.2,-9,'#4B2F24','logo-milk'))):  # пилочки
        s=slab('fi%d'%k,rrect(3.6,.4,.199,16),.07,P('fim%d'%k,c,[(d,-.75,0,1.35)],bump=(90,.5,.01,2)),.012,z=.01); put(s,(x,y,.085*k),(0,0,r))
    j=lathe('pol',[(0,0),(.4,0,.08),(.4,.62,.12),(0,.62)],pm('pb','#FFB18A',rough=.1,coat=1),seg=100); put(j,(2.4,-.72,.4),(90,0,20)); put(lathe('pc',[(0,.6),(.2,.6,.02),(.17,1.6,.05),(0,1.6)],pm('pcp','#FFFCF9',rough=.3,coat=.4),seg=80),(2.4,-.72,.4),(90,0,20))
    f=flower(.42,pm('petal','#FFFCF9',rough=.55,sss=.3),h=.13,cup=.25); put(f,(1.55,-.98,.06),(0,0,25))
    palm(Vector((-4.5,2,0))+v*7,v,6,seed=8,ang=70); palm(Vector((4.6,-3.2,0))+v*7,v,5,seed=14,ang=12)
    cam((0,-2.2,16),(.1,-.35,0),76); go('flat',2000,1500,90,.05)
for n in sys.argv[1:]:
    reset(); lib._m.clear(); 
    try: globals()[n]()
    except Exception: import traceback; traceback.print_exc()
