const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
/* появление при прокрутке */
const see=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const t=e.target;t.classList.add('on');see.unobserve(t);if(t.matches('.tile'))setTimeout(()=>t.classList.add('done'),1700)}}),{threshold:.12,rootMargin:'0px 0px -6% 0px'});
$$('.rv,.fin').forEach(e=>see.observe(e));
/* прайс */
const tabs=$$('.tabs [role=tab]'),box=$('.tabs'),tiles=$$('.tile');
function pick(id,focus){
  tabs.forEach(t=>{const on=t.dataset.id===id,p=$('#p-'+t.dataset.id);t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;p.hidden=!on;p.classList.toggle('in',on);
    if(on){if(focus)t.focus({preventScroll:true});if(box.scrollWidth>box.clientWidth)box.scrollTo({left:t.offsetLeft-(box.clientWidth-t.offsetWidth)/2,behavior:'smooth'})}});
  tiles.forEach(t=>t.classList.toggle('sel',t.dataset.id===id));
}
tabs.forEach((t,i)=>{t.onclick=()=>{pick(t.dataset.id);const s=$('.pr');if(s.getBoundingClientRect().top<0)s.scrollIntoView({block:'start'})};
  t.onkeydown=e=>{const d={ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1}[e.key];if(d){e.preventDefault();pick(tabs[(i+d+tabs.length)%tabs.length].dataset.id,true)}}});
tiles.forEach(t=>t.addEventListener('click',()=>pick(t.dataset.id)));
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
