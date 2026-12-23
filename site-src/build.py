# python3 build.py                 -> ../site/**/index.html
# python3 build.py --preview DIR   -> копия для просмотра без сервера: ссылки ведут на index.html, карта заменена кнопкой
import hashlib,html,json,os,re,shutil,sys
import urllib.parse as U
from prices import P
from content import *
E=html.escape
def T(s): # неразрывные пробелы: цены и короткие слова
    s=E(s,quote=False).replace(' ₽','\u00a0₽'); s=re.sub(r'(\d) (\d{3})',lambda m:m[1]+'\u00a0'+m[2],s)
    s=re.sub(r'(?<![\wа-яё])(в|и|а|с|к|у|о|на|не|по|от|до|за|из|для|или|мы) (?=\S)',lambda m:m[1]+'\u00a0',s,flags=re.I); s=re.sub(r'\d[\d\xa0]*–\d[\d\xa0]*(?:\xa0₽|\xa0мин)?',lambda m:f'<span class="nw">{m[0]}</span>',s); return s.replace(' —','\u00a0—').replace(' ч ','\u00a0ч ').replace(' мин','\u00a0мин')
# в разметке все внутренние адреса начинаются с @/ (корень сайта); put() превращает их в относительные
BOOK='https://n1121729.yclients.com/company/1034705/personal/menu?o='
fl=json.load(open('petals.json'))
FL='<svg viewBox="20 26 923 923" fill="currentColor" aria-hidden="true"><use href="#fl"/></svg>'
STAR='<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.2l2.9 6.3 6.9.8-5.1 4.7 1.4 6.8L12 17.4l-6.1 3.4 1.4-6.8L2.2 9.3l6.9-.8z"/></svg>'
logo=lambda: re.sub(r'fill="#222222"','fill="currentColor"',re.sub(r'<\?xml.*?\?>','',open('logo.svg').read())).replace('<svg ','<svg role="img" aria-label="лаки лаки" ',1)
def book(t='Записаться',c='p'): return f'<a class="btn btn--{c}" href="{BOOK}" target="_blank" rel="noopener">{t}{FL}</a>'
CH='<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4.5 7.5l5.5 5.5 5.5-5.5"/></svg>'
POS={'manikyur':'50% 58%','pedikyur':'50% 78%','resnicy':'50% 62%','volosy':'50% 26%','brovi':'50% 30%','depilyaciya':'50% 62%','massazh':'60% 50%','permanent':'50% 62%'}
NAME={i:n for n,i,_ in P}
def tiles(skip=''): return ''.join(f'<a class="tile rv{" tile--w" if len(n)>14 else ""}" href="@/uslugi/{i}/" style="--i:{k%4+k//4};--p:{POS[i]}"><span class="tile__c"><img src="@/img/s-{i}.webp" alt=""><span class="pill">{T(n)}{FL}</span></span></a>' for k,(n,i,_) in enumerate(P) if i!=skip)
def tabs(): return ''.join(f'<button role="tab" id="t-{i}" data-id="{i}" aria-controls="p-{i}" aria-selected="{"true" if k==0 else "false"}" tabindex="{0 if k==0 else -1}">{T(n)}</button>' for k,(n,i,_) in enumerate(P))
def cnt(n): return f'{n} '+('услуга' if n%10==1 and n%100!=11 else 'услуги' if n%10 in(2,3,4) and n%100 not in(12,13,14) else 'услуг')
def N(s): # одно написание во всем прайсе
    for a,d in (('воск/пинцет','воск / пинцет'),('мытье','мытьё'),('отеков','отёков'),('и много другое','и многое другое'),('Air Touch','Air touch'),(' – ','–')): s=s.replace(a,d)
    return T(s.strip().rstrip('.'))

# --- прайс: числа и связь позиций со страницами услуг ---
IT={}
for _,i,gs in P:
    for g in gs:
        for it in g[1]:
            k=it[0];q=2
            while (i,k) in IT: k=f'{it[0]}#{q}';q+=1
            IT[i,k]=it
PAGE={(s['d'],k):s for s in S for k in [b for _,b in s.get('o',[])]+s.get('z',[])}
SV={s['s']:s for s in S}
href=lambda s: f'@/uslugi/{s["d"]}/{s["s"]}/'
def cost(p): # '1 500 – 2 000 ₽' -> (1500, True)
    return int(re.sub(r'\s','',re.search(r'\d[\d ]*',p)[0])),bool(re.search(r'от|–',p))
def mins(t): # 'от 1 ч 30 мин' -> (90, True)
    if not t: return 0,False
    if '–' in t: return int(re.match(r'\d+',t)[0]),True
    h=re.search(r'(\d+) ч',t);m=re.search(r'(\d+) мин',t);return (int(h[1])*60 if h else 0)+(int(m[1]) if m else 0),t.startswith('от')
