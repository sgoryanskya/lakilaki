# python3 build.py -> ../site/index.html  (и standalone, если передан путь)
import json,re,sys,html,base64
from prices import P
E=html.escape
def T(s): # неразрывные пробелы: цены и короткие слова
    s=E(s,quote=False).replace(' ₽','\u00a0₽'); s=re.sub(r'(\d) (\d{3})',lambda m:m[1]+'\u00a0'+m[2],s)
    s=re.sub(r'(?<![\wа-яё])(в|и|с|к|у|о|на|не|по|от|до|за|из|для|или|мы) (?=\S)',lambda m:m[1]+'\u00a0',s,flags=re.I); return s.replace(' —','\u00a0—').replace(' ч ','\u00a0ч ').replace(' мин','\u00a0мин')
BOOK='https://n1121729.yclients.com/company/1034705/personal/menu?o='
fl=json.load(open('petals.json'))
FL='<svg viewBox="20 26 923 923" fill="currentColor" aria-hidden="true"><use href="#fl"/></svg>'
STAR='<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.2l2.9 6.3 6.9.8-5.1 4.7 1.4 6.8L12 17.4l-6.1 3.4 1.4-6.8L2.2 9.3l6.9-.8z"/></svg>'
logo=lambda: re.sub(r'fill="#222222"','fill="currentColor"',re.sub(r'<\?xml.*?\?>','',open('logo.svg').read())).replace('<svg ','<svg role="img" aria-label="лаки лаки" ',1)
def book(t='Записаться',c='ink'): return f'<a class="btn btn--{c}" href="{BOOK}" target="_blank" rel="noopener">{t}{FL}</a>'
# лепесток -> услуга, фото, кадр (смещение, масштаб), подпись
PET=[('brovi','Брови','s-brovi',837,1500,(.45,.30),1.12,(482,120)),('volosy','Волосы','s-volosy',928,1243,(.48,.42),1.0,(775,372)),('manikyur','Маникюр','s-manikyur',928,1160,(.5,.5),1.0,(190,372)),('resnicy','Ресницы','s-resnicy',928,1232,(.5,.5),1.0,(268,800)),('massazh','Массаж','s-massazh',928,1303,(.42,.36),1.45,(628,668))]
def petals():
    d='';g=''
    order=[0,1,4,3,2]
    for i,(q,(id,n,img,w,h,(fx,fy),z,(lx,ly))) in enumerate(zip(fl,PET)):
        x0,y0,x1,y1=q['box'];bw,bh=x1-x0+4,y1-y0+4;s=max(bw/w,bh/h)*z;W,H=w*s,h*s
        X=min(x0-2,max(x1+2-W,(x0+x1)/2-W*fx));Y=min(y0-2,max(y1+2-H,(y0+y1)/2-H*fy))
        d+=f'<clipPath id="c{i}"><path d="{q["d"]}"/></clipPath>'
        tw=len(n)*10.8+36
        g+=f'<a class="petal" style="--i:{order.index(i)}" href="#service" data-open="{id}"><g clip-path="url(#c{i})"><image href="img/{img}.webp" x="{X:.1f}" y="{Y:.1f}" width="{W:.1f}" height="{H:.1f}"/></g><g class="lab"><rect class="tag" x="{lx-tw/2:.1f}" y="{ly-21}" width="{tw:.1f}" height="42" rx="14" fill="#fff"/><text x="{lx}" y="{ly+6.5}" text-anchor="middle" fill="#161616">{n}</text></g></a>'
    return f'<svg viewBox="20 26 923 923" role="group" aria-label="Услуги студии"><defs>{d}</defs>{g}</svg>'
