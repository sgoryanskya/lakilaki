import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
def sun(rot,power=3.4,ang=1.5,color='#FFF0E2'):
    l=bpy.data.lights.new('s','SUN'); l.energy=power; l.angle=math.radians(ang); l.color=lin(color)[:3]; o=bpy.data.objects.new('s',l); bpy.context.scene.collection.objects.link(o); o.rotation_euler=[math.radians(a) for a in rot]
def plane(sz,m,loc=(0,0,0),rot=(0,0,0)):
    v=[(-sz,-sz,0),(sz,-sz,0),(sz,sz,0),(-sz,sz,0)]; put(mesh('pl',v,[(0,1,2,3)],m,False),loc,rot)
def field():
    world(s=.55); sun((38,-30,0)); plane(12,mat('bg','#FFC3A0',rough=.55,coat=.0))
    rng=np.random.default_rng(11); cols=['peach','peach','peach2','cream','peach','terra','peach2']
    i=0
    for r in range(-4,5):
        for c in range(-6,7):
            x=c*1.62+(r%2)*.81+rng.uniform(-.08,.08); y=r*1.42+rng.uniform(-.08,.08); m=cols[(i*3+r)%7]; i+=1
            put(flower(.80 if m!='terra' else .66,m,h=.30,cup=.10),(x,y,.12),(rng.uniform(-8,8),rng.uniform(-8,8),rng.uniform(0,72)))
    camera(elev=58,azim=-12,lens=70,dist=15); return 1500,1000
def arch():
    world(s=.5); sun((52,6,-42),4.0,1.2)
    wall=mat('wall','#F3E3D3',rough=.75,coat=0,bump=(35,.25)); inn=mat('inn','#FFC3A0',rough=.7,coat=0,bump=(35,.25))
    W,H=1.25,2.5; ar=[(-W,-.02)]+[(-W*math.cos(a),H+W*math.sin(a)) for a in np.linspace(0,np.pi,60)]+[(W,-.02)]
    # wall with an arched hole: strips from the arch edge out to a big frame
    v=[];f=[]; n=len(ar)
    for (x,z) in ar: v.append((x,0,z))
    for (x,z) in ar:
        k=9/max(abs(x),abs(z-1.5),.01); v.append((x*k,0,1.5+(z-1.5)*k if z>0 else -.02))
    for (x,z) in ar: v.append((x,1.1,z))
    for i in range(n-1): f+= [(i,i+1,n+i+1,n+i),(i,2*n+i,2*n+i+1,i+1)]
    w=mesh('wall',v,f,wall,False)
    plane(9,inn,(0,1.1,3),(90,0,0)); plane(12,wall,(0,0,0))
    st=lathe('st',[(0,0),(.95,0,.05),(.95,.42,.08),(0,.42)],'cream'); put(st,(.05,.15,0)); st2=lathe('st2',[(0,0),(.62,0,.05),(.62,.62,.08),(0,.62)],'terra'); put(st2,(1.15,-.75,0))
    put(flower(.92,'peach',h=.30,cup=.08),(.05,.12,1.38),(84,0,-8)); put(flower(.42,'cream',h=.3),(1.15,-.78,1.04),(80,14,12)); put(ellipsoid('b',(.34,.34,.34),'ink'),(-.85,-.7,.34)); put(ellipsoid('b2',(.2,.2,.2),'peach'),(-.28,-1.0,.2))
    camera(elev=9,azim=7,lens=72,dist=12.5,target=(.05,0,1.75)); return 1000,1400
S=dict(field=field,arch=arch)
out,k,smp=sys.argv[1],float(sys.argv[2]),int(sys.argv[3])
for n in sys.argv[4:] or S:
    reset(); a,b=S[n](); render(os.path.abspath(out)+f'/{n}.png',int(a*k),smp,False,int(b*k),exposure=.1)