rub=lambda n: f'{n:,}'.replace(',','\u00a0')+'\u00a0₽'
dur=lambda m: ' '.join(x for x in (f'{m//60}\u00a0ч' if m>=60 else '',f'{m%60}\u00a0мин' if m%60 else '') if x)
def low(s): # минимальная цена страницы услуги
    a=[]
    for k in [b for _,b in s.get('o',[])[:s.get('lo')]]+s.get('z',[]):
        it=IT[s['d'],k];v=it[4] if len(it)>4 else []
        a.append(cost(it[1]) if len(v)<2 else (min(cost(y)[0] for _,y in v),len({y for _,y in v})>1))
    m=min(x for x,_ in a);return ('от ' if len({x for x,_ in a})>1 or any(f for x,f in a if x==m) else '')+rub(m)
def group(i,gr,opened,seen):
    li=''
    for it in gr[1]:
        nm,pr,tm,ds=it[:4];vs=it[4] if len(it)>4 else [];a,_,d=ds.partition('|');k=nm;q=2
        while k in seen: k=f'{nm}#{q}';q+=1
        seen.add(k);s=PAGE.get((i,k));b=f'<a href="{href(s)}">{N(nm)}</a>' if s else N(nm)
        li+=f'<li class="item"><b>{b}</b><time>{T(tm)}</time><em>{N(pr)}</em>'+(f'<p class="s">{N(a)}</p>' if a else '')+(f'<details><summary>Подробнее</summary>{N(d)}</details>' if d else '')+('<div class="v">'+''.join(f'<div><span>{N(x[0].upper()+x[1:])}</span><span>{N(y)}</span></div>' for x,y in vs)+'</div>' if vs else '')+'</li>'
    note=f'<p class="s grp__n">{N(gr[2])}</p>' if len(gr)>2 else ''
    return f'<details class="grp"{" open" if opened else ""}><summary>{T(gr[0])}<small>{cnt(len(gr[1]))}</small>{CH}</summary>{note}<ul class="items">{li}</ul></details>'
def groups(i,gs):
    tot=sum(len(x[1]) for x in gs);seen=set();return ''.join(group(i,g,q==0 or tot<=14,seen) for q,g in enumerate(gs))
def price(): return ''.join(f'<div class="price" role="tabpanel" id="p-{i}" aria-labelledby="t-{i}"{" hidden" if k else ""}><div class="price__h"><h2 class="h3">{T(n)}</h2><a class="more" href="@/uslugi/{i}/">О направлении{GO}</a></div>{groups(i,gs)}</div>' for k,(n,i,gs) in enumerate(P))
R=[('Варя','01.05','сегодня сходила в салон и мне очень сильно все понравилось. очень уютно, красиво, прям приятно находиться обслуживание супер (сразу предложили чай, кофе, воды) мастера аккуратные и внимательные, всё сделали идеально маникюр получился просто шикарный, даже лучше чем ожидала',[5,6]),
('Алина А.','12.05','Была у мастера Магдалены очень понравилось. Я делаю всегда аппаратный маникюр, сделала всё в лучшем виде. Были сломаны несколько ногтей, отремонтировали идеально. Нежная и приятный мастер. Спасибо.',[7]),
('Ольга','24.06','Хожу в этот салон почти год и очень довольна качеством маникюра, педикюра, сервисом. Благодарю мастера Веронику, которая делает восхитительное наращивание и коррекцию, дизайны. Маникюр всегда очень качественный, покрытие идеальное. Рекомендую студию, она лучшая в Звенигороде!',[]),
('Рамазанова а.','12.03','Очень стильный салон, приятные цены, качественные услуги, обходительные и профессиональные мастера! Вкусный кофе) Рекомендую)',[10]),
('Елизавета п.','23.07','Была сегодня в этом салоне впервые,начиная от прекрасного исполнения самого маникюра,заканчивая интерьером,обслуживанием,предложили чай кофе со сладостями,включили любимое кино,мне понравилось абсолютно всё,как прекрасно что в Звенигороде появилось место где можно не просто сделать качественный маникюр,но еще и провести время с удовольствием и комфортом❤️❤️❤️❤️',[]),
('Мария','18.07','Очень красивое место, предлагаю воду, чай, кофе. Маникюр и педикюр делают очень быстро. Возник вопрос с кутикулой - пригласили обратно, все скорректировали за 5 минут. Идеальное сочетание скорости и заботы о клиенте 💖',[12]),
('Светлана Чехова','29.09','Не первый раз посещаю этот салон, всегда очень довольна - и красивое пространство, и качество обслуживания, и работа мастера на высоте. Вкусный кофе, приятный персонал и прекрасный маникюр. Большое вам спасибо!',[9,8]),
('Мария','30.05','Чистый салон,современное оборудование,большой выбор цветов.Из минусов -парковка,не всегда найдётся место.По стойкости покрытия пока не могу сказать,позже дополню отзыв,но мастер приятный в общении и чувствуется уверенная рука.Мастер Вероника-ее советую однозначно.',[11])]
def reviews(): return ''.join(f'<article class="card"><div class="card__h"><b>{n}</b><div class="stars" role="img" aria-label="5 из 5">{STAR*5}</div></div><p>{E(t)}</p><div class="card__f">'+''.join(f'<img src="@/img/r-{x}.webp" alt="Фото из отзыва" loading="lazy">' for x in p)+f'<time class="s">{d}</time></div></article>' for n,d,t,p in R)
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
GO='<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7.5 4.5l5.5 5.5-5.5 5.5"/></svg>'
MENU=[('uslugi/','Услуги и цены'),('sertifikaty/','Сертификаты'),('loyalnost/','Лояльность'),('zhurnal/','Журнал'),('o-studii/','О студии'),('kontakty/','Контакты')]
def nav(cur=''):
    o=''
    for u,n in MENU:
        a=f'<a href="@/{u}"{" aria-current=page" if u==cur else " class=on" if cur.startswith(u) else ""}>{n}</a>'
        o+=f'<div class="dd">{a}<div class="dd__m">{"".join(f"""<a href="@/uslugi/{i}/">{T(k)}</a>""" for k,i,_ in P)}</div></div>' if u=='uslugi/' else a
    return o
