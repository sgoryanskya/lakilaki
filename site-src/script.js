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
document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(!a)return;const el=$(a.getAttribute('href'));if(!el)return;e.preventDefault();
  if(a.dataset.id){pick(a.dataset.id);innerWidth<861?go($('.pr'),true):go(el)}else go(el);history.replaceState(null,'',a.getAttribute('href'))});
/* прайс */
const tabs=$$('.tabs [role=tab]'),box=$('.tabs'),small=()=>innerWidth<861;
function pick(id,focus){
  tabs.forEach(t=>{const on=t.dataset.id===id,p=$('#p-'+t.dataset.id);t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;p.hidden=!on;p.classList.toggle('in',on);
    if(on){if(focus)t.focus({preventScroll:true});if(box.scrollWidth>box.clientWidth)box.scrollTo({left:t.offsetLeft-(box.clientWidth-t.offsetWidth)/2,behavior:'smooth'})}});
}
tabs.forEach((t,i)=>{t.onclick=()=>{pick(t.dataset.id);const s=$('.pr'),y=s.getBoundingClientRect().top,h=$('.top').offsetHeight;if(y<h-4)small()?go(s,true):go($('#price'))};
  t.onkeydown=e=>{const d={ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1}[e.key];if(d){e.preventDefault();pick(tabs[(i+d+tabs.length)%tabs.length].dataset.id,true)}}});
if(matchMedia('(max-width:860px)').matches)$$('.price').forEach(p=>$$('.grp',p).forEach((g,i)=>{if(i&&$$('.item',p).length>9)g.open=false}));
/* лента: едет сама, можно листать пальцем или мышью */
const belt=$('.belt');[...belt.children].forEach(c=>{const k=c.cloneNode(true);k.setAttribute('aria-hidden','true');$('img',k).alt='';belt.append(k)});
let pos=0,hold=0,vis=false,last=0;const half=()=>belt.children[belt.children.length/2].offsetLeft-belt.children[0].offsetLeft;
new IntersectionObserver(([e])=>{vis=e.isIntersecting;if(vis&&!calm){last=0;requestAnimationFrame(run)}}).observe(belt);
function run(t){if(!vis)return;const dt=last?Math.min(t-last,50):0;last=t;if(t>hold){pos+=dt*.035;if(pos>=half())pos-=half();belt.scrollLeft=pos}else{const h=half();if(belt.scrollLeft>=h)belt.scrollLeft-=h;pos=belt.scrollLeft}requestAnimationFrame(run)}
const pause=(ms=1800)=>hold=performance.now()+ms;['touchstart','touchmove','wheel'].forEach(n=>belt.addEventListener(n,()=>pause(),{passive:true}));
belt.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse')hold=Infinity});belt.addEventListener('pointerleave',e=>{if(e.pointerType==='mouse')pause(300)});
let dx=null;belt.addEventListener('pointerdown',e=>{if(e.pointerType==='mouse'){dx=e.clientX+belt.scrollLeft;belt.setPointerCapture(e.pointerId);belt.classList.add('drag')}});
belt.addEventListener('pointermove',e=>{if(dx!==null)belt.scrollLeft=dx-e.clientX});['pointerup','pointercancel'].forEach(n=>belt.addEventListener(n,()=>{dx=null;belt.classList.remove('drag')}));
/* отзывы */
const rail=$('.rail'),[prev,next]=$$('.sq');
const step=d=>{const x=rail.scrollLeft,b=rail.children[0].offsetLeft,ps=[...rail.children].map(c=>c.offsetLeft-b),to=d>0?ps.find(p=>p>x+8):ps.filter(p=>p<x-8).pop();rail.scrollTo({left:to??(d>0?rail.scrollWidth:0),behavior:'smooth'})};
prev.onclick=()=>step(-1);next.onclick=()=>step(1);
const ends=()=>{prev.disabled=rail.scrollLeft<8;next.disabled=rail.scrollLeft+rail.clientWidth>rail.scrollWidth-8};rail.addEventListener('scroll',ends,{passive:true});addEventListener('resize',ends);ends();
/* меню, нижняя кнопка, ролик */
const bg=$('.burger'),nav=$('.top nav'),bar=$('.bar');let heroOut=false,endIn=false;
const upd=()=>bar.classList.toggle('on',(heroOut&&!endIn)||nav.classList.contains('on'));
const menu=o=>{nav.classList.toggle('on',o);bg.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':'';upd()};
bg.onclick=()=>menu(!nav.classList.contains('on'));nav.onclick=e=>{if(e.target.closest('a'))menu(false)};addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('on')){menu(false);bg.focus()}});
new IntersectionObserver(([e])=>{heroOut=!e.isIntersecting;upd()}).observe($('.act'));
const v=$('.fin video');new IntersectionObserver(([e])=>{endIn=e.intersectionRatio>.3;upd();if(calm)return;e.isIntersecting?v.play().catch(()=>{}):v.pause()},{threshold:[0,.3]}).observe($('.fin'));
