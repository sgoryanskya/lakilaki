# первый экран: пять кадров на однотонном тёплом фоне; фон продолжен влево
# python3 hero.py <папка с картинками хаба> ../site/img/   -> hero-N.webp (компьютер) и hero-Nm.webp (телефон)
import sys,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf,label,binary_fill_holes
def tone(im,bg=(245,233,210),to=(243,223,210)):  # желтоватый фон -> мягкий персиковый
    return Image.fromarray(np.clip(np.asarray(im.convert('RGB')).astype(float)*(np.array(to)/bg),0,255).astype('uint8'))
def field(a,tol=30):  # плавная карта цвета фона по чистым участкам
    H,W,_=a.shape; yy,xx=np.mgrid[0:H,0:W]; x=(xx/W).ravel(); y=(yy/H).ravel(); X=np.stack([np.ones(H*W),x,y,x*y,x*x,y*y],1); r=a.reshape(-1,3)
    ok=np.abs(r-np.median(a[:H//2,:20],axis=(0,1))).sum(1)<60
    for _ in range(4): i=np.flatnonzero(ok)[::37]; bg=X@np.linalg.lstsq(X[i],r[i],rcond=None)[0]; ok=np.abs(r-bg).sum(1)<tol
    return bg.reshape(H,W,3)
def flat(im,to):  # ровный фон нужного цвета, объект чуть теплеет вместе с ним
    a=np.asarray(im.convert('RGB')).astype(float); return Image.fromarray(np.clip(a*np.array(to)/field(a),0,255).astype('uint8'))
def swap(im,to,keep=(),halo=(),lo=26,hi=62):  # замена тёмного фона на светлый, руки и ногти не трогаем
    a=np.asarray(im.convert('RGB')).astype(float); H,W,_=a.shape; bg=field(a); q=a-bg; d=gf(np.abs(q.mean(2))*1.6+2*(np.abs(q[...,0]-q[...,1])+np.abs(q[...,1]-q[...,2])),.6)  # цвет кожи важнее яркости
    core=d>hi
    for x0,y0,x1,y1 in keep: core[y0:y1,x0:x1]=True
    for x0,y0,x1,y1 in halo: g=a[y0:y1,x0:x1]; hz=gf(g[...,0]-g[...,1],.8)<17; core[y0:y1,x0:x1]&=~hz; d[y0:y1,x0:x1][hz]=0  # серый ореол у края
    lb,_=label(binary_fill_holes(np.pad(core,((0,1),(0,1)),constant_values=True))[:H,:W]); sz=np.bincount(lb.ravel()); sz[0]=0; core=np.isin(lb,np.flatnonzero(sz>4000))
    al=np.where(core,1,np.where(gf(core.astype(float),3)>.02,np.clip((d-lo)/(hi-lo),0,1),0)); al=gf(al,.8)[...,None]
    fg=np.clip((a-bg*(1-al))/np.maximum(al,.2),0,255); return Image.fromarray(np.clip(fg*al+np.array(to)*(1-al),0,255).astype('uint8'))
def wide(im,out,W=2400,H=1300,top=0.0,z=1.0,blend=70,right=0):
    w=round(H*z*im.width/im.height); h=round(H*z); im=im.resize((w,h),Image.LANCZOS); y=round((h-H)*top); a=np.asarray(im.crop((0,y,w-right,y+H))).astype(float); w-=right
    x0=W-w; E=np.median(a[:,3:18],axis=1); ref=np.median(E[:H//3],axis=0); ok=np.abs(E-ref).sum(1)<34
    yy=np.arange(H)/H; bg=np.stack([np.polyval(np.polyfit(yy[ok],E[ok,c],1),yy) for c in range(3)],1)
    o=np.repeat(bg[:,None,:],W,axis=1)+np.random.default_rng(1).normal(0,1.5,(H,W,1))
    ramp=np.clip((np.arange(w)-2)/blend,0,1); ramp=ramp*ramp*(3-2*ramp)
    d=gf(np.abs(a[:,:blend+40]-bg[:,None,:]).sum(2),1.2); m=np.clip((d-40)/60,0,1)  # волосы и одежда остаются как есть
    al=np.repeat(ramp[None,:],H,0); al[:,:blend+40]=np.maximum(al[:,:blend+40],m); al=al[:,:,None]
    o[:,x0:]=o[:,x0:]*(1-al)+a*al
    Image.fromarray(np.clip(o,0,255).astype('uint8')).save(out,quality=84,method=6); print(out,'строк с чистым краем',round(ok.mean(),2))
BLUSH=(243,223,210)
FRAMES=[('p-retro-6',tone,dict(z=1.32,top=.03)),
('p-milk-4',lambda i:swap(i,BLUSH,keep=[(462,75,520,280)],halo=[(0,740,50,830),(0,830,70,1200),(405,560,425,760),(636,430,664,760),(868,700,960,1200)]),dict(z=1.1,top=.12)),
('p-pink-2',lambda i:flat(i,(243,217,215)),dict(z=1.1,top=.05)),
('n-honey',lambda i:flat(i,(244,221,203)),dict(z=1.1,top=.1)),
('n-hair-blond',lambda i:flat(i,(242,226,217)),dict(z=1.16,top=.02))]
if __name__=='__main__':
    L,O=sys.argv[1:3]
    for k,(n,f,a) in enumerate(FRAMES,1):
        im=f(Image.open(L+n+'.webp')); wide(im,O+f'hero-{k}.webp',**a)
        w,h=im.size; h2=min(h,round(w*1.25)); im=im.crop((0,0,w,h2)); im=im.resize((900,round(900*h2/w)),Image.LANCZOS) if w>900 else im; im.save(O+f'hero-{k}m.webp',quality=84,method=6)