SOC='<a class="{c}" href="https://t.me/zvencitynails" target="_blank" rel="noopener">Telegram</a><a class="{c}" href="https://www.instagram.com/lakilakiclub/" target="_blank" rel="noopener">Instagram</a>'
def pic(k): return f'<picture{" class=on" if k==1 else ""}><source media="(max-width:860px)" srcset="@/img/hero-{k}m.webp"><img src="@/img/hero-{k}.webp" alt="" width="2400" height="1300" fetchpriority="{"high" if k==1 else "low"}"></picture>'
CARE=[('ill-name','Знаем вас по имени','Помним любимый оттенок, форму ногтей и пожелания с прошлого визита.'),
('ill-cup','Угощаем кофе','Чай, кофе, вода и сладости, пока мастер работает. Можно включить любимое кино.'),
('ill-spa','Всё за один визит','Маникюр, педикюр, брови или ресницы можно совместить в одной записи.')]
URL='https://sgoryanskya.github.io/lakilaki/site/'
ICON='data:image/svg+xml,'+U.quote('<svg xmlns="http://www.w3.org/2000/svg" viewBox="20 26 923 923" fill="#FF9E6B">'+''.join(f'<path d="{q["d"]}"/>' for q in fl)+'</svg>')

# --- блоки ---
def faq(q,t='Частые вопросы',op=True): return f'<section class="sec wrap faq"><h2 class="rv">{t}</h2><div>{"".join(f"""<details class="q"{" open" if op and i==0 else ""}><summary>{T(a)}<i>{FL}</i></summary><p>{T(b)}</p></details>""" for i,(a,b) in enumerate(q))}</div></section>'
def crumbs(*a): return '<nav class="crumbs s" aria-label="Путь"><a href="@/">Главная</a>'+''.join(f'<a href="@/{u}">{T(n)}</a>' for n,u in a[:-1])+f'<span aria-current="page">{T(a[-1][0])}</span></nav>'
def ill(k): return k.startswith('ill-')
def ph(k,pos='50% 50%',eager=False,cls='ph'): return f'<div class="{cls}{" ph--ill" if ill(k) else ""}"><img src="@/img/{k}.webp" alt="" style="object-position:{pos}"{" fetchpriority=high" if eager else " loading=lazy"}></div>'
def banner(cr,h,lead,img,act,pos='50% 40%'): return f'<section class="ban"><div class="ban__in"><div class="ban__t">{cr}<h1>{T(h)}</h1><p class="lead">{T(lead)}</p><div class="act">{act}</div></div>{ph(img,pos,True,"ban__p")}</div></section>'
def steps(a,cls=''): return f'<ol class="steps {cls}">'+''.join(f'<li class="rv" style="--i:{k}"><h3>{T(h)}</h3><p>{T(t)}</p></li>' for k,(h,t) in enumerate(a))+'</ol>'
def row(s): return f'<a class="row" href="{href(s)}"><b>{T(s["t"])}</b><span class="s">{T(s["l"])}</span><em>{low(s)}</em><i>{GO}</i></a>'
def rows(a): return '<div class="rows">'+''.join(map(row,a))+'</div>'
def dirs(skip=''): return f'<section class="sec wrap" aria-label="Другие направления"><div class="head"><h2 class="rv">Другие направления</h2></div><div class="chips">{"".join(f"""<a href="@/uslugi/{i}/"><img src="@/img/s-{i}.webp" alt="" loading="lazy" style="object-position:{POS[i]}">{T(n)}</a>""" for n,i,_ in P if i!=skip)}</div></section>'
def post(p,k=0,h='h3'): return f'<a class="post rv" style="--i:{k}" href="@/zhurnal/{p["s"]}/">{ph(p["img"])}<small>{p["r"]}</small><{h} class="h3">{T(p["t"])}</{h}><p>{T(p["a"])}</p></a>'
FIN=f'<section class="fin" aria-label="Запись"><div class="fin__in"><div class="fin__t"><h2 class="big">Ждём вас в&nbsp;гости</h2><p class="lead">Выберите удобное время онлайн</p>{book()}</div><div class="fin__v"><video src="@/girl.mp4" poster="@/img/girl.webp" width="544" height="720" muted loop playsinline preload="metadata" aria-hidden="true"></video></div></div></section>'
PERKS=f'''<section class="sec wrap perks" aria-label="Кэшбэк и сертификат"><a class="perk perk--a rv" href="@/loyalnost/">{FL}<strong>5%</strong><div><h3>Возвращаем с&nbsp;каждого визита</h3><p>{T('Кэшбэк не сгорает и копится, пока вам удобно. Им оплачивается до 30% суммы визита на любую процедуру студии.')}</p><span class="more">Как это работает{GO}</span></div></a>
<a class="perk perk--b rv" style="--i:1" href="@/sertifikaty/"><img src="@/img/cert.webp" alt="Подарочный сертификат лаки лаки" loading="lazy"><div><h3>Подарочный сертификат</h3><p>{T('Для тех, кому хочется подарить не вещь, а время для себя.')}</p><span class="more">Подробнее{GO}</span></div></a></section>'''
REV=f'''<section class="sec" id="reviews"><div class="wrap head head--r"><h2 class="rv">Отзывы наших клиентов</h2><div class="nav"><button class="sq" aria-label="Предыдущий отзыв">{ARR('M12.5 4l-6 6 6 6')}</button><button class="sq" aria-label="Следующий отзыв">{ARR('M7.5 4l6 6-6 6')}</button><a class="btn btn--p" href="{YM}" target="_blank" rel="noopener">Оставить отзыв{FL}</a></div></div><div class="rail" tabindex="0" role="region" aria-label="Отзывы">{reviews()}</div></section>'''
BELT=f'<section class="mood" aria-label="Атмосфера"><div class="belt" role="region" aria-label="Фотографии"><div class="belt__t">{"".join(f"""<div><img src="@/img/g-{i+1}.webp" alt="{a}" width="690" height="920" loading="lazy" draggable="false"></div>""" for i,a in enumerate(G))}</div></div></section>'
TG='https://t.me/zvencitynails';TEL='<a href="tel:+79156950303">+7 (915) 695-03-03</a>'
def contacts(h='h2'): return f'''<div class="con"><div class="con__c"><{h} class="h2">Контакты</{h}><dl><div><dt>Адрес</dt><dd>Звенигород, ул.&nbsp;Московская&nbsp;38, 3&nbsp;этаж</dd></div><div><dt>Часы работы</dt><dd>10.00–22.00</dd></div><div><dt>Телефон</dt><dd>{TEL}</dd></div><div><dt>Соцсети</dt><dd>{SOC.format(c='soc')}</dd><small class="meta s">{META}</small></div></dl>{book()}</div>
<div class="map"><a href="{YM}" target="_blank" rel="noopener">{FL}Открыть в&nbsp;Яндекс Картах</a><iframe title="Карта: Лаки Лаки, Звенигород, ул. Московская 38" loading="lazy" src="https://yandex.ru/map-widget/v1/?ll=36.861191%2C55.728809&amp;mode=search&amp;oid=65944339465&amp;ol=biz&amp;z=17"></iframe></div></div>'''