POS={'manikyur':'50% 60%','pedikyur':'40% 60%','resnicy':'55% 60%','volosy':'35% 40%','brovi':'45% 40%','depilyaciya':'50% 60%','massazh':'25% 40%','permanent':'50% 30%'}
def strip(): return ''.join(f'<button role="tab" id="t-{i}" data-id="{i}" aria-controls="p-{i}" aria-selected="{"true" if k==0 else "false"}" tabindex="{0 if k==0 else -1}" style="--p:{POS[i]}"><img src="img/s-{i}.webp" alt="" loading="lazy"><span>{T(n).replace(' / ','&nbsp;/ ')}</span></button>' for k,(n,i,_) in enumerate(P))
def price():
    o=''
    for k,(n,i,gs) in enumerate(P):
        c=0;g=''
        tot=sum(len(x[1]) for x in gs)
        for gr in gs:
            li='';first=c
            for it in gr[1]:
                nm,pr,tm,ds=it[:4];vs=it[4] if len(it)>4 else [];over=' over' if c>=8 and tot>10 else '';c+=1
                a,_,b=ds.partition('|')
                p=' · '.join(x for x in [f'<i>{T(tm)}</i>' if tm else '',T(a)] if x)
                li+=f'<li class="item{over}"><div class="item__a"><b>{T(nm)}</b><em>{T(pr)}</em></div>'+(f'<p>{p}</p>' if p else '')+(f'<details><summary>Подробнее</summary>{T(b)}</details>' if b else '')+('<div class="vars">'+''.join(f'<span>{T(x)}<b>{T(y)}</b></span>' for x,y in vs)+'</div>' if vs else '')+'</li>'
            note=f'<p class="grp__note">{T(gr[2])}</p>' if len(gr)>2 else ''
            g+=f'<div class="grp{" over" if first>=8 and tot>10 else ""}"><h4>{T(gr[0])}</h4>{note}<ul class="items">{li}</ul></div>'
        more=f'<button class="btn btn--white more">Показать все услуги: {tot}</button>' if tot>10 else ''
        o+=f'<div class="price" role="tabpanel" id="p-{i}" aria-labelledby="t-{i}"{" hidden" if k else ""}><div class="price__top"><h3>{T(n)}</h3>{book(c="peach")}</div><div class="price__b">{g}{more}</div></div>'
    return o
