# картинки кейса: python3 assets.py <картинки хаба> <снимки экранов>
import sys
from PIL import Image
L,C=sys.argv[1:3]; O='../case/img/'
def put(src,n,w,q=84,box=None):
    im=Image.open(src); im=im.convert('RGBA' if im.mode=='RGBA' and im.getextrema()[3][0]<255 else 'RGB')
    if box: im=im.crop(box)
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save(O+n+'.webp',quality=q,method=6)
for k in ('m-cards','m-cert','m-book','m-book-open','m-aframe','m-qr','m-story-light','m-story-dark','m-ba-cards','m-master-l','p-pink-2','p-care-2','p-wine-5','p-milk-1','n-hair-comb','n-brow-sun','p-winter-2','n-lash-1','p-hero-poster','p-lips-1'): put(L+k+'.webp',k,1400)
for k in ('manikyur','kofe','kosmetologiya','strizhki','massazh','otzyvy','pedikyur','okrashivanie','brovi-resnicy','spa','depilyaciya','storis'): put(L+f'ill-{k}.webp','ill-'+k,640,88)
put('../site/img/hero-1m.webp','cover',960)
put(C+'t-d.png','scroll-d',1800,80); put(C+'t-m.png','scroll-m',780,82)
for k in ('m-serv','m-price','m-fin'): put(C+k+'.png','s-'+k,820,86)
put(C+'d-price.png','s-price',2000,86); 
for k in ('graphics','photo'): put(C+f'hub-{k}.png','hub-'+k,2000,86)