# --- подбор услуги ---
def opt(kind,name,val,label,sub,p,f,t,tf,on=False,tail='',cls=''): return f'<label class="opt {cls}"><input type="{kind}" name="{name}" value="{val}" data-p="{p}" data-f="{int(f)}" data-t="{t}" data-tf="{int(tf)}"{" checked" if on else ""}><i></i><span><b>{label}</b>{f"<small>{sub}</small>" if sub else ""}</span><em>{tail}</em></label>'
def config(s):
    d=s['d'];o='';subs='';tot=(0,False);tm=(0,False)
    if 'z' in s:
        gs=s.get('zg',[('Зоны',len(s['z']))]);n=0;c=0
        for gn,q in gs:
            o+=f'<fieldset><legend>{gn}</legend><div class="opts opts--z">'
            for k in s['z'][n:n+q]:
                it=IT[d,k]
                for z in it[0].split(' / '):
                    o+=opt('checkbox','z',c,N(z[0].upper()+z[1:]),'',*cost(it[1]),*mins(it[2]),on=c==0,tail=N(it[1]))
                    if c==0: tot,tm=cost(it[1]),mins(it[2])
                    c+=1
            o+='</div></fieldset>';n+=q
    else:
        one=len(s['o'])==1;o+=f'<fieldset{" hidden" if one else ""}><legend>Вариант</legend><div class="opts">'
        for c,(lb,k) in enumerate(s['o']):
            it=IT[d,k];p,f=cost(it[1]);t,tf=mins(it[2]);v=it[4] if len(it)>4 else []
            if len(v)==1: v=[('мастер студии',it[1])]+v
            o+=opt('radio','o',c,N(lb or it[0]),N(it[3].partition('|')[0]) if not one else '',p,f,t,tf,c==0,N(it[1]))
            if v: subs+=f'<fieldset class="sub" data-for="{c}"{" hidden" if c else ""}><legend>{"Мастер" if "мастер" in v[0][0] else "Длина волос" if d=="volosy" else "Покрытие"}</legend><div class="seg">'+''.join(f'<label><input type="radio" name="v{c}" value="{q}" data-p="{cost(y)[0]}" data-f="{int(cost(y)[1])}"{" checked" if q==0 else ""}><span>{N(x[0].upper()+x[1:] if x.islower() else x)}</span></label>' for q,(x,y) in enumerate(v))+'</div></fieldset>'
            if c==0: tot=cost(v[0][1]) if v else (p,f);tm=(t,tf)
        o+='</div></fieldset>'+subs
    if s['x']:
        o+='<fieldset><legend>Добавить к визиту</legend><div class="opts">'
        for c,k in enumerate(s['x']):
            it=IT[d,k];p,f=cost(it[1]);sub=''
            if k=='Снятие гель-лака': f=False # вместе с основной услугой цена фиксированная
            o+=opt('checkbox','x',c,N(it[0]),sub,p,f,*mins(it[2]),tail='+\u00a0'+(N(it[1]) if k!='Снятие гель-лака' else rub(p)))
        o+='</div></fieldset>'
    pr=lambda a: ('от ' if a[1] else '')+rub(a[0])
    return f'''<form class="cfg" autocomplete="off">{o}<div class="sum"><div class="sum__v"><output class="sum__p" aria-live="polite">{pr(tot)}</output><span class="sum__t s"{"" if tm[0] else " hidden"}>{('от ' if tm[1] else '')+dur(tm[0]) if tm[0] else ''}</span></div>{book()}</div><p class="s">{T('Это предварительный расчёт. Услуги и время вы выберете в форме записи, итоговую стоимость подтвердит администратор или мастер.')}</p></form>'''