R=[('Варя','01.05','сегодня сходила в салон и мне очень сильно все понравилось. очень уютно, красиво, прям приятно находиться обслуживание супер (сразу предложили чай, кофе, воды) мастера аккуратные и внимательные, всё сделали идеально маникюр получился просто шикарный, даже лучше чем ожидала',[5,6]),
('Алина А.','12.05','Была у мастера Магдалены очень понравилось. Я делаю всегда аппаратный маникюр, сделала всё в лучшем виде. Были сломаны несколько ногтей, отремонтировали идеально. Нежная и приятный мастер. Спасибо.',[7]),
('Ольга','24.06','Хожу в этот салон почти год и очень довольна качеством маникюра, педикюра, сервисом. Благодарю мастера Веронику, которая делает восхитительное наращивание и коррекцию, дизайны. Маникюр всегда очень качественный, покрытие идеальное. Рекомендую студию, она лучшая в Звенигороде!',[]),
('Рамазанова а.','12.03','Очень стильный салон, приятные цены, качественные услуги, обходительные и профессиональные мастера! Вкусный кофе) Рекомендую)',[10]),
('Елизавета п.','23.07','Была сегодня в этом салоне впервые,начиная от прекрасного исполнения самого маникюра,заканчивая интерьером,обслуживанием,предложили чай кофе со сладостями,включили любимое кино,мне понравилось абсолютно всё,как прекрасно что в Звенигороде появилось место где можно не просто сделать качественный маникюр,но еще и провести время с удовольствием и комфортом❤️❤️❤️❤️',[]),
('Мария','18.07','Очень красивое место, предлагаю воду, чай, кофе. Маникюр и педикюр делают очень быстро. Возник вопрос с кутикулой - пригласили обратно, все скорректировали за 5 минут. Идеальное сочетание скорости и заботы о клиенте 💖',[12]),
('Светлана Чехова','29.09','Не первый раз посещаю этот салон, всегда очень довольна - и красивое пространство, и качество обслуживания, и работа мастера на высоте. Вкусный кофе, приятный персонал и прекрасный маникюр. Большое вам спасибо!',[9,8]),
('Мария','30.05','Чистый салон,современное оборудование,большой выбор цветов.Из минусов -парковка,не всегда найдётся место.По стойкости покрытия пока не могу сказать,позже дополню отзыв,но мастер приятный в общении и чувствуется уверенная рука.Мастер Вероника-ее советую однозначно.',[11])]
def reviews(): return ''.join(f'<article class="card{" card--p" if len(p)==1 else " card--pp" if p else ""}{" card--l" if len(t)>270 else ""}">'+(f'<div class="card__p">'+''.join(f'<img src="img/r-{x}.webp" alt="Фото из отзыва" loading="lazy">' for x in p)+'</div>' if p else '')+f'<div class="card__t"><div class="stars" role="img" aria-label="5 из 5">{STAR*5}</div><p>{E(t)}</p><footer><b>{n}</b><time>{d}</time></footer></div></article>' for n,d,t,p in R)
W=['Красный маникюр','Низкий пучок','Наращивание ресниц','Гладкие светлые волосы','Кофе в студии','Маникюр с втиркой','Кудри','Наращивание ресниц, крупно','Прямые волосы','Розовый маникюр']
F=[('Какие услуги вы предоставляете?','В Лаки Лаки можно сделать маникюр, педикюр, брови, ресницы, депиляцию и уходовые процедуры. Можно записаться на одну услугу или собрать несколько процедур в один визит.'),
('Есть ли у вас система лояльности?','Да, с каждого визита возвращаем 5% кэшбэком — он не сгорает и копится, пока вам удобно. Потратить можно на любую процедуру студии: кэшбэком оплачивается до 30% суммы визита. Баланс подскажет администратор при записи или во время визита'),
('Можно ли приобрести подарочный сертификат?','Да, в Лаки Лаки можно оформить подарочный сертификат на услуги студии. Это удобный подарок для тех, кому хочется подарить не вещь, а время для себя.'),
('Можно ли поблагодарить мастера чаевыми?','Да, если вам хочется поблагодарить мастера, можно оставить чаевые после процедуры. Администратор подскажет удобный способ.'),
('Есть ли у вас другие филиалы?','Сейчас Лаки Лаки — одна студия. Мы развиваем это пространство, чтобы сохранять качество, атмосферу и внимательное отношение к каждому гостю.'),
('Можно ли записаться сразу на несколько услуг?','Да, можно совместить несколько процедур в один визит: например, маникюр, педикюр, брови или ресницы. При записи администратор подберёт удобное время и мастеров.')]
META='Instagram принадлежит компании Meta, которая признана экстремистской и запрещена в РФ'
YM='https://yandex.ru/maps/org/laki_laki/65944339465/?ll=36.861191%2C55.728809&amp;z=16'
ARR=lambda d:f'<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{d}"/></svg>'
page=f'''<!DOCTYPE html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Лаки Лаки — салон студия красоты в Звенигороде</title>
<meta name="description" content="Маникюр, педикюр, брови, ресницы, стрижки, окрашивание волос, массаж и депиляция. Звенигород, ул. Московская 38.">
<meta name="robots" content="noindex"><meta name="theme-color" content="#FFBD98"><link rel="stylesheet" href="style.css"></head><body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><g id="fl">{"".join(f'<path d="{q["d"]}"/>' for q in fl)}</g></defs></svg>
<header class="top"><div class="wrap"><div class="top__in"><a class="top__logo" href="#top">{logo()}</a>
<nav aria-label="Разделы"><a href="#service">Услуги</a><a href="#about">О студии</a><a href="#reviews">Отзывы</a><a href="#contact">Контакты</a></nav>
<div class="top__info"><b>Звенигород, ул. Московская 38</b><span>время работы: 10.00 — 22.00</span></div>{book('Записаться онлайн','peach')}
<button class="burger" aria-label="Меню" aria-expanded="false"><i></i></button></div></div></header>
<main id="top">
<section class="hero"><div class="wrap"><div class="flower">{petals()}</div>
<div class="hero__txt"><h1>Студия красоты в&nbsp;Звенигороде</h1><div class="hero__act">{book()}<a class="btn btn--white" href="#service">Услуги и цены</a></div></div></div></section>
<section class="sec" id="service"><div class="wrap"><div class="svc__head"><h2>Услуги и цены</h2></div><div class="strip" role="tablist" aria-label="Направления">{strip()}</div>{price()}</div></section>
<section class="about" id="about"><div class="wrap about__g"><div><h2>Место, куда хочется возвращаться</h2><div class="about__t"><p>{T('лаки лаки — это место, где можно замедлиться и посвятить время себе. Мы создали студию, в которую приятно приходить: здесь спокойно, внимательно, аккуратно и без лишней суеты')}</p><p>{T('Мы помним ваши пожелания, бережно относимся к деталям и делаем так, чтобы каждый визит оставлял не только красивый результат, но и ощущение заботы')}</p></div></div><img class="about__cup" src="img/kofe.webp" alt="" loading="lazy" width="900" height="900"></div>
<div class="rail works" tabindex="0" role="region" aria-label="Работы студии">{"".join(f'<img src="img/w-{i+1}.webp" alt="{a}" loading="lazy">' for i,a in enumerate(W))}</div></section>
<section class="wrap perks" aria-label="Кэшбэк и сертификат"><div class="perk perk--a"><strong>5%</strong><div><h2>Возвращаем с&nbsp;каждого визита</h2><p>{T('Кэшбэк не сгорает и копится, пока вам удобно. Им оплачивается до 30% суммы визита на любую процедуру студии.')}</p></div></div>
<div class="perk perk--b"><img src="img/cert.webp" alt="Подарочный сертификат лаки лаки" loading="lazy"><div><h2>Подарочный сертификат</h2><p>{T('Для тех, кому хочется подарить не вещь, а время для себя.')}</p></div></div></section>
<section class="rev" id="reviews"><div class="wrap rev__h"><h2>Отзывы наших клиентов</h2><div class="rev__n"><button class="sq" aria-label="Предыдущий отзыв">{ARR('M12.5 4l-6 6 6 6')}</button><button class="sq" aria-label="Следующий отзыв">{ARR('M7.5 4l6 6-6 6')}</button><a class="btn btn--ink" href="{YM}" target="_blank" rel="noopener">Оставить отзыв{FL}</a></div></div><div class="rail" tabindex="0" role="region" aria-label="Отзывы">{reviews()}</div></section>
<section class="sec faq"><div class="wrap"><h2>Часто задаваемые вопросы</h2><div>{"".join(f'<details class="q"{" open" if i==0 else ""}><summary>{T(q)}<i>{FL}</i></summary><p>{T(a)}</p></details>' for i,(q,a) in enumerate(F))}</div></div></section>
<section class="con" id="contact"><div class="wrap con__g"><div class="con__c"><h2>Контакты</h2><dl><div><dt>Адрес</dt><dd>Звенигород, ул.&nbsp;Московская&nbsp;38</dd></div><div><dt>Часы работы</dt><dd>10.00–22.00</dd></div><div><dt>Телефон</dt><dd><a href="tel:+79156950303">+7 (915) 695-03-03</a></dd></div><div><dt>Соцсети</dt><dd><a class="soc" href="https://t.me/zvencitynails" target="_blank" rel="noopener">Telegram</a><a class="soc" href="https://www.instagram.com/lakilakiclub/" target="_blank" rel="noopener">Instagram</a></dd><small>{META}</small></div></dl>{book()}</div>
<div class="map"><a href="{YM}" target="_blank" rel="noopener">{FL}Открыть в&nbsp;Яндекс Картах</a><iframe title="Карта: Лаки Лаки, Звенигород, ул. Московская 38" loading="lazy" src="https://yandex.ru/map-widget/v1/?ll=36.861191%2C55.728809&amp;mode=search&amp;oid=65944339465&amp;ol=biz&amp;z=17"></iframe></div></div></section>
</main>
<footer class="foot"><div class="wrap"><div class="foot__logo">{logo()}</div><div class="foot__g"><div><b>Звенигород, ул. Московская 38</b><span>10.00–22.00</span><b style="margin-top:18px"><a href="tel:+79156950303">+7 (915) 695-03-03</a></b></div>
<nav aria-label="Разделы внизу"><a href="#service">Услуги</a><a href="#about">О студии</a><a href="#reviews">Отзывы</a><a href="#contact">Контакты</a></nav><nav aria-label="Соцсети"><a href="https://t.me/zvencitynails" target="_blank" rel="noopener">Telegram</a><a href="https://www.instagram.com/lakilakiclub/" target="_blank" rel="noopener">Instagram</a><small>{META}</small></nav></div>
<details><summary>Реквизиты</summary>Индивидуальный предприниматель Гут Михаил Соломонович<br>ИНН: 771671559794<br>ОГРНИП: 323774600408881</details>
<div class="foot__b"><span>© Все права защищены</span><a href="http://лаки-лаки.рф/privacy">Политика конфиденциальности</a><a href="https://лаки-лаки.рф/policy">Политика обработки персональных данных</a></div></div></footer>
<div class="bar">{book('Записаться онлайн')}</div>
<script src="script.js"></script></body></html>'''
css=open('style.css').read();js=open('script.js').read()
page=page.replace('<link rel="stylesheet" href="style.css">',f'<style>\n{css}</style>').replace('<script src="script.js"></script>',f'<script>\n{js}</script>')
open('../site/index.html','w').write(page)
if len(sys.argv)>1:
    mt={'webp':'image/webp','woff2':'font/woff2'};c={}
    def b(m): 
        f=m[0]; c.setdefault(f,f'data:{mt[f.rsplit(".",1)[1]]};base64,'+base64.b64encode(open('../site/'+f,'rb').read()).decode()); return c[f]
    open(sys.argv[1],'w').write(re.sub(r'img/[\w-]+\.webp|VelaSans\.woff2',b,page))
print('ok',len(page))
