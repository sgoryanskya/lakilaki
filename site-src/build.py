# python3 build.py -> ../site/index.html  (и standalone, если передан путь)
import json,re,sys,html,base64
from prices import P
E=html.escape
def T(s): # неразрывные пробелы: цены и короткие слова
    s=E(s,quote=False).replace(' ₽','\u00a0₽'); s=re.sub(r'(\d) (\d{3})',lambda m:m[1]+'\u00a0'+m[2],s)
    s=re.sub(r'(?<![\wа-яё])(в|и|а|с|к|у|о|на|не|по|от|до|за|из|для|или|мы) (?=\S)',lambda m:m[1]+'\u00a0',s,flags=re.I); s=re.sub(r'\d[\d\xa0]*–\d[\d\xa0]*(?:\xa0₽|\xa0мин)?',lambda m:f'<span class="nw">{m[0]}</span>',s); return s.replace(' —','\u00a0—').replace(' ч ','\u00a0ч ').replace(' мин','\u00a0мин')
BOOK='https://n1121729.yclients.com/company/1034705/personal/menu?o='
fl=json.load(open('petals.json'))
FL='<svg viewBox="20 26 923 923" fill="currentColor" aria-hidden="true"><use href="#fl"/></svg>'
STAR='<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.2l2.9 6.3 6.9.8-5.1 4.7 1.4 6.8L12 17.4l-6.1 3.4 1.4-6.8L2.2 9.3l6.9-.8z"/></svg>'
logo=lambda: re.sub(r'fill="#222222"','fill="currentColor"',re.sub(r'<\?xml.*?\?>','',open('logo.svg').read())).replace('<svg ','<svg role="img" aria-label="лаки лаки" ',1)
def book(t='Записаться',c='p'): return f'<a class="btn btn--{c}" href="{BOOK}" target="_blank" rel="noopener">{t}{FL}</a>'
CH='<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4.5 7.5l5.5 5.5 5.5-5.5"/></svg>'
POS={'manikyur':'50% 58%','pedikyur':'50% 78%','resnicy':'50% 62%','volosy':'50% 26%','brovi':'50% 30%','depilyaciya':'50% 62%','massazh':'60% 50%','permanent':'50% 62%'}
def tiles(): return ''.join(f'<a class="tile rv{" tile--w" if len(n)>14 else ""}" href="#price" data-id="{i}" style="--i:{k%4+k//4};--p:{POS[i]}"><span class="tile__c"><img src="img/s-{i}.webp" alt=""><span class="pill">{T(n)}{FL}</span></span></a>' for k,(n,i,_) in enumerate(P))
def tabs(): return ''.join(f'<button role="tab" id="t-{i}" data-id="{i}" aria-controls="p-{i}" aria-selected="{"true" if k==0 else "false"}" tabindex="{0 if k==0 else -1}">{T(n)}</button>' for k,(n,i,_) in enumerate(P))
def cnt(n): return f'{n} '+('услуга' if n%10==1 and n%100!=11 else 'услуги' if n%10 in(2,3,4) and n%100 not in(12,13,14) else 'услуг')
def N(s): # одно написание во всем прайсе
    for a,d in (('воск/пинцет','воск / пинцет'),('мытье','мытьё'),('отеков','отёков'),('и много другое','и многое другое'),('Air Touch','Air touch'),(' – ','–')): s=s.replace(a,d)
    return T(s.strip().rstrip('.'))
def price():
    o=''
    for k,(n,i,gs) in enumerate(P):
        tot=sum(len(x[1]) for x in gs);g=''
        for q,gr in enumerate(gs):
            li=''
            for it in gr[1]:
                nm,pr,tm,ds=it[:4];vs=it[4] if len(it)>4 else [];a,_,d=ds.partition('|')
                li+=f'<li class="item"><b>{N(nm)}</b><time>{T(tm)}</time><em>{N(pr)}</em>'+(f'<p class="s">{N(a)}</p>' if a else '')+(f'<details><summary>Подробнее</summary>{N(d)}</details>' if d else '')+('<div class="v">'+''.join(f'<div><span>{N(x[0].upper()+x[1:])}</span><span>{N(y)}</span></div>' for x,y in vs)+'</div>' if vs else '')+'</li>'
            note=f'<p class="s grp__n">{N(gr[2])}</p>' if len(gr)>2 else ''
            g+=f'<details class="grp"{" open" if q==0 or tot<=14 else ""}><summary>{T(gr[0])}<small>{cnt(len(gr[1]))}</small>{CH}</summary>{note}<ul class="items">{li}</ul></details>'
        o+=f'<div class="price" role="tabpanel" id="p-{i}" aria-labelledby="t-{i}"{" hidden" if k else ""}><div class="price__h"><h3>{T(n)}</h3>{book()}</div>{g}</div>'
    return o
