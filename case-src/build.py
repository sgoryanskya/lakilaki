# python3 build.py [одним_файлом.html] -> ../case/index.html
import re,sys,base64,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
NAME='Имя Фамилия'; NAME_URL=''        # ЗАГЛУШКА: ваше имя и ссылка
ANG='Анжелика Фамилия'; ANG_URL=''     # ЗАГЛУШКА: фото с людьми и видео
TALK=''                                # ЗАГЛУШКА: ссылка на Telegram или почту для кнопки
who=lambda n,u: f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' if u else n
def T(s): return re.sub(r'(?<![\wа-яё])(в|и|а|с|к|у|о|на|не|по|от|до|за|из|для|или) (?=\S)',lambda m:m[1]+'\u00a0',s,flags=re.I).replace(' —','\u00a0—')
def o(n,w,x,y,r,v,k,c=''): return f'<div class="o {c}" data-v="{v}" style="--w:{w};--x:{x}rem;--y:{y}rem;--r:{r}deg;--n:{k}"><div><img src="img/{n}.webp" alt=""></div></div>'
def i(n): return f'<i><img src="img/{n}.webp" alt=""></i>'
def Q(s): return ' '.join(f'<span class="q">{x}</span>' for x in T(s).split(' '))
def P(w,n): return f'<span class="nb"><span class="q">{w}</span> {i(n)}</span>'
hub=open('../index.html').read(); g=re.search(r'<symbol id="fl-main".*?>(<g.*?</g>)</symbol>',hub,re.S)[1]; k=iter(range(9))
g=re.sub('<path ',lambda m:f'<path style="--i:{next(k)}" ',g)
def fw(x,y,s,r,c,d): return f'<svg class="fw" viewBox="20 26 923 923" aria-hidden="true" style="left:{x}%;top:{y}%;--s:{s}rem;--r:{r}deg;--c:{c};--d:{d}ms">{g}</svg>'
A,B,Cc='#FFBD98','#E8DAC8','#FFD6BF'
field=''.join(fw(*a) for a in [(77,62,62,8,A,0),(46,88,22,30,B,250),(97,16,30,50,B,350),(24,74,13,12,Cc,420),(57,30,12,40,Cc,500),(9,96,26,20,B,560),(39,62,8,55,A,640)])
IMG='{'+','.join(f'"{n}":"img/{n}.webp"' for n in 'card-xl cert-a card-b book lift book-in sign poster stand'.split())+'}'
css=open('style.css').read(); js=open('script.js').read()
page=f'''<!DOCTYPE html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Лаки Лаки: айдентика и сайт студии красоты</title><meta name="description" content="Кейс: логотип, фирменный стиль, печать, вывески и сайт студии красоты в Звенигороде."><meta property="og:type" content="article"><meta property="og:title" content="Название изменилось. Любовь к вам — нет"><meta property="og:description" content="Кейс Лаки Лаки: айдентика и сайт студии красоты"><meta property="og:url" content="https://sgoryanskya.github.io/lakilaki/case/"><meta property="og:image" content="https://sgoryanskya.github.io/lakilaki/case/img/og.jpg"><meta name="twitter:card" content="summary_large_image"><meta name="robots" content="noindex"><meta name="theme-color" content="#FBFAF8"><script>document.documentElement.classList.add('js')</script><style>
{css}</style></head><body>
<header class="cover"><div class="cover__i">{o('book-in',398,54,44,-13,'-26,46,-9',0)}{o('book',200,71,9,6,'34,-30,10',1)}{o('cert-b',90,66,15,-9,'-46,-20,-14',2)}{o('cert-a',90,58,58,-6,'-38,34,-16',3)}{o('card-b',90,108,60,-18,'44,26,20',4,'o--c')}{o('card-a',90,84,66,12,'10,58,14',5,'o--c')}
<h1><span><b style="--n:0">Название</b></span><span><b style="--n:1">изменилось.</b></span><span><b style="--n:2">Любовь</b></span><span><b style="--n:3">к&nbsp;вам&nbsp;— нет</b></span></h1><p>лаки лаки, студия красоты<br>Айдентика и&nbsp;сайт</p></div></header>
<main>
<section class="w task"><h2>{Q('Студия красоты')} {i('studio')} {Q('в Звенигороде взяла новое имя. И всё понадобилось сразу: логотип,')} {P('визитки,','card-a')} {P('сертификаты,','cert-a')} {P('брошюры,','book')} {P('штендер','stand-real')} {P('и&nbsp;сайт','site')}</h2><p>Июнь&nbsp;— август 2026</p></section>
<section><div class="w cam-h two"><h2>{T('Цвет уже стоял в зале')}</h2><p>{T('Розовые вельветовые кресла. Мы взяли их оттенок, сделали теплее, и он стал цветом бренда.')}</p></div>
<img class="still" src="img/studio.webp" alt="Зал студии: розовые вельветовые кресла">
<div class="cam"><div class="stage"><img id="hall" src="img/studio.webp" width="1280" height="854" alt="Зал студии: розовые вельветовые кресла"><img id="cord" src="img/cord.webp" width="1920" height="1280" alt=""><img id="cord2" src="img/cord2.webp" width="1920" height="1280" alt="">
<canvas id="wall" role="img" aria-label="Все носители в одном масштабе: визитки, сертификат, брошюра, таблички, афиша и штендер"></canvas>
<div class="say say--c" style="color:#fff" data-t=".215,.24,.268,.288">вельвет</div><div class="say say--c" data-t=".305,.33,.37,.39">персик</div>
<div class="say say--l" data-t=".545,.57,.63,.65"><h2>{T('Имя оставили именем')}</h2><p>{T('Логотип мягкий и простой: два одинаковых слова, без знака и украшений. Усложнять не стали намеренно.')}</p></div>
<div class="say say--l" data-t=".745,.77,.83,.85"><h2>{T('Всё из одного набора')}</h2><p>{T('Персик, крем, имя и цветок. Меняется только формат.')}</p></div>
<div class="say say--l" data-t=".94,.965,2,3"><h2>{T('От визитки до штендера')}</h2><p>{T('Масштаб настоящий: самая маленькая вещь 9 сантиметров, самая большая выше метра. Узнаются одинаково.')}</p></div></div></div></section>
<section class="w street"><img src="img/street.webp" alt="Настоящий штендер студии на улице вечером" loading="lazy"><div><h2>{T('Теперь это стоит на улице')}</h2><p>{T('Настоящий штендер студии. Под именем строка для тех, кто ходил сюда и раньше: «Название изменилось. Любовь к вам — нет».')}</p></div><img class="street__h" src="img/hand.webp" alt="Афиша с логотипом в руке" loading="lazy"></section>
<section class="fl"><div class="w"><h2>{T('Цветок в план не входил')}</h2><p>{T('Он появился в процессе, почти случайно, и остался. Нажмите, вырастет ещё один.')}</p></div>{field}<span></span></section>
<div class="where"><img src="img/fl-stand.webp" alt="Цветок вместо маркеров на штендере" loading="lazy"><img src="img/fl-card.webp" alt="Цветок на визитке" loading="lazy"><div><img src="img/story.webp" alt="Цветок в сторис со свободными окошками" loading="lazy"></div></div>
<section><div class="w face two"><h2>{T('У бренда появились лица')}</h2><p>{T('Портреты и ролик создала Анжелика с помощью нейросетей. Живая кожа, взгляд, характер.')}</p></div>
<div class="mos"><div><video src="girl.mp4" poster="img/girl.webp" muted loop playsinline preload="metadata" aria-label="Ролик: портрет девушки зимой"></video></div><div><img src="img/p-care-2.webp" alt="Портрет: уход за кожей" loading="lazy"></div><div><img src="img/p-pink-2.webp" alt="Портрет в розовом" loading="lazy"></div><div><img src="img/snow.webp" alt="Девушка в красном платье и снеговик" loading="lazy"></div></div></section>
<section><div class="w site-h two"><h2>{T('Сайт находят сами')}</h2><p>{T('Рекламы не было. Люди приходят, смотрят услуги и цены и переходят к записи.')}</p></div>
<div class="site"><div class="site__s"><div class="site__b"><div class="scr scr--d"><img src="img/site-d.webp" alt="Сайт Лаки Лаки на компьютере" loading="lazy" width="1440" height="4495"></div><div class="scr scr--m"><img src="img/site-m.webp" alt="Сайт Лаки Лаки на телефоне" loading="lazy" width="780" height="10120"></div></div></div></div></section>
<section class="w me"><h2>{T('Вы выбираете не только дизайн. Вы выбираете, с кем его создавать')}</h2><div class="two"><span></span><div><p>{T('Айдентика, сайт и автоматизация останутся у вас после проекта. А начнём мы с разговора: чем вы дорожите, за что вас любят и почему к вам возвращаются.')}</p><div class="me__a"><a class="btn" id="talk" href="{TALK or '#talk'}">Обсудить проект</a><a href="../site/">Посмотреть сайт студии</a></div></div></div></section>
</main><footer class="w cr"><div><span>Айдентика, дизайн, сайт</span>{who(NAME,NAME_URL)}</div><div><span>Фото с&nbsp;людьми и&nbsp;видео</span>{who(ANG,ANG_URL)}</div></footer>
<script>const IMG={IMG};{js}</script></body></html>'''
open('../case/index.html','w').write(page)
if len(sys.argv)>1:
    mt={'webp':'image/webp','woff2':'font/woff2','mp4':'video/mp4'}
    open(sys.argv[1],'w').write(re.sub(r'img/[\w-]+\.webp|VelaSans\.woff2|girl\.mp4',lambda m:f'data:{mt[m[0].rsplit(".",1)[1]]};base64,'+base64.b64encode(open('../case/'+m[0],'rb').read()).decode(),page).replace('../site/','https://sgoryanskya.github.io/lakilaki/site/'))