# --- оболочка и запись страниц ---
PREV=sys.argv[2] if len(sys.argv)>2 and sys.argv[1]=='--preview' else ''
OUT=PREV or '../site'
ver=lambda f: hashlib.md5(open(f,'rb').read()).hexdigest()[:8]
PAGES=[]
def put(path,title,desc,body,cur='',fin=False,og='og.jpg',cls=''):
    home='#top' if not path else '@/'
    h=f'''<!DOCTYPE html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta property="og:type" content="website"><meta property="og:locale" content="ru_RU"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{URL}{path}"><meta property="og:image" content="{URL}img/{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{URL}{path}"><link rel="icon" href="{ICON}"><meta name="robots" content="noindex"><meta name="theme-color" content="#F6F1EB"><script>document.documentElement.classList.add('js')</script><link rel="stylesheet" href="@/style.css?v={ver('style.css')}"></head><body{f' class="{cls}"' if cls else ''}>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><g id="fl">{"".join(f'<path d="{q["d"]}"/>' for q in fl)}</g></defs></svg>
<header class="top"><div class="wrap top__in"><a class="top__logo" href="{home}">{logo()}</a>
<nav aria-label="Разделы">{nav(cur or path)}<div class="navi">{TEL}<br>Звенигород, ул. Московская 38<br>10.00–22.00</div></nav>
<div class="top__info">Звенигород, ул. Московская 38<span>10.00–22.00</span></div>{book('Записаться онлайн')}
<button class="burger" aria-label="Меню" aria-expanded="false"><i></i><i></i></button></div></header>
<main id="top">
{body}
</main>
<footer class="foot"><div class="foot__in"><div class="foot__logo">{logo()}</div><div class="foot__g"><div class="foot__a"><b>Звенигород, ул.&nbsp;Московская&nbsp;38</b><span>10.00–22.00</span><b>{TEL}</b></div>
<nav aria-label="Разделы внизу">{"".join(f'<a href="@/{u}">{n}</a>' for u,n in MENU)}</nav><nav aria-label="Направления">{"".join(f'<a href="@/uslugi/{i}/">{T(n)}</a>' for n,i,_ in P)}</nav><nav aria-label="Соцсети">{SOC.format(c='s-l')}<small class="meta">{META}</small></nav>
<div class="foot__r s">Индивидуальный предприниматель<br>Гут Михаил Соломонович<br>ИНН 771671559794<br>ОГРНИП 323774600408881</div></div>
<div class="foot__b s"><span>© Все права защищены</span><a href="http://лаки-лаки.рф/privacy">Политика конфиденциальности</a><a href="https://лаки-лаки.рф/policy">Политика обработки персональных данных</a></div></div></footer>
{FIN if fin else ''}
<div class="bar">{book('Записаться онлайн')}</div>
<script src="@/script.js?v={ver('script.js')}"></script></body></html>'''
    if PREV:
        h=re.sub(r'<iframe.*?</iframe>','',h)
        if not path: h=h.replace('</title>','</title><meta name="claude:search" content="Многостраничный сайт студии красоты Лаки Лаки в Звенигороде: услуги и цены с поиском, страницы процедур с расчётом стоимости, сертификаты, кэшбэк, журнал и контакты. Тёплая персиковая палитра, крупные фото.">',1)
    up='../'*path.count('/')
    def link(m):
        u,a=m[1],m[2] or ''
        if PREV and (not u or u.endswith('/')): u+='index.html'
        return '"'+((up+u) or './')+a+'"'
    h=re.sub(r'"@/([^"#]*)(#[^"]*)?"',link,h);assert '@/' not in h,path
    os.makedirs(f'{OUT}/{path}',exist_ok=True);open(f'{OUT}/{path}index.html','w').write(h);PAGES.append(path)

