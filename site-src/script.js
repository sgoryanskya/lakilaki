const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
/* появление при прокрутке */
const see=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const t=e.target;t.classList.add('on');see.unobserve(t);if(t.matches('.tile'))setTimeout(()=>t.classList.add('done'),1700)}}),{threshold:.12,rootMargin:'0px 0px -6% 0px'});
$$('.rv,.fin').forEach(e=>see.observe(e));
/* плавная прокрутка к разделу: цель пересчитывается на ходу, поэтому страница всегда доезжает до конца */
let trip=0;const stop=()=>trip++;['wheel','touchstart','pointerdown'].forEach(n=>addEventListener(n,stop,{passive:true}));
function go(el,chips){
  const id=++trip,y0=scrollY,t0=performance.now(),small=innerWidth<861,top=$('.top').offsetHeight;
  const aim=()=>{let y=0;if(el.id!=='top'){const a=el.getBoundingClientRect().top+scrollY;y=chips?a-top:a+parseFloat(getComputedStyle(el).paddingTop)-top-(small?28:40)}return Math.max(0,Math.min(y,document.documentElement.scrollHeight-innerHeight))};
  if(calm){scrollTo(0,aim());return}
  const ms=Math.min(1250,650+Math.abs(aim()-y0)*.16);
  requestAnimationFrame(function f(t){if(id!==trip)return;const p=Math.min(1,Math.max(0,(t-t0)/ms)),e=p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;scrollTo(0,y0+(aim()-y0)*e);if(p<1)requestAnimationFrame(f)});
}
document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(!a)return;const id=a.dataset.id,el=$(id?'#price':a.getAttribute('href'));if(!el)return;e.preventDefault();if(id){openTab(id);return}go(el);history.replaceState(null,'',a.getAttribute('href'))});
/* прайс: вкладки, адрес вида #brovi, поиск */
const box=$('.tabs'),small=()=>innerWidth<861;let openTab=()=>{};
if(box){
  const tabs=$$('[role=tab]',box),sheet=$('.sheet'),find=$('#find'),none=$('.none'),state=new Map();let cur=tabs[0].dataset.id;
  const pick=(id,focus)=>{cur=id;tabs.forEach(t=>{const on=t.dataset.id===id,p=$('#p-'+t.dataset.id);t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;p.hidden=!on;p.classList.toggle('in',on);
    if(on){if(focus)t.focus({preventScroll:true});if(box.scrollWidth>box.clientWidth)box.scrollTo({left:t.offsetLeft-(box.clientWidth-t.offsetWidth)/2,behavior:'smooth'})}})};
  const flat=s=>s.toLowerCase().replace(/ё/g,'е').replace(/\u00a0/g,' ');
  const search=()=>{const w=flat(find.value).split(/\s+/).filter(Boolean),on=w.length>0;
    if(on&&!sheet.classList.contains('found'))$$('.grp',sheet).forEach(g=>state.set(g,g.open));
    if(!on){if(sheet.classList.contains('found')){sheet.classList.remove('found');$$('.item,.grp',sheet).forEach(x=>x.hidden=false);state.forEach((o,g)=>g.open=o);none.hidden=true;pick(cur)}return}
    sheet.classList.add('found');let n=0;tabs.forEach(t=>{t.setAttribute('aria-selected',false)});
    $$('.price',sheet).forEach(p=>{let a=0;const h=flat($('h3',p).textContent);$$('.grp',p).forEach(g=>{let b=0;const gh=flat($('summary',g).firstChild.textContent);$$('.item',g).forEach(i=>{const x=h+' '+gh+' '+flat(i.textContent),ok=w.every(q=>x.includes(q));i.hidden=!ok;b+=ok});g.hidden=!b;g.open=!!b;a+=b});p.hidden=!a;n+=a});none.hidden=n>0};
  /* вкладка остаётся в адресе: при возврате со страницы услуги открыт тот же раздел */
  const mark=id=>history.replaceState(null,'','#'+id),clear=()=>{if(find.value){find.value='';search()}},show=()=>small()?go($('.pr'),true):go($('#price'));
  openTab=id=>{clear();pick(id);mark(id);show()};
  tabs.forEach((t,i)=>{t.onclick=()=>{clear();pick(t.dataset.id);mark(t.dataset.id);const y=$('.pr').getBoundingClientRect().top,h=$('.top').offsetHeight;if(y<h-4)show()};
    t.onkeydown=e=>{const d={ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1}[e.key];if(d){e.preventDefault();pick(tabs[(i+d+tabs.length)%tabs.length].dataset.id,true)}}});
  find.addEventListener('input',search);
  const hash=()=>{const id=location.hash.slice(1);if(!tabs.some(t=>t.dataset.id===id))return false;pick(id);return true};
  if(hash()&&(performance.getEntriesByType('navigation')[0]||{}).type!=='back_forward'){const s=small()?$('.pr'):$('#price');s.style.scrollMarginTop=small()?$('.top').offsetHeight+'px':'';s.scrollIntoView()}
  addEventListener('hashchange',()=>{if(hash())show()});if(find.value)search();
}
if(small())$$('.price,#price>.sheet').forEach(p=>$$('.grp',p).forEach((g,i)=>{if(i&&$$('.item',p).length>9)g.open=false}));
/* подбор услуги: вариант, покрытие или длина, дополнения, зоны */
const cfg=$('.cfg'),rub=n=>String(n).replace(/\B(?=(\d{3})+$)/g,'\u00a0')+'\u00a0₽';
if(cfg){
  const dur=m=>[m>=60?Math.floor(m/60)+'\u00a0ч':'',m%60?m%60+'\u00a0мин':''].filter(Boolean).join(' ');
  const calc=()=>{const o=$('[name=o]:checked',cfg);let on=$$('[name=z]:checked,[name=x]:checked',cfg),p=0,f=0,t=0,tf=0,known=true;
    $$('.sub',cfg).forEach(s=>s.hidden=!o||s.dataset.for!==o.value);
    if(o){const v=$(`[name=v${o.value}]:checked`,cfg),q=v||o;p=+q.dataset.p;f=+q.dataset.f;t=+o.dataset.t;tf=+o.dataset.tf;known=t>0}
    on.forEach(x=>{p+=+x.dataset.p;f|=+x.dataset.f;t+=+x.dataset.t;tf|=+x.dataset.tf;if(!+x.dataset.t)x.name==='z'?known=false:tf=1});
    const s=p?(f?'от ':'')+rub(p):'Выберите зоны';$('.sum__p',cfg).textContent=s;const e=$('.sum__t',cfg);e.hidden=!known||!t;e.textContent=(tf?'от ':'')+dur(t);
    const b=$('.bar .btn');b.firstChild.textContent=p?'Записаться · '+s:'Записаться онлайн'};
  cfg.addEventListener('change',calc);addEventListener('pageshow',calc);cfg.addEventListener('submit',e=>e.preventDefault());calc();
}
/* калькулятор кэшбэка */
const rs=$('#r-sum'),rn=$('#r-num');
if(rs){const f=()=>{$('#c-sum').textContent=rub(+rs.value);$('#c-num').textContent=rn.value;$('#c-out').textContent=rub(Math.round(rs.value*rn.value*.05))};[rs,rn].forEach(x=>x.addEventListener('input',f));addEventListener('pageshow',f);f()}
/* первый экран: три кадра, смена каждые 3 секунды; следующий кадр показываем только загруженным */
const cp=$('.cover__p');
if(cp&&!calm)addEventListener('load',()=>{
  cp.append($('template',cp).content);const ps=$$('picture',cp),ok=p=>{const i=$('img',p);return i.complete&&i.naturalWidth};let k=0,seen=true;
  new IntersectionObserver(([e])=>seen=e.isIntersecting).observe(cp);
  setInterval(()=>{const n=ps[(k+1)%ps.length];if(!seen||document.hidden||!ok(n))return;ps.forEach(p=>p.classList.remove('was','new'));ps[k].classList.replace('on','was');n.classList.add('on','new');k=(k+1)%ps.length},3000);
  cp.addEventListener('animationend',e=>{if(e.animationName==='show')ps.forEach(p=>p.classList.remove('was'))});
});
/* лента: движется непрерывно и не останавливается от прокрутки страницы; можно тянуть пальцем или мышью */
const belt=$('.belt'),tr=$('.belt__t');
if(tr&&!calm&&tr.animate){
  belt.classList.add('live');[...tr.children].forEach(c=>{const k=c.cloneNode(true);k.setAttribute('aria-hidden','true');$('img',k).alt='';tr.append(k)});
  const PX=.042;let half=0,an=null,x0=null,xp=0,tp=0,sp=0,glide=0;
  const fit=()=>{const h=tr.scrollWidth/2;if(!h||h===half)return;const p=an?an.effect.getComputedTiming().progress||0:0;an&&an.cancel();half=h;an=tr.animate({transform:['translate3d(0,0,0)',`translate3d(${-h}px,0,0)`]},{duration:h/PX,iterations:Infinity});an.currentTime=p*h/PX};
  fit();addEventListener('resize',fit);
  const shift=px=>{const d=half/PX;an.currentTime=(((an.currentTime||0)+px/PX)%d+d)%d};
  new IntersectionObserver(([e])=>{if(!e.isIntersecting)return;$$('img',tr).forEach(i=>i.loading='eager')},{rootMargin:'1200px'}).observe(belt);
  new IntersectionObserver(([e])=>{if(x0===null)e.isIntersecting?an.play():an.pause()}).observe(belt);
  belt.addEventListener('pointerdown',e=>{if(e.button)return;x0=xp=e.clientX;tp=e.timeStamp;sp=0;cancelAnimationFrame(glide);an.pause();belt.setPointerCapture(e.pointerId);belt.classList.add('drag')});
  belt.addEventListener('pointermove',e=>{if(x0===null)return;const d=xp-e.clientX,t=Math.max(1,e.timeStamp-tp);shift(d);sp=sp*.6+d/t*.4;xp=e.clientX;tp=e.timeStamp});
  const drop=e=>{if(x0===null)return;x0=null;belt.classList.remove('drag');if(e.timeStamp-tp>90)sp=0;let l=performance.now();
    (function f(t=l){const dt=Math.min(40,Math.max(0,t-l));l=t;sp=PX+(sp-PX)*Math.pow(.995,dt);if(Math.abs(sp-PX)<.012){an.play();return}shift(sp*dt);glide=requestAnimationFrame(f)})()};
  ['pointerup','pointercancel'].forEach(n=>belt.addEventListener(n,drop));
  belt.addEventListener('wheel',e=>{if(Math.abs(e.deltaX)>Math.abs(e.deltaY)){e.preventDefault();shift(e.deltaX)}},{passive:false});
}
/* отзывы */
const rail=$('.rail');
if(rail){
  const [prev,next]=$$('.sq');
  const step=d=>{const x=rail.scrollLeft,b=rail.children[0].offsetLeft,ps=[...rail.children].map(c=>c.offsetLeft-b),to=d>0?ps.find(p=>p>x+8):ps.filter(p=>p<x-8).pop();rail.scrollTo({left:to??(d>0?rail.scrollWidth:0),behavior:'smooth'})};
  prev.onclick=()=>step(-1);next.onclick=()=>step(1);
  const ends=()=>{prev.disabled=rail.scrollLeft<8;next.disabled=rail.scrollLeft+rail.clientWidth>rail.scrollWidth-8};rail.addEventListener('scroll',ends,{passive:true});addEventListener('resize',ends);ends();
}
/* меню, нижняя кнопка, ролик */
const bg=$('.burger'),nav=$('.top nav'),bar=$('.bar');let heroOut=false,endIn=false;
const upd=()=>bar.classList.toggle('on',(heroOut&&!endIn)||nav.classList.contains('on'));
const menu=o=>{nav.classList.toggle('on',o);bg.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':'';upd()};
bg.onclick=()=>menu(!nav.classList.contains('on'));nav.onclick=e=>{if(e.target.closest('a'))menu(false)};addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('on')){menu(false);bg.focus()}});
/* нижняя кнопка на телефоне: видна, пока на экране нет другой кнопки записи */
const act=$('.act')||$('.sum')||$('.con .btn');if(act)new IntersectionObserver(([e])=>{heroOut=!e.isIntersecting;upd()}).observe(act);else{heroOut=true;upd()}
const fin=$('.fin');if(fin){const v=$('video',fin);new IntersectionObserver(([e])=>{endIn=e.intersectionRatio>.3;upd();if(calm)return;e.isIntersecting?v.play().catch(()=>{}):v.pause()},{threshold:[0,.3]}).observe(fin)}
