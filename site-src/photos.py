# достаёт из хаба (../index.html) фото и иллюстрации для внутренних страниц: python3 photos.py
import base64,io,re
from PIL import Image
PHOTO='p-milk-1 p-milk-2 p-milk-3 p-milk-4 p-pink-3 p-retro-2 p-care-2 p-wine-2 b-feet b-massage-v s-nail-process s-spa-warm n-lash-2 n-hair-comb n-brow-gel n-brow-dark n-honey'.split()
ILL='manikyur pedikyur kosmetologiya strizhki brovi-resnicy'.split()
hub=open('../index.html').read()
def get(k):
    m=re.search(re.escape(f'"{k}.webp"')+r':\["image/webp","([A-Za-z0-9+/=]+)"',hub);return Image.open(io.BytesIO(base64.b64decode(m[1])))
for n in PHOTO:
    im=get('img/'+n).convert('RGB');W,H=im.size;h=min(H,round(W*5/4));y=round((H-h)*.35);im=im.crop((0,y,W,y+h))
    if im.width>900: im=im.resize((900,round(im.height*900/im.width)),Image.LANCZOS)
    im.save(f'../site/img/{n}.webp',quality=80,method=6)
for n in ILL: get('ill/'+n).convert('RGBA').resize((640,640),Image.LANCZOS).save(f'../site/img/ill-{n}.webp',quality=86,method=6)
