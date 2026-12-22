# готовит картинки сайта: python3 assets.py <папка с картинками хаба> <папка с картинками Тильды> <ролик>
import sys,glob,os,subprocess
from PIL import Image
from hero import tone
L,S,V=sys.argv[1:4]; O='../site/img/'
def put(src,n,w,q=82,box=None):
    im=Image.open(src)
    if box: W,H=im.size; im=im.crop((round(box[0]*W),round(box[1]*H),round(box[2]*W),round(box[3]*H)))
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save(O+n+'.webp',quality=q,method=6)
# обложка на телефоне: портреты
tone(Image.open(L+'p-retro-6.webp')).save(O+'hero-1m.webp',quality=84,method=6); put(L+'p-pink-2.webp','hero-2m',900)
# плитки услуг
for n,k in dict(manikyur='p-milk-1',pedikyur='n-foam',resnicy='n-lash-1',volosy='n-hair-blond',brovi='n-brow-sun',depilyaciya='b-wax',massazh='b-massage',permanent='perm-lips').items(): put(L+k+'.webp','s-'+n,1000)
# лента
for i,k in enumerate(['p-milk-4','n-hair-comb','p-wine-5','n-honey','p-care-5','n-foam','n-brow-gel','p-pink-3','b-milk','n-lash-2']): 
    im=Image.open(L+k+'.webp'); 
    if im.mode=='RGBA': bg=Image.new('RGB',im.size,'#FFC9AB'); bg.paste(im,mask=im.split()[3]); im=bg
    W,H=im.size; h=min(H,round(W*4/3)); w=round(h*3/4); y=round((H-h)*.35); im=im.crop(((W-w)//2,y,(W-w)//2+w,y+h)); im.resize((690,920),Image.LANCZOS).convert('RGB').save(O+f'g-{i+1}.webp',quality=82,method=6)
for a,b in (('otzyvy','ill-name'),('kofe','ill-cup'),('spa','ill-spa')): put(L+f'ill-{a}.webp',b,900,88)
import numpy as np
im=np.asarray(Image.open(O+'ill-name.webp').convert('RGBA')).astype(float); l=im[:,:,:3].max(2); k=np.clip((120-l)/50,0,1)[:,:,None]  # черные звезды -> терракота
t=np.array([196,106,64])*(.72+.9*l[:,:,None]/255); im[:,:,:3]=im[:,:,:3]*(1-k)+np.clip(t,0,255)*k; Image.fromarray(im.astype('uint8'),'RGBA').save(O+'ill-name.webp',quality=88,method=6)
put(L+'m-cert.webp','cert',1280)
for i in range(5,13): put(glob.glob(f'{S}/img/*XXXL_{i}.webp')[0],f'r-{i}',240,84)
subprocess.run(['ffmpeg','-v','error','-y','-i',V,'-an','-c:v','copy','-movflags','+faststart','../site/girl.mp4'],check=True)
put(L+'p-hero-poster.webp','girl',544)
im=Image.open(O+'hero-1.webp').convert('RGB'); im.crop((60,0,2400,1228)).resize((1200,630),Image.LANCZOS).save(O+'og.jpg',quality=86)
