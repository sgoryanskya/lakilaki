# python3 build.py -> index.html (первые экраны нового кейса)
import re
def T(s): return re.sub(r'(?<![\wа-яё])(в|и|а|с|к|у|о|на|не|по|от|до|за|из|для|или) (?=\S)',lambda m:m[1]+'\u00a0',s,flags=re.I).replace(' —','\u00a0—')
def o(n,w,x,y,r=0,c=''): return f'<div class="o {c}" style="--w:{w};--x:{x}rem;--y:{y}rem;--r:{r}deg"><img src="img/{n}.webp" alt=""></div>'
def i(n,c='sh'): return f'<i class="{c}"><img src="img/{n}.webp" alt=""></i>'
css=open('style.css').read()
page=f'''<!DOCTYPE html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Лаки Лаки: айдентика и сайт студии красоты</title><meta name="robots" content="noindex"><style>
{css}</style></head><body>
<header class="p cover">{o('book-in',420,58,38,-14)}{o('cert-b',200,60,-14,-10)}{o('book',200,82,12,7)}{o('cert-a',200,46,58,-6)}{o('card-b',90,102,50,-19,'o--c')}{o('card-a',90,79,63,13,'o--c')}{o('card-a',90,107,64,24,'o--c')}
<h1>Название<br>изменилось.<br>Любовь<br>к&nbsp;вам&nbsp;— нет</h1><p>лаки лаки, студия красоты<br>Айдентика и&nbsp;сайт</p></header>
<section class="p task"><h2>{T('Студия красоты')} {i('studio')} {T('в Звенигороде взяла новое имя.')} {T('И всё понадобилось сразу: логотип,')} <span class="nb">визитки, {i('card-a')}</span> <span class="nb">сертификаты, {i('cert-a')}</span> <span class="nb">брошюры, {i('book')}</span> <span class="nb">штендер {i('stand-real')}</span> <span class="nb">и&nbsp;сайт {i('site')}</span></h2><p>Июнь&nbsp;— август 2026</p></section>
<section class="p chair"><img src="img/studio.webp" alt="Зал студии: розовые вельветовые кресла"><div class="chair__t"><h2>{T('Цвет уже стоял в зале')}</h2><p>{T('Розовые вельветовые кресла. Мы взяли их оттенок, сделали теплее, и он стал персиком Лаки Лаки.')}</p></div>
<div class="pair"><img src="img/chair.webp" alt="Спинка кресла, розовый вельвет"><img src="img/card-a.webp" alt="Визитка в персиковом цвете"></div></section>
</body></html>'''
open('index.html','w').write(page)
import sys,base64
if len(sys.argv)>1:   # версия одним файлом
    mt={'webp':'image/webp','woff2':'font/woff2'}
    open(sys.argv[1],'w').write(re.sub(r'img/[\w-]+\.webp|VelaSans\.woff2',lambda m:f'data:{mt[m[0].rsplit(".",1)[1]]};base64,'+base64.b64encode(open(m[0],'rb').read()).decode(),page))
