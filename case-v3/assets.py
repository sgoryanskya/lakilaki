# python3 assets.py ПАПКА_С_МАКЕТАМИ ПАПКА_С_ФОТО -> img/: настоящие макеты из Figma с фактурой бумаги
import sys,numpy as np
from PIL import Image,ImageOps
F,P=sys.argv[1:3]; rng=np.random.default_rng(3)
def paper(a,out,w,g=(1.0,.955),warm=1.0):
    a=a.convert('RGB'); a=a.resize((w,round(a.height*w/a.width)),Image.LANCZOS); x=np.asarray(a).astype(float); h,w=x.shape[:2]
    yy,xx=np.mgrid[0:h,0:w]; t=(xx/w*.45+yy/h*.55)          # свет слева сверху
    n=rng.normal(0,1,(h,w)); n=(n+np.roll(n,1,0)+np.roll(n,1,1))/3
    x=x*(g[0]+(g[1]-g[0])*t)[...,None]+n[...,None]*2.6
    Image.fromarray(x.clip(0,255).astype('uint8')).save(f'img/{out}.webp',quality=90,method=6)
o=Image.open(F+'/book-out.png').convert('RGB'); q=o.width//4
b=Image.new('RGB',(2*q,o.height)); b.paste(o.crop((o.width-q,0,o.width,o.height)),(0,0)); b.paste(o.crop((0,0,q,o.height)),(q,0))
x=np.asarray(b).astype(float); d=np.abs(np.arange(2*q)-q); x*=(1-.10*np.exp(-d/26)-.30*(d<2))[None,:,None]   # стык двух створок
paper(Image.fromarray(x.clip(0,255).astype('uint8')),'book',1400)
i=Image.open(F+'/book-in.png').convert('RGB'); x=np.asarray(i).astype(float); c=np.arange(i.width)
for k in (1,3): d=np.abs(c-k*i.width/4); x*=(1-.075*np.exp(-d/40))[None,:,None]
paper(Image.fromarray(x.clip(0,255).astype('uint8')),'book-in',2400)
for n in ('card-a','card-b'): paper(Image.open(f'{F}/{n}.png'),n,1000)
for n in ('cert-a','cert-b'): paper(Image.open(f'{F}/{n}.png'),n,1050)
paper(Image.open(F+'/qr.png'),'qr',394); paper(Image.open(F+'/badge.png'),'badge',620)
s=Image.open(F+'/../r/s1').convert('RGB'); s.save('img/studio.webp',quality=92,method=6)
s.crop((338,572,752,802)).resize((1400,779),Image.LANCZOS).save('img/chair.webp',quality=92,method=6)
a=ImageOps.exif_transpose(Image.open(P+'/b2250eca-image.jpg')).convert('RGB'); a.crop((230,20,840,1180)).resize((420,799),Image.LANCZOS).save('img/stand-real.webp',quality=88)
