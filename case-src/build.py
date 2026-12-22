# python3 build.py -> ../case/index.html
import re,html
NAME='Имя Фамилия'   # ЗАГЛУШКА: ваше имя и ссылка
NAME_URL=''
ANG='Анжелика Фамилия'; ANG_URL=''   # ЗАГЛУШКА: фото с людьми и видео
hub=open('../index.html').read()
SYM=re.findall(r'<symbol id="(fl-[^"]+)".*?</symbol>',hub,re.S); DEFS=''.join(re.findall(r'<symbol id="fl-[^"]+".*?</symbol>',hub,re.S))
def f(i): return f'<svg aria-hidden="true"><use href="#{i}"/></svg>'
logo=re.sub(r'fill="#222222"','fill="currentColor"',re.sub(r'<\?xml.*?\?>','',open('../site-src/logo.svg').read())).replace('<svg ','<svg role="img" aria-label="лаки лаки" ',1)
def T(s): return re.sub(r'(?<![\wа-яё])(в|и|а|с|к|у|о|на|не|по|от|до|за|из|для|или) (?=\S)',lambda m:m[1]+'\u00a0',s,flags=re.I).replace(' —','\u00a0—')
def img(n,alt='',c=''): return f'<img src="img/{n}.webp" alt="{alt}"{c} loading="lazy">'
def cap(h,t): return f'<div class="cap"><h2 class="rv">{T(h)}</h2><p class="lead rv" style="--i:1">{T(t)}</p></div>'
who=lambda n,u: f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' if u else n
TALK=''   # ЗАГЛУШКА: ссылка на Telegram или почту для кнопки «Обсудить проект»
ILL=['manikyur','kofe','strizhki','kosmetologiya','otzyvy','spa']
C=[('Крем','#F6F1EB','92%'),('Персик','#FFBD98','74%'),('Терракот','#C37448','54%'),('Какао','#35231A','38%')]
def fig(n,t,c): return f'<figure class="{c}">{img(n,t)}<figcaption>{T(t)}</figcaption></figure>'
css=open('style.css').read()
js='''const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}}),{threshold:.1});document.querySelectorAll('.rv').forEach(e=>io.observe(e));
const v=document.querySelector('video');new IntersectionObserver(([e])=>e.isIntersecting?v.play().catch(()=>{}):v.pause()).observe(v);'''
page=f'''<!DOCTYPE html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Лаки Лаки: айдентика и сайт студии красоты</title><meta name="description" content="Кейс: логотип, фирменный стиль, носители, сайт и дизайн-система для студии красоты в Звенигороде.">
<meta property="og:type" content="article"><meta property="og:title" content="Лаки Лаки: айдентика и сайт студии красоты"><meta property="og:description" content="Логотип, фирменный стиль, носители, сайт и дизайн-система"><meta property="og:url" content="https://sgoryanskya.github.io/lakilaki/case/"><meta property="og:image" content="https://sgoryanskya.github.io/lakilaki/case/img/og.jpg"><meta name="twitter:card" content="summary_large_image"><meta name="robots" content="noindex"><meta name="theme-color" content="#FFBD98"><script>document.documentElement.classList.add('js')</script><style>
{css}</style></head><body><svg width="0" height="0" style="position:absolute" aria-hidden="true">{DEFS}</svg>
<header class="p cover"><picture><source media="(max-width:760px)" srcset="img/r-coverm.webp"><img src="img/r-cover.webp" alt="Объёмный логотип лаки лаки и цветок на стене" fetchpriority="high"></picture><p>Айдентика и&nbsp;сайт</p><p>Студия красоты, Звенигород</p></header>
<section class="p idea"><h1 class="rv">{T('На маникюр приходят за результатом. Возвращаются за отношением.')}</h1>
<div class="idea__b"><p class="lead rv" style="--i:1">{T('В студии Лаки Лаки гостей знают по имени и угощают кофе. Задача была в том, чтобы это отношение чувствовалось ещё до первого визита.')}</p>
<dl class="rv" style="--i:2"><div><dt>Дизайн и иллюстрации</dt><dd>{who(NAME,NAME_URL)}</dd></div><div><dt>Фото с людьми и видео</dt><dd>{who(ANG,ANG_URL)}</dd></div></dl></div></section>
<section class="p form"><div class="form__i form__i--l"><div>{logo}</div><p>{T('Имя звучит дважды, как ласковое обращение. Линия ровная, концы круглые.')}</p></div>
<div class="form__i form__i--f"><div>{f('fl-main')}</div><p>{T('Пять мягких лепестков. Один знак на пакете, на чашке и на кнопке записи.')}</p></div>
<div class="form__i form__i--c"><div class="rv">{"".join(f'<i style="--c:{h};--h:{x};--k:{k}"></i>' for k,(n,h,x) in enumerate(C))}</div><p>{T('Крем, персик и какао. Тёплые, как свет в комнате, где вас ждут.')}</p></div></section>
{cap('Отношение, которое можно потрогать','Гость встречает бренд раньше, чем мастера: у двери, за чашкой кофе, с пакетом в руках.')}
<section class="p mos">{fig('r-sign','У двери','n')}{fig('r-cup','За кофе','w')}{fig('r-flat','У мастера','w')}{fig('r-bags','С собой','n')}{fig('r-care','На полке','t')}{fig('m-cards','На память','t')}{fig('m-aframe','На улице','t')}{fig('m-cert','В подарок','h')}{fig('m-book-open','На ресепшене','q')}{fig('m-qr','После визита','q')}</section>
{cap('Лица бренда','Тёплый свет, естественная кожа и характер. Фото с людьми и ролик создала Анжелика с помощью нейросетей.')}
<section class="p ph"><div>{img('p-pink-2')}</div><div><video src="girl.mp4" poster="img/p-hero-poster.webp" muted loop playsinline preload="metadata"></video></div><div>{img('p-care-2')}</div></section>
{cap('Сайт продолжает разговор','Выбрать услугу, увидеть цену, записаться. Остальное не отвлекает.')}
<section class="p full">{img('r-laptop','Сайт на ноутбуке')}</section><section class="p full">{img('r-phones','Сайт на телефоне: услуги, первый экран, цены')}</section>
{cap('Стиль, который живёт без дизайнера','Цвета, графика и шаблоны собраны на одной странице. Студия может сама делать посты, и они останутся в стиле.')}
<section class="p hub">{img('hub-graphics','Дизайн-система: графика и цвета')}{img('m-story-light','Сторис: свободные окошки')}{img('m-ba-cards','Пост: до и после')}</section>
<section class="p ill">{"".join(f'<div>{img("ill-"+i)}</div>' for i in ILL)}</section>
<section class="p me"><h2 class="rv">{T('Вы выбираете не только дизайн. Вы выбираете, с кем его создавать.')}</h2><div class="me__b"><p class="lead rv" style="--i:1">{T('Айдентика, сайт и автоматизация останутся у вас после проекта. А начнём мы с разговора: чем вы дорожите, за что вас любят и почему к вам возвращаются.')}</p><p class="lead rv" style="--i:2">{T('Из ваших ответов вырастает бренд, в котором вы узнаёте себя. Так тёплое отношение студии стало вывеской, чашкой кофе и сайтом.')}</p></div></section>
<section class="p end"><div class="f">{f('fl-main')}</div><h2>{T('Расскажите, за что любят вас')}</h2><div class="end__a"><a class="btn"{f' href="{TALK}" target="_blank" rel="noopener"' if TALK else ' href="#talk"'} id="talk">Обсудить проект</a><a class="btn btn--l" href="../site/">Сайт Лаки Лаки</a></div><div class="end__c s"><span>Дизайн и иллюстрации: {who(NAME,NAME_URL)}</span><span>Фото с людьми и видео: {who(ANG,ANG_URL)}</span></div></section>
<script>{js}</script></body></html>'''
open('../case/index.html','w').write(page)
import sys,base64
if len(sys.argv)>1:   # версия одним файлом
    mt={'mp4':'video/mp4','webp':'image/webp','woff2':'font/woff2'}
    b=lambda m:f'data:{mt[m[0].rsplit(".",1)[1]]};base64,'+base64.b64encode(open('../case/'+m[0],'rb').read()).decode()
    open(sys.argv[1],'w').write(re.sub(r'img/[\w-]+\.webp|VelaSans\.woff2|girl\.mp4',b,page).replace('../site/','https://sgoryanskya.github.io/lakilaki/site/')); print('ok',len(page))
