# первый экран: три кадра. Перчатки и портрет на однотонном фоне, фон продолжен влево;
# снег: hero-snow.jpg, снимок шириной 928 справа, слева достроены снег, небо и склон из него же
# python3 hero.py <папка с картинками хаба> ../site/img/   -> hero-N.webp (компьютер) и hero-Nm.webp (телефон)
import sys,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
def tone(im,bg=(245,233,210),to=(243,223,210)):  # желтоватый фон -> мягкий персиковый
    return Image.fromarray(np.clip(np.asarray(im.convert('RGB')).astype(float)*(np.array(to)/bg),0,255).astype('uint8'))
def field(a,tol=30):  # плавная карта цвета фона по чистым участкам
    H,W,_=a.shape; yy,xx=np.mgrid[0:H,0:W]; x=(xx/W).ravel(); y=(yy/H).ravel(); X=np.stack([np.ones(H*W),x,y,x*y,x*x,y*y],1); r=a.reshape(-1,3)
    ok=np.abs(r-np.median(a[:H//2,:20],axis=(0,1))).sum(1)<60
    for _ in range(4): i=np.flatnonzero(ok)[::37]; bg=X@np.linalg.lstsq(X[i],r[i],rcond=None)[0]; ok=np.abs(r-bg).sum(1)<tol
    return bg.reshape(H,W,3)
def flat(im,to):  # ровный фон нужного цвета, объект чуть теплеет вместе с ним
    a=np.asarray(im.convert('RGB')).astype(float); return Image.fromarray(np.clip(a*np.array(to)/field(a),0,255).astype('uint8'))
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
def small(im,out,r=1.25): w,h=im.size; h2=min(h,round(w*r)); im=im.crop((0,0,w,h2)); im=im.resize((900,round(900*h2/w)),Image.LANCZOS); im.save(out,quality=84,method=6)
if __name__=='__main__':
    L,O=sys.argv[1:3]
    im=tone(Image.open(L+'p-retro-6.webp')); wide(im,O+'hero-1.webp',z=1.32,top=.03); small(im,O+'hero-1m.webp')
    im=Image.open('hero-snow.jpg'); W,H=im.size; small(im.crop((W-928,0,W,H)),O+'hero-2m.webp',1.4)
    h=int(W*1300/2400); im=im.crop((0,24,W,24+h)).resize((2400,1300),Image.LANCZOS); a=np.asarray(im).astype(float); yy,xx=np.mgrid[0:1300,0:2400]  # под текстом снег спокойнее
    k=(np.clip((1330-xx)/380,0,1)*np.clip((yy-430)/200,0,1)*.62)[...,None]; b=np.stack([gf(a[...,c],16) for c in range(3)],2)+16
    Image.fromarray(np.clip(a*(1-k)+b*k,0,255).astype('uint8')).save(O+'hero-2.webp',quality=82,method=6)
    im=flat(Image.open(L+'p-retro-1.webp'),(244,221,205)); small(im,O+'hero-3m.webp')
    z=1.05; w,h=round(1040*z),round(1300*z); a=np.asarray(im.resize((w,h),Image.LANCZOS))[:1300].astype(float); m=np.asarray(Image.open('hero-portrait-mask.png').resize((w,h),Image.LANCZOS))[:1300]/255.
    r=np.clip((np.arange(w)-20)/420,0,1); r=(r*r*(3-2*r))[None]; m=np.clip((m-.12)/.8,0,1)*np.clip(np.arange(w)/34,0,1)[None]; al=np.maximum(m,r)[...,None]  # слева фон ровный, волосы по маске
    o=np.ones((1300,2400,3))*(244,221,205)+np.random.default_rng(1).normal(0,1.5,(1300,2400,1)); o[:,2400-w:]=o[:,2400-w:]*(1-al)+a*al; Image.fromarray(np.clip(o,0,255).astype('uint8')).save(O+'hero-3.webp',quality=84,method=6)
