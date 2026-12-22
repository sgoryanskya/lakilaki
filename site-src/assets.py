# вынимает картинки и шрифт из хаба и со страницы на Тильде -> ../site
import re,json,base64,io,sys,glob
from PIL import Image,ImageOps
S=sys.argv[1]; O='../site/img/'
s=open('../index.html').read()
e=json.loads(re.search(r'<script[^>]*id="emb"[^>]*>(.*?)</script>',s,re.S)[1])
lib=lambda k:Image.open(io.BytesIO(base64.b64decode(e[k][1])))
til=lambda k:Image.open(glob.glob(f'{S}/img/tild{k}*')[0])
def put(im,n,w,q=82):
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save(O+n+'.webp',quality=q,method=6)
for n,k in dict(manikyur='p-milk-1',pedikyur='n-foam',resnicy='n-lash-1',volosy='n-hair-blond',brovi='n-brow-sun',depilyaciya='b-wax',massazh='b-massage-v',permanent='p-wine-2').items(): put(lib(f'img/{k}.webp'),'s-'+n,928)
put(lib('img/m-cert.webp'),'cert',1280); put(lib('img/d-field.webp'),'field',1650)
put(lib('ill/kofe.webp'),'kofe',900,88)
for i,k in enumerate(['6634-3464','6134-6464','3339-3364','6236-3562','3566-3366','3964-6230','6437-3132','3463-6436','6465-6234','6638-3135']): put(til(k).convert('RGB'),f'w-{i+1}',642,84)
for i in range(5,13):
    f=glob.glob(f'{S}/img/*XXXL_{i}.webp')[0]; put(Image.open(f).convert('RGB'),f'r-{i}',520)
for m in re.findall(r'@font-face\{font-family:"Vela Sans";src:url\(data:font/woff2;base64,([^)]+)\)',s)[:1]: open('../site/VelaSans.woff2','wb').write(base64.b64decode(m))
