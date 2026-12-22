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
dz=f'<div><dt>Дизайн и иллюстрации</dt><dd>{who(NAME,NAME_URL)}</dd></div>' if NAME else ''
C=[('Крем','#F6F1EB','96%',''),('Беж','#F0E7DB','78%',''),('Персик','#FFBD98','66%',''),('Мягкий персик','#FFC9AB','54%',''),('Какао','#35231A','46%','#FFFCF9'),('Терракот','#C37448','36%','#FFFCF9')]
ILL=['manikyur','kofe','kosmetologiya','strizhki','massazh','otzyvy','pedikyur','okrashivanie','brovi-resnicy','spa','depilyaciya','storis']
O_=[f(i) for i in SYM if i!='fl-main']; rows=''.join('<div>'+''.join(O_[a:b])+'</div>' for a,b in ((0,4),(4,9),(9,13)))
css=open('style.css').read()
js='''const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}}),{threshold:.1});document.querySelectorAll('.rv').forEach(e=>io.observe(e));
/* прокрутка экранов сайта внутри рамок */
const fit=()=>document.querySelectorAll('.run').forEach(i=>i.style.setProperty('--y',-(i.offsetHeight-i.parentElement.clientHeight)+'px'));addEventListener('load',fit);addEventListener('resize',fit);document.querySelectorAll('.run').forEach(i=>i.addEventListener('load',fit));fit();
const v=document.querySelector('video');new IntersectionObserver(([e])=>e.isIntersecting?v.play().catch(()=>{}):v.pause()).observe(v);'''
page=f'''<!DOCTYPE html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Лаки Лаки: айдентика и сайт студии красоты</title><meta name="description" content="Кейс: логотип, фирменный стиль, носители, сайт и дизайн-система для студии красоты в Звенигороде.">
<meta property="og:type" content="article"><meta property="og:title" content="Лаки Лаки: айдентика и сайт студии красоты"><meta property="og:description" content="Логотип, фирменный стиль, носители, сайт и дизайн-система"><meta property="og:url" content="https://sgoryanskya.github.io/lakilaki/case/"><meta property="og:image" content="https://sgoryanskya.github.io/lakilaki/case/img/og.jpg"><meta name="twitter:card" content="summary_large_image"><meta name="robots" content="noindex"><meta name="theme-color" content="#FFBD98"><script>document.documentElement.classList.add('js')</script><style>
{css}</style></head><body><svg width="0" height="0" style="position:absolute" aria-hidden="true">{DEFS}</svg>
<header class="p cover"><div class="lg">{logo}</div><div class="f f1">{f('fl-main')}</div><div class="f f2">{f('fl-main')}</div><div class="cover__a"><img src="img/cover.webp" alt=""></div><p>Айдентика<br>и&nbsp;сайт</p><p>Студия красоты<br>в&nbsp;Звенигороде</p></header>
<section class="p intro"><h1 class="rv">{T('Лаки Лаки — студия, где гостей знают по имени и угощают кофе. Нужен был стиль, в котором это тепло видно сразу.')}</h1>
<dl class="rv" style="--i:1"><div><dt>Что сделано</dt><dd>Логотип<br>Фирменный стиль<br>Носители<br>Сайт<br>Дизайн-система</dd></div>{dz}<div><dt>Фото с людьми и видео</dt><dd>{who(ANG,ANG_URL)}</dd></div></dl></section>
<section class="p logo"><div class="rv">{logo}</div><p class="s">{T('Ровная линия, круглые концы и спокойный ритм. Название повторяется, как ласковое обращение.')}</p></section>
<section class="p logos"><div>{logo}</div><div>{img('p-lips-1')}{logo}</div></section>
{cap('Цветок','Главный знак стиля: пять мягких лепестков. Ещё тринадцать цветов собираются в узоры для визиток, буклетов и сторис.')}
<section class="p fl"><div class="fl__a"><div>{f('fl-main')}</div></div><div class="fl__b">{rows}</div></section>
{cap('Цвет и шрифт','Кремовый фон даёт воздух, персик ведёт к главному. Основной шрифт — Vela Sans, мягкий и хорошо читаемый.')}
<section class="p col rv">{"".join(f'<div style="--c:{h};--h:{x};--k:{k}{";--t:"+t if t else ""}"><b>{n}</b><span>{h}</span></div>' for k,(n,h,x,t) in enumerate(C))}</section>
<section class="p type"><h2>Любовь к&nbsp;другим<br>начинается<br>с&nbsp;любви к&nbsp;себе</h2><ul><li>Vela Sans Regular</li><li style="font-weight:500">Vela Sans Medium</li></ul><div class="type__a" aria-hidden="true">Аа</div></section>
{cap('Носители','Визитка, сертификат, буклет с ценами, штендер у входа и табличка для отзывов говорят одним голосом.')}
<section class="p car"><figure class="a">{img('m-cards','Визитки')}</figure><figure class="b">{img('m-cert','Подарочный сертификат')}</figure><figure class="c">{img('m-book','Буклет')}</figure></section>
<section class="p car3"><figure>{img('m-aframe','Штендер у входа')}</figure><figure>{img('m-book-open','Буклет с ценами')}</figure><figure>{img('m-qr','Табличка для отзывов')}</figure></section>
{cap('Иллюстрации','Двенадцать объёмных предметов в цветах бренда: по одному на каждое направление и на важные мелочи вроде кофе.')}
<section class="p ill">{"".join(f'<div class="rv" style="--i:{k%4}">{img("ill-"+i)}</div>' for k,i in enumerate(ILL))}</section>
{cap('Фото','Тёплый свет, живая кожа и характер. Портреты и ролик для проекта создала Анжелика с помощью нейросетей.')}
<section class="p ph"><div>{img('p-pink-2')}</div><div class="arch"><video src="girl.mp4" poster="img/p-hero-poster.webp" muted loop playsinline preload="metadata"></video></div><div>{img('p-care-2')}</div><div>{img('p-milk-1')}</div><div>{img('n-hair-comb')}</div><div>{img('p-winter-2')}</div><div>{img('n-brow-sun')}</div></section>
{cap('Сайт','Коротко о главном: выбрать услугу, увидеть цену и записаться.')}
<section class="p desk"><div class="scr"><img class="run" style="--t:26s" src="img/scroll-d.webp" alt="Главная страница сайта"></div></section>
{cap('Сначала телефон','На сайт салона чаще заходят с телефона. Поэтому цены листаются пальцем, а кнопка записи всегда рядом.')}
<section class="p pho"><div class="ip"><img class="run" style="--t:24s" src="img/scroll-m.webp" alt="Прокрутка сайта на телефоне"></div><div class="ip">{img('s-m-serv','Услуги')}</div><div class="ip">{img('s-m-price','Цены')}</div><div class="ip">{img('s-m-fin','Запись')}</div></section>
<section class="p big">{img('s-price','Прайс на сайте')}</section>
{cap('Соцсети','Готовые шаблоны для свободных окошек, работ «до и после» и знакомства с мастером.')}
<section class="p soc">{img('m-story-light','Сторис: свободные окошки')}{img('m-ba-cards','Пост: до и после')}{img('m-master-l','Сторис: знакомство с мастером')}{img('m-story-dark','Сторис: тёмная версия')}</section>
{cap('Дизайн-система','Цвета, шрифты, графика и шаблоны собраны на одной странице. Студия может сама собрать пост в своём стиле и скачать всё нужное.')}
<section class="p hub">{img('hub-graphics','Раздел «Графика»')}{img('hub-photo','Раздел «Фото»')}</section>
<section class="p end"><div class="f">{f('fl-main')}</div><h2>Место, куда хочется возвращаться</h2><a class="btn" href="../site/">Посмотреть сайт</a><div class="end__c s">{f'<span>Дизайн и иллюстрации: {who(NAME,NAME_URL)}</span>' if NAME else '<span>Айдентика и сайт студии Лаки Лаки</span>'}<span>Фото с людьми и видео: {who(ANG,ANG_URL)}</span></div></section>
<script>{js}</script></body></html>'''
open('../case/index.html','w').write(page)
import sys,base64
if len(sys.argv)>1:   # версия одним файлом
    mt={'mp4':'video/mp4','webp':'image/webp','woff2':'font/woff2'}
    b=lambda m:f'data:{mt[m[0].rsplit(".",1)[1]]};base64,'+base64.b64encode(open('../case/'+m[0],'rb').read()).decode()
    open(sys.argv[1],'w').write(re.sub(r'img/[\w-]+\.webp|VelaSans\.woff2|girl\.mp4',b,page).replace('../site/','https://sgoryanskya.github.io/lakilaki/site/')); print('ok',len(page),len(SYM))