# --- главная ---
CARE_H=f'<div class="care__h"><h2 class="rv">Место, куда хочется возвращаться</h2><p class="lead rv" style="--i:1">{T("Сюда приходят за красивым результатом, а возвращаются за отношением. Здесь можно замедлиться, выдохнуть и посвятить пару часов себе.")}</p></div>'
def care(a): return ''.join(f'<article class="care rv" style="--i:{k}"><h3>{T(h)}</h3><p>{T(t)}</p><img src="@/img/{i}.webp" alt="" width="900" height="900" loading="lazy"></article>' for k,(i,h,t) in enumerate(a))
put('','Лаки Лаки — салон студия красоты в Звенигороде','Маникюр, педикюр, брови, ресницы, стрижки, окрашивание волос, массаж и депиляция. Звенигород, ул. Московская 38.',f'''<section class="hero"><div class="cover"><div class="cover__p">{pic(1)}<template>{"".join(pic(k) for k in range(2,4))}</template></div><div class="cover__fl">{FL}</div>
<div class="cover__t"><h1>Студия красоты в&nbsp;Звенигороде</h1><p class="lead">{T('Маникюр, волосы, брови, ресницы и массаж в одном месте')}</p><div class="act">{book()}<a class="btn btn--w" href="@/uslugi/">Услуги и цены</a></div></div></div></section>
<section class="sec wrap" id="service"><div class="head"><h2 class="rv">Услуги</h2></div><div class="tiles">{tiles()}</div></section>
<section class="sec wrap" id="price"><div class="head"><h2 class="rv">Цены на основные услуги</h2><a class="btn btn--w" href="@/uslugi/">Весь прайс</a></div>{rows([SV[k] for k in TOP])}</section>
<section class="sec" id="about"><div class="wrap">{CARE_H}<div class="care__g">{care(CARE)}</div><a class="btn btn--w about__b" href="@/o-studii/">Больше о студии</a></div></section>
{BELT}{PERKS}
<section class="sec wrap" id="journal"><div class="head"><h2 class="rv">Журнал</h2><a class="btn btn--w" href="@/zhurnal/">Все статьи</a></div><div class="posts posts--h">{"".join(post(p,k) for k,p in enumerate(POSTS[:3]))}</div></section>
{REV}{faq(F)}
<section class="sec wrap" id="contact">{contacts()}</section>''',fin=True)

# --- услуги и цены ---
IC='<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="9" cy="9" r="5.5"/><path d="M13.2 13.2L17 17"/></svg>'
put('uslugi/','Услуги и цены — Лаки Лаки, Звенигород','Полный прайс студии красоты Лаки Лаки: маникюр, педикюр, ресницы, волосы, брови, депиляция, массаж, перманентный макияж.',f'''<section class="wrap ph1">{crumbs(('Услуги и цены',''))}<div class="ph1__r"><h1>Услуги и&nbsp;цены</h1><label class="find">{IC}<input type="search" id="find" placeholder="Найти услугу" aria-label="Найти услугу" autocomplete="off"></label></div></section>
<section class="wrap" id="price"><div class="pr"><div class="tabs" role="tablist" aria-label="Направления">{tabs()}</div><div class="sheet"><p class="none" hidden>{T('Ничего не нашлось. Попробуйте другое слово или позвоните нам:')} {TEL}</p>{price()}</div></div></section>
<section class="sec wrap"><div class="head"><h2 class="rv">Направления</h2></div><div class="tiles">{tiles()}</div></section>''')