R=[('Варя','01.05','сегодня сходила в салон и мне очень сильно все понравилось. очень уютно, красиво, прям приятно находиться обслуживание супер (сразу предложили чай, кофе, воды) мастера аккуратные и внимательные, всё сделали идеально маникюр получился просто шикарный, даже лучше чем ожидала',[5,6]),
('Алина А.','12.05','Была у мастера Магдалены очень понравилось. Я делаю всегда аппаратный маникюр, сделала всё в лучшем виде. Были сломаны несколько ногтей, отремонтировали идеально. Нежная и приятный мастер. Спасибо.',[7]),
('Ольга','24.06','Хожу в этот салон почти год и очень довольна качеством маникюра, педикюра, сервисом. Благодарю мастера Веронику, которая делает восхитительное наращивание и коррекцию, дизайны. Маникюр всегда очень качественный, покрытие идеальное. Рекомендую студию, она лучшая в Звенигороде!',[]),
('Рамазанова а.','12.03','Очень стильный салон, приятные цены, качественные услуги, обходительные и профессиональные мастера! Вкусный кофе) Рекомендую)',[10]),
('Елизавета п.','23.07','Была сегодня в этом салоне впервые,начиная от прекрасного исполнения самого маникюра,заканчивая интерьером,обслуживанием,предложили чай кофе со сладостями,включили любимое кино,мне понравилось абсолютно всё,как прекрасно что в Звенигороде появилось место где можно не просто сделать качественный маникюр,но еще и провести время с удовольствием и комфортом❤️❤️❤️❤️',[]),
('Мария','18.07','Очень красивое место, предлагаю воду, чай, кофе. Маникюр и педикюр делают очень быстро. Возник вопрос с кутикулой - пригласили обратно, все скорректировали за 5 минут. Идеальное сочетание скорости и заботы о клиенте 💖',[12]),
('Светлана Чехова','29.09','Не первый раз посещаю этот салон, всегда очень довольна - и красивое пространство, и качество обслуживания, и работа мастера на высоте. Вкусный кофе, приятный персонал и прекрасный маникюр. Большое вам спасибо!',[9,8]),
('Мария','30.05','Чистый салон,современное оборудование,большой выбор цветов.Из минусов -парковка,не всегда найдётся место.По стойкости покрытия пока не могу сказать,позже дополню отзыв,но мастер приятный в общении и чувствуется уверенная рука.Мастер Вероника-ее советую однозначно.',[11])]
def reviews(): return ''.join(f'<article class="card"><div class="card__h"><b>{n}</b><div class="stars" role="img" aria-label="5 из 5">{STAR*5}</div></div><p>{E(t)}</p><div class="card__f">'+''.join(f'<img src="img/r-{x}.webp" alt="Фото из отзыва" loading="lazy">' for x in p)+f'<time class="s">{d}</time></div></article>' for n,d,t,p in R)
G=['Молочный маникюр','Локоны','Винный маникюр и макияж','Медовая паста для шугаринга','Уход за лицом','Спа-педикюр','Оформление бровей','Укладка','Спа','Наращивание ресниц']
F=[('Какие услуги вы предоставляете?','В Лаки Лаки можно сделать маникюр, педикюр, брови, ресницы, депиляцию и уходовые процедуры. Можно записаться на одну услугу или собрать несколько процедур в один визит.'),
('Есть ли у вас система лояльности?','Да, с каждого визита возвращаем 5% кэшбэком — он не сгорает и копится, пока вам удобно. Потратить можно на любую процедуру студии: кэшбэком оплачивается до 30% суммы визита. Баланс подскажет администратор при записи или во время визита.'),
('Можно ли приобрести подарочный сертификат?','Да, в Лаки Лаки можно оформить подарочный сертификат на услуги студии. Это удобный подарок для тех, кому хочется подарить не вещь, а время для себя.'),
('Можно ли поблагодарить мастера чаевыми?','Да, если вам хочется поблагодарить мастера, можно оставить чаевые после процедуры. Администратор подскажет удобный способ.'),
('Есть ли у вас другие филиалы?','Сейчас Лаки Лаки — одна студия. Мы развиваем это пространство, чтобы сохранять качество, атмосферу и внимательное отношение к каждому гостю.'),
('Можно ли записаться сразу на несколько услуг?','Да, можно совместить несколько процедур в один визит: например, маникюр, педикюр, брови или ресницы. При записи администратор подберёт удобное время и мастеров.')]
META='Instagram принадлежит компании Meta, которая признана экстремистской и запрещена в РФ'
YM='https://yandex.ru/maps/org/laki_laki/65944339465/?ll=36.861191%2C55.728809&amp;z=16'
ARR=lambda d:f'<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{d}"/></svg>'
NAV='<a href="#service">Услуги</a><a href="#price">Цены</a><a href="#about">О студии</a><a href="#reviews">Отзывы</a><a href="#contact">Контакты</a>'
SOC='<a class="{c}" href="https://t.me/zvencitynails" target="_blank" rel="noopener">Telegram</a><a class="{c}" href="https://www.instagram.com/lakilakiclub/" target="_blank" rel="noopener">Instagram</a>'
def pic(k): return f'<picture{" class=on" if k==1 else ""}><source media="(max-width:860px)" srcset="img/hero-{k}m.webp"><img src="img/hero-{k}.webp" alt="" width="2400" height="1300" fetchpriority="{"high" if k==1 else "low"}"></picture>'
CARE=[('ill-name','Знаем вас по имени','Помним любимый оттенок, форму ногтей и пожелания с прошлого визита.'),
('ill-cup','Угощаем кофе','Чай, кофе, вода и сладости, пока мастер работает. Можно включить любимое кино.'),
('ill-spa','Всё за один визит','Маникюр, педикюр, брови или ресницы можно совместить в одной записи.')]
import urllib.parse as U
URL='https://sgoryanskya.github.io/lakilaki/site/'
ICON='data:image/svg+xml,'+U.quote('<svg xmlns="http://www.w3.org/2000/svg" viewBox="20 26 923 923" fill="#FF9E6B">'+''.join(f'<path d="{q["d"]}"/>' for q in fl)+'</svg>')
page=f'''<!DOCTYPE html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Лаки Лаки — салон студия красоты в Звенигороде</title>
<meta name="description" content="Маникюр, педикюр, брови, ресницы, стрижки, окрашивание волос, массаж и депиляция. Звенигород, ул. Московская 38.">
<meta property="og:type" content="website"><meta property="og:locale" content="ru_RU"><meta property="og:title" content="Лаки Лаки — студия красоты в Звенигороде"><meta property="og:description" content="Место, куда хочется возвращаться"><meta property="og:url" content="{URL}"><meta property="og:image" content="{URL}img/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{ICON}"><meta name="robots" content="noindex"><meta name="theme-color" content="#F6F1EB"><script>document.documentElement.classList.add('js')</script><link rel="stylesheet" href="style.css"></head><body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><g id="fl">{"".join(f'<path d="{q["d"]}"/>' for q in fl)}</g></defs></svg>
<header class="top"><div class="wrap top__in"><a class="top__logo" href="#top">{logo()}</a>
<nav aria-label="Разделы">{NAV}<div class="navi"><a href="tel:+79156950303">+7 (915) 695-03-03</a><br>Звенигород, ул. Московская 38<br>10.00–22.00</div></nav>
<div class="top__info">Звенигород, ул. Московская 38<span>10.00–22.00</span></div>{book('Записаться онлайн')}
<button class="burger" aria-label="Меню" aria-expanded="false"><i></i><i></i></button></div></header>
<main id="top">
<section class="hero"><div class="cover"><div class="cover__p">{pic(1)}<template>{"".join(pic(k) for k in range(2,4))}</template></div><div class="cover__fl">{FL}</div>
<div class="cover__t"><h1>Студия красоты в&nbsp;Звенигороде</h1><p class="lead">{T('Маникюр, волосы, брови, ресницы и массаж в одном месте')}</p><div class="act">{book()}<a class="btn btn--w" href="#service">Услуги и цены</a></div></div></div></section>
<section class="sec wrap" id="service"><div class="head"><h2 class="rv">Услуги</h2></div><div class="tiles">{tiles()}</div></section>
<section class="sec wrap" id="price"><div class="head"><h2 class="rv">Цены</h2></div><div class="pr"><div class="tabs" role="tablist" aria-label="Направления">{tabs()}</div><div class="sheet">{price()}</div></div></section>
<section class="sec" id="about"><div class="wrap"><div class="care__h"><h2 class="rv">Место, куда хочется возвращаться</h2><p class="lead rv" style="--i:1">{T('Сюда приходят за красивым результатом, а возвращаются за отношением. Здесь можно замедлиться, выдохнуть и посвятить пару часов себе.')}</p></div>
<div class="care__g">{"".join(f'<article class="care rv" style="--i:{k}"><h3>{T(h)}</h3><p>{T(t)}</p><img src="img/{i}.webp" alt="" width="900" height="900" loading="lazy"></article>' for k,(i,h,t) in enumerate(CARE))}</div></div></section>
<section class="mood" aria-label="Атмосфера"><div class="belt" role="region" aria-label="Фотографии"><div class="belt__t">{"".join(f'<div><img src="img/g-{i+1}.webp" alt="{a}" width="690" height="920" loading="lazy" draggable="false"></div>' for i,a in enumerate(G))}</div></div></section>
<section class="sec wrap perks" aria-label="Кэшбэк и сертификат"><div class="perk perk--a rv">{FL}<strong>5%</strong><div><h3>Возвращаем с&nbsp;каждого визита</h3><p>{T('Кэшбэк не сгорает и копится, пока вам удобно. Им оплачивается до 30% суммы визита на любую процедуру студии.')}</p></div></div>
<div class="perk perk--b rv" style="--i:1"><img src="img/cert.webp" alt="Подарочный сертификат лаки лаки" loading="lazy"><div><h3>Подарочный сертификат</h3><p>{T('Для тех, кому хочется подарить не вещь, а время для себя.')}</p></div></div></section>
<section class="sec" id="reviews"><div class="wrap head head--r"><h2 class="rv">Отзывы наших клиентов</h2><div class="nav"><button class="sq" aria-label="Предыдущий отзыв">{ARR('M12.5 4l-6 6 6 6')}</button><button class="sq" aria-label="Следующий отзыв">{ARR('M7.5 4l6 6-6 6')}</button><a class="btn btn--p" href="{YM}" target="_blank" rel="noopener">Оставить отзыв{FL}</a></div></div><div class="rail" tabindex="0" role="region" aria-label="Отзывы">{reviews()}</div></section>
<section class="sec wrap faq"><h2 class="rv">Частые вопросы</h2><div>{"".join(f'<details class="q"{" open" if i==0 else ""}><summary>{T(q)}<i>{FL}</i></summary><p>{T(a)}</p></details>' for i,(q,a) in enumerate(F))}</div></section>
<section class="sec wrap" id="contact"><div class="con"><div class="con__c"><h2>Контакты</h2><dl><div><dt>Адрес</dt><dd>Звенигород, ул.&nbsp;Московская&nbsp;38</dd></div><div><dt>Часы работы</dt><dd>10.00–22.00</dd></div><div><dt>Телефон</dt><dd><a href="tel:+79156950303">+7 (915) 695-03-03</a></dd></div><div><dt>Соцсети</dt><dd>{SOC.format(c='soc')}</dd><small class="meta s">{META}</small></div></dl>{book()}</div>
<div class="map"><a href="{YM}" target="_blank" rel="noopener">{FL}Открыть в&nbsp;Яндекс Картах</a><iframe title="Карта: Лаки Лаки, Звенигород, ул. Московская 38" loading="lazy" src="https://yandex.ru/map-widget/v1/?ll=36.861191%2C55.728809&amp;mode=search&amp;oid=65944339465&amp;ol=biz&amp;z=17"></iframe></div></div></section>
</main>
<footer class="foot"><div class="foot__in"><div class="foot__logo">{logo()}</div><div class="foot__g"><div class="foot__a"><b>Звенигород, ул.&nbsp;Московская&nbsp;38</b><span>10.00–22.00</span><b><a href="tel:+79156950303">+7 (915) 695-03-03</a></b></div>
<nav aria-label="Разделы внизу">{NAV}</nav><nav aria-label="Соцсети">{SOC.format(c='s-l')}<small class="meta">{META}</small></nav>
<div class="foot__r s">Индивидуальный предприниматель<br>Гут Михаил Соломонович<br>ИНН 771671559794<br>ОГРНИП 323774600408881</div></div>
<div class="foot__b s"><span>© Все права защищены</span><a href="http://лаки-лаки.рф/privacy">Политика конфиденциальности</a><a href="https://лаки-лаки.рф/policy">Политика обработки персональных данных</a></div></div></footer>
<section class="fin" aria-label="Запись"><div class="fin__in"><div class="fin__t"><h2 class="big">Ждём вас в&nbsp;гости</h2><p class="lead">Выберите удобное время онлайн</p>{book()}</div><div class="fin__v"><video src="girl.mp4" poster="img/girl.webp" width="544" height="720" muted loop playsinline preload="metadata" aria-hidden="true"></video></div></div></section>
<div class="bar">{book('Записаться онлайн')}</div>
<script src="script.js"></script></body></html>'''
css=open('style.css').read();js=open('script.js').read()
page=page.replace('<link rel="stylesheet" href="style.css">',f'<style>\n{css}</style>').replace('<script src="script.js"></script>',f'<script>\n{js}</script>')
open('../site/index.html','w').write(page)
if len(sys.argv)>1:
    mt={'mp4':'video/mp4','webp':'image/webp','woff2':'font/woff2'};c={}
    def b(m): 
        f=m[0]; c.setdefault(f,f'data:{mt[f.rsplit(".",1)[1]]};base64,'+base64.b64encode(open('../site/'+f,'rb').read()).decode()); return c[f]
    open(sys.argv[1],'w').write(re.sub(r'(?<!site/)img/[\w-]+\.webp|VelaSans\.woff2|girl\.mp4',b,page))
print('ok',len(page))
