const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const tabs=$$('.strip [role=tab]'),strip=$('.strip');
function pick(id,focus){
  tabs.forEach(t=>{const on=t.dataset.id===id;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;const p=$('#p-'+t.dataset.id);p.hidden=!on;p.classList.toggle('in',on);
    if(on){if(focus)t.focus({preventScroll:true});if(strip.scrollWidth>strip.clientWidth)strip.scrollTo({left:t.offsetLeft-strip.offsetLeft-16,behavior:'smooth'})}});
}
tabs.forEach((t,i)=>{t.onclick=()=>pick(t.dataset.id);
  t.onkeydown=e=>{const d={ArrowRight:1,ArrowLeft:-1}[e.key];if(d){e.preventDefault();pick(tabs[(i+d+tabs.length)%tabs.length].dataset.id,true)}}});
$$('[data-open]').forEach(a=>a.addEventListener('click',()=>pick(a.dataset.open)));
$$('.more').forEach(b=>b.onclick=()=>b.closest('.price').classList.add('all'));
const rail=$('.rev .rail'),[prev,next]=$$('.sq');
const step=d=>{const x=rail.scrollLeft,pad=parseFloat(getComputedStyle(rail).paddingLeft),pos=[...rail.children].map(c=>c.offsetLeft-rail.offsetLeft-pad);
  const to=d>0?pos.find(p=>p>x+8):pos.filter(p=>p<x-8).pop();rail.scrollTo({left:to??(d>0?rail.scrollWidth:0),behavior:'smooth'})};
prev.onclick=()=>step(-1);next.onclick=()=>step(1);
const ends=()=>{prev.disabled=rail.scrollLeft<8;next.disabled=rail.scrollLeft+rail.clientWidth>rail.scrollWidth-8};rail.addEventListener('scroll',ends,{passive:true});addEventListener('resize',ends);ends();
const bg=$('.burger'),nav=$('.top nav'),menu=o=>{nav.classList.toggle('on',o);bg.setAttribute('aria-expanded',o)};
bg.onclick=()=>menu(!nav.classList.contains('on'));nav.onclick=()=>menu(false);addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('on')){menu(false);bg.focus()}});
new IntersectionObserver(([e])=>$('.bar').classList.toggle('on',!e.isIntersecting)).observe($('.hero__act'));
