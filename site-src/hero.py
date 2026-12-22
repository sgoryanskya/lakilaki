# обложка первого экрана: портрет на однотонном фоне, фон продолжен влево
import sys,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
def tone(im,bg=(245,233,210),to=(243,223,210)):  # желтоватый фон -> мягкий персиковый
    return Image.fromarray(np.clip(np.asarray(im.convert('RGB')).astype(float)*(np.array(to)/bg),0,255).astype('uint8'))
def wide(src,out,W=2400,H=1300,top=0.0,z=1.0,blend=70,crop=0,fix=False):
    im=Image.open(src).convert('RGB'); im=tone(im) if fix else im; w=round(H*z*im.width/im.height); h=round(H*z)
    im=im.resize((w,h),Image.LANCZOS); y=round((h-H)*top); a=np.asarray(im.crop((crop,y,w,y+H))).astype(float); w-=crop
    x0=W-w; E=np.median(a[:,3:18],axis=1); ref=np.median(E[:H//3],axis=0); ok=np.abs(E-ref).sum(1)<34
    yy=np.arange(H)/H; bg=np.stack([np.polyval(np.polyfit(yy[ok],E[ok,c],1),yy) for c in range(3)],1)
    o=np.repeat(bg[:,None,:],W,axis=1)+np.random.default_rng(1).normal(0,1.5,(H,W,1))
    ramp=np.clip((np.arange(w)-2)/blend,0,1); ramp=ramp*ramp*(3-2*ramp)
    d=gf(np.abs(a[:,:blend+40]-bg[:,None,:]).sum(2),1.2); m=np.clip((d-40)/60,0,1)  # волосы и одежда остаются как есть
    al=np.repeat(ramp[None,:],H,0); al[:,:blend+40]=np.maximum(al[:,:blend+40],m); al=al[:,:,None]
    o[:,x0:]=o[:,x0:]*(1-al)+a*al
    Image.fromarray(np.clip(o,0,255).astype('uint8')).save(out,quality=84,method=6); print(out,'строк с чистым краем',round(ok.mean(),2))
if __name__=='__main__':
    L,O=sys.argv[1:3]
    wide(L+'p-retro-6.webp',O+'hero-1.webp',z=1.32,top=.03,fix=True); wide(L+'p-pink-2.webp',O+'hero-2.webp',z=1.1,top=.05)
