# картинки кейса: python3 assets.py <картинки хаба> <снимки экранов>
import sys
from PIL import Image
L,C=sys.argv[1:3]; O='../case/img/'
def put(src,n,w,q=84,box=None):
    im=Image.open(src); im=im.convert('RGBA' if im.mode=='RGBA' and im.getextrema()[3][0]<255 else 'RGB')
    if box: im=im.crop(box)
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save(O+n+'.webp',quality=q,method=6)
R=sys.argv[3]   # рендеры из 3d/
for k in ('m-cards','m-cert','m-book-open','m-aframe','m-qr','m-story-light','m-ba-cards','p-pink-2','p-care-2','p-hero-poster'): put(L+k+'.webp',k,1400)
for k in ('manikyur','kofe','kosmetologiya','strizhki','otzyvy','spa'): put(L+f'ill-{k}.webp','ill-'+k,440,88)
put(C+'hub-graphics.png','hub-graphics',2000,86)
for k in ('cover','coverm','laptop','phones','sign','cup','flat','bags','care'): put(R+k+'.png','r-'+k,2400,88)
Image.open(R+'cover.png').convert('RGB').resize((1200,720),Image.LANCZOS).crop((0,45,1200,675)).save(O+'og.jpg',quality=88)