# --- направления и услуги ---
for n,i,gs in P:
    D=DIRS[i];mine=[s for s in S if s['d']==i]
    put(f'uslugi/{i}/',f'{n} в Звенигороде: цены и запись — Лаки Лаки',D['lead'],f'''{banner(crumbs(('Услуги','uslugi/'),(n,'')),n,D['lead'],'s-'+i,book()+f'<a class="btn btn--w" href="#price">Цены</a>',POS[i])}
<section class="sec sec--s wrap"><div class="head"><h2 class="rv">Процедуры</h2></div>{rows(mine)}</section>
<section class="sec wrap two"><div class="rv"><h2>О процедуре</h2><p class="lead">{T(D['about'])}</p></div><div class="rv" style="--i:1"><h2>Что важно</h2><p class="lead">{T(D['feat'])}</p></div></section>
<section class="sec wrap" id="price"><div class="head"><h2 class="rv">Все цены</h2></div><div class="sheet">{groups(i,gs)}</div></section>
{faq(D['faq'])}{dirs(i)}''')
    for s in mine:
        rest=[x for x in mine if x is not s];pos=[p for p in POSTS if p['sv']==s['s']]
        put(f'uslugi/{i}/{s["s"]}/',f'{s["t"]} в Звенигороде — Лаки Лаки',s['l'],f'''<section class="wrap ph1">{crumbs(('Услуги','uslugi/'),(n,f'uslugi/{i}/'),(s['t'],''))}<div class="sv">{ph(s['img'],'50% 40%',True,'sv__p')}<div class="sv__c"><h1 class="h2">{T(s['t'])}</h1><p class="lead">{T(s['l'])}</p>{config(s)}</div></div></section>
<section class="sec wrap"><div class="head"><h2 class="rv">Как проходит</h2></div><ol class="steps">{"".join(f'<li class="rv" style="--i:{k}"><p>{T(x)}</p></li>' for k,x in enumerate(s['st']))}</ol></section>
<section class="sec wrap tips"><h2 class="rv">Уход после</h2><ul class="tips__l">{"".join(f'<li class="rv" style="--i:{k}">{FL}{T(x)}</li>' for k,x in enumerate(s['c']))}</ul>{f"""<a class="tips__p" href="@/zhurnal/{pos[0]['s']}/">{ph(pos[0]['img'])}<span><small>Из журнала</small><b>{T(pos[0]['t'])}</b></span></a>""" if pos else ''}</section>
{faq(D['faq'],op=False)}
<section class="sec wrap"><div class="head"><h2 class="rv">Ещё {('в направлении «'+T(n)+'»')}</h2></div>{rows(rest)}</section>''',cur=f'uslugi/{i}/')

# --- сертификаты ---
def gift(img,h,t,ks):
    c=[cost(IT[k][1]) for k in ks];return f'<article class="gift rv">{ph(img)}<div><h3>{T(h)}</h3><p>{T(t)}</p><em>{"от " if any(f for _,f in c) else ""}{rub(sum(p for p,_ in c))}</em></div></article>'
ASK=f'<a class="btn btn--p" href="{TG}" target="_blank" rel="noopener">Написать в Telegram{FL}</a><a class="btn btn--w" href="tel:+79156950303">Позвонить</a>'
put('sertifikaty/','Подарочный сертификат — Лаки Лаки, Звенигород','Подарочный сертификат на услуги студии красоты Лаки Лаки в Звенигороде.',f'''{banner(crumbs(('Сертификаты','')),'Подарочный сертификат','Для тех, кому хочется подарить не вещь, а время для себя.','cert',ASK)}
<section class="sec wrap"><div class="head"><h2 class="rv">Как оформить</h2></div>{steps(CERT_HOW,'steps--3')}</section>
<section class="sec wrap"><div class="head"><h2 class="rv">Что можно подарить</h2><a class="btn btn--w" href="@/uslugi/">Все услуги</a></div><div class="gifts">{"".join(gift(*g) for g in GIFTS)}</div></section>
{faq(CERT_FAQ)}''')

# --- лояльность ---
put('loyalnost/','Кэшбэк 5% с каждого визита — Лаки Лаки','Возвращаем 5% кэшбэком с каждого визита. Он не сгорает, им можно оплатить до 30% суммы.',f'''<section class="ban"><div class="ban__in ban__in--p"><div class="ban__t">{crumbs(('Лояльность',''))}<h1>Возвращаем 5% с&nbsp;каждого визита</h1><p class="lead">{T('Кэшбэк копится, не сгорает и помогает оплатить следующий визит.')}</p><div class="act">{book('Записаться','w')}</div></div>{FL}</div></section>
<section class="sec sec--s wrap"><div class="facts">{"".join(f'<div class="rv" style="--i:{k}"><strong>{a}</strong><p>{T(b)}</p></div>' for k,(a,b) in enumerate(LOY))}</div></section>
<section class="sec wrap"><div class="calc"><div class="calc__c"><h2>Сколько накопится</h2><label><span>Средний чек<output id="c-sum">{rub(4000)}</output></span><input type="range" id="r-sum" min="1000" max="20000" step="500" value="4000"></label><label><span>Визитов в год<output id="c-num">12</output></span><input type="range" id="r-num" min="1" max="48" value="12"></label></div><div class="calc__r">{FL}<p>Кэшбэк за год</p><output class="big" id="c-out" aria-live="polite">{rub(2400)}</output><p class="s">{T('Если не тратить кэшбэк в течение года. Расчёт примерный.')}</p></div></div></section>
<section class="sec wrap"><div class="head"><h2 class="rv">Как это работает</h2></div>{steps(LOY_HOW,'steps--3')}</section>
{faq(LOY_FAQ)}''')

# --- о студии ---
put('o-studii/','О студии — Лаки Лаки, Звенигород','Студия красоты Лаки Лаки: Звенигород, ул. Московская 38. Кто мы, что нам важно и что говорят гости.',f'''{banner(crumbs(('О студии','')),'Место, куда хочется возвращаться','Сюда приходят за красивым результатом, а возвращаются за отношением.','p-pink-3',book()+'<a class="btn btn--w" href="@/kontakty/">Как нас найти</a>','50% 20%')}
<section class="sec wrap two">{"".join(f'<p class="lead rv" style="--i:{k}">{T(x)}</p>' for k,x in enumerate(STORY))}</section>
<section class="sec wrap"><div class="head"><h2 class="rv">Что нам важно</h2></div><div class="care__g care__g--4">{care(VALUES)}</div></section>
{BELT}{REV}
<section class="sec wrap"><div class="head"><h2 class="rv">Чем мы занимаемся</h2></div><div class="tiles">{tiles()}</div></section>''',fin=True)

# --- контакты ---
put('kontakty/','Контакты — Лаки Лаки, Звенигород','Звенигород, ул. Московская 38, 3 этаж. 10.00–22.00. +7 (915) 695-03-03.',f'''<section class="wrap ph1">{crumbs(('Контакты',''))}{contacts('h1')}</section>
<section class="sec sec--s wrap two two--c"><div class="card2"><h2 class="h3">Как добраться</h2><p>{T('Студия находится на третьем этаже. Постройте маршрут в Яндекс Картах или позвоните, если не получается найти вход.')}</p><a class="btn btn--p" href="https://yandex.ru/maps/?rtext=~55.728809%2C36.861191&amp;rtt=auto" target="_blank" rel="noopener">Построить маршрут{FL}</a></div>
<div class="card2"><h2 class="h3">Реквизиты</h2><p>Индивидуальный предприниматель<br>Гут Михаил Соломонович<br>ИНН 771671559794<br>ОГРНИП 323774600408881</p></div></section>''',fin=True)

# --- журнал ---
put('zhurnal/','Журнал — Лаки Лаки','Гиды по процедурам, подготовка и уход между визитами.',f'''<section class="wrap ph1">{crumbs(('Журнал',''))}<h1>Журнал</h1><p class="lead">{T('Рассказываем о процедурах простыми словами: как выбрать, подготовиться и сохранить результат.')}</p><div class="posts">{"".join(post(p,k%3,'h2') for k,p in enumerate(POSTS))}</div></section>''')
for k,p in enumerate(POSTS):
    b=''.join((f'<h2 class="h3">{T(h)}</h2>' if h else '')+(f'<ul>{"".join(f"<li>{T(x)}</li>" for x in t)}</ul>' if isinstance(t,list) else f'<p{"" if h else " class=lead"}>{T(t)}</p>') for h,t in p['b'])
    more=[POSTS[(k+j)%len(POSTS)] for j in (1,2,3)]
    put(f'zhurnal/{p["s"]}/',f'{p["t"]} — Журнал Лаки Лаки',p['a'],f'''<article class="wrap ph1 art">{crumbs(('Журнал','zhurnal/'),(p['t'],''))}<div class="art__h"><div><small>{p['r']}</small><h1>{T(p['t'])}</h1><p class="lead">{T(p['a'])}</p></div>{ph(p['img'],'50% 40%',True)}</div><div class="art__b">{b}<h2 class="h3">Записаться</h2>{rows([SV[p['sv']]])}</div></article>
<section class="sec wrap"><div class="head"><h2 class="rv">Читайте дальше</h2><a class="btn btn--w" href="@/zhurnal/">Все статьи</a></div><div class="posts posts--h">{"".join(post(x,j) for j,x in enumerate(more))}</div></section>''',cur='zhurnal/x')

for f in ('style.css','script.js'): shutil.copy(f,OUT)
if PREV:
    shutil.copytree('../site/img',f'{OUT}/img',dirs_exist_ok=True)
    for f in ('VelaSans.woff2','girl.mp4'): shutil.copy('../site/'+f,OUT)
print('ok, страниц:',len(PAGES))
