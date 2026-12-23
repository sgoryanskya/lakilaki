const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],C=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),
still=matchMedia('(prefers-reduced-motion:reduce)').matches,seg=(p,a,b)=>C((p-a)/(b-a)),S=t=>t*t*(3-2*t),mix=(a,b,t)=>a+(b-a)*t;
let W,H,R,mob;
/* обложка: вещи уезжают со стола */
const things=$$('.o').map(e=>[e,...e.dataset.v.split(',').map(Number)]);
/* предложение загорается по словам */
const q=$$('.task .q,.task i');
/* сцена «камера». Все размеры в миллиметрах, как в печати */
const hall=$('#hall'),cord=$('#cord'),cord2=$('#cord2'),wall=$('#wall'),g2=wall.getContext('2d');
/* имя, ширина, высота, место на компьютере, место на телефоне, тень */
const its=[['card-xl',90,50,0,0,0,0,3],['cert-a',90,50,0,65,0,65,3],['card-b',90,50,0,130,0,130,3],['book',200,210,115,-30,115,-30,7],['lift',250,100,0,-150,0,450,6],['book-in',398,210,0,215,0,215,6],['sign',500,300,0,-475,0,575,10],['poster',250,450,430,-25,430,-25,9],['stand',636,1132,704,-707,22,905,26]]
 .map(([n,w,h,x,y,mx,my,sh])=>{const i={w,h,d:[x,y],m:[mx,my],sh,mip:[]},im=new Image;im.onload=()=>{bake(i,im);now={};if(still)cam(1)};im.src=IMG[n];return i});
/* вещь с тенью рисуем один раз, потом только масштабируем */
function bake(i,im){const small=innerWidth<=760?.6:1,w=im.naturalWidth*small,k=w/i.w,pad=i.sh*3.2,c=document.createElement('canvas');c.width=(i.w+2*pad)*k;c.height=(i.h+2*pad)*k;const x=c.getContext('2d');x.imageSmoothingQuality='high';
 for(const[b,o,a]of[[i.sh*1.9,i.sh*.75,.17],[i.sh*.5,i.sh*.16,.16],[i.sh*.06,0,.3]]){x.shadowColor=`rgba(80,48,28,${a})`;x.shadowBlur=b*k;x.shadowOffsetX=o*k*.55;x.shadowOffsetY=o*k;x.drawImage(im,pad*k,pad*k,i.w*k,i.h*k)}
 i.pad=pad;i.k=k;i.mip=[c];while(i.mip.at(-1).width>160){const p=i.mip.at(-1),q=document.createElement('canvas');q.width=p.width/2;q.height=p.height/2;const y=q.getContext('2d');y.imageSmoothingQuality='high';y.drawImage(p,0,0,q.width,q.height);i.mip.push(q)}}
function draw(v,w){const D=wall.width/W;g2.setTransform(D,0,0,D,0,0);g2.clearRect(0,0,W,H);
 for(let n=its.length;n--;){const i=its[n],a=n?w[1]:w[0];if(!a||!i.mip.length)continue;const[x,y]=mob?i.m:i.d,s=v.s,X=W/2+(x-i.pad-v.x)*s,Y=H/2+(y-i.pad-v.y)*s,A=(i.w+2*i.pad)*s,B=(i.h+2*i.pad)*s;if(X>W||Y>H||X+A<0||Y+B<0)continue;
  let m=0;while(m<i.mip.length-1&&i.mip[m+1].width>=A*D)m++;g2.globalAlpha=a;g2.drawImage(i.mip[m],X,Y,A,B)}}
const says=$$('.say').map(e=>[e,...e.dataset.t.split(',').map(Number)]),card=[45,25];
function fit(b,box){const s=Math.min(box[2]/b[2],box[3]/b[3]);return{s,x:b[0]+b[2]/2-(box[0]+box[2]/2-W/2)/s,y:b[1]+b[3]/2-(box[1]+box[3]/2-H/2)/s}}
function zoom(a,b,t){const s=a.s*Math.pow(b.s/a.s,t),u=(1/s-1/a.s)/(1/b.s-1/a.s);return{s,x:mix(a.x,b.x,u),y:mix(a.y,b.y,u)}}
let keys;
function setKeys(){const box=mob?[W*.06,H*.33,W*.88,H*.61]:[W*.4,H*.09,W*.54,H*.82];
 const cover={s:Math.max(W/90,H/50)*1.03,x:card[0],y:card[1]};
 keys=mob?[cover,fit([0,0,90,50],box),fit([0,-30,398,455],box),fit([0,-30,680,2070],[W*.06,H*.29,W*.88,H*.67])]
         :[cover,fit([0,0,90,50],box),fit([0,-140,420,565],box),fit([0,-707,1340,1132],[W*.36,H*.07,W*.6,H*.86])]}
function cam(p){if(!W)return;
 /* зал -> спинка кресла */
 const c=Math.max(W/1280,H/854),k0=Math.max(W/1920,H/1280)*1.02,z1=k0*4.1/c,t=seg(p,.03,.24),z=Math.pow(z1*1.5,S(t)*.999),s=c*z,F=[560,672];
 const g=t?(1/z-1)/(1/(z1*1.5)-1):0; let cx=mix(640,F[0],g),cy=mix(427,F[1],g); cx=C(cx,W/2/s,1280-W/2/s); cy=C(cy,H/2/s,854-H/2/s);
 hall.style.transform=`translate3d(${W/2-cx*s}px,${H/2-cy*s}px,0) scale(${s})`;
 const a=seg(z,z1*.92,z1*1.4),k=k0*Math.max(1,z/z1)*mix(1,1.12,seg(p,.24,.42));
 const q=`translate3d(${W/2-960*k}px,${H/2-640*k}px,0) scale(${k})`;
 cord.style.transform=cord2.style.transform=q; cord.style.opacity=a; const b=S(seg(p,.27,.345)); cord2.style.opacity=b;
 hall.style.visibility=a>=1?'hidden':'visible'; const w=seg(p,.375,.425); cord.style.visibility=b>=1?'hidden':'visible';
 /* персик -> визитка -> стена */
 const K=keys,v=p<.56?zoom(K[0],K[1],S(seg(p,.43,.56))):p<.76?zoom(K[1],K[2],S(seg(p,.63,.76))):zoom(K[2],K[3],S(seg(p,.83,.96)));
 cord2.style.visibility=w>=1?'hidden':'visible';
 draw(v,[w,mob?seg(p,.62,.67):seg(p,.43,.45)]);
 says.forEach(([e,i,f,j,l])=>{const o=Math.min(seg(p,i,f),1-seg(p,j,l));e.style.opacity=o;e.style.visibility=o?'visible':'hidden'});
}
function size(){W=$('.stage').clientWidth;H=$('.stage').clientHeight;mob=W/H<.9;R=mob?.5:1;
 const D=Math.min(devicePixelRatio||1,2);wall.width=W*D;wall.height=H*D;setKeys();now={}}
const secs={cover:$('.cover'),task:$('.task'),cam:$('.cam'),site:$('.site')},mos=$$('.mos>*'),sd=$('.scr--d img'),sm=$('.scr--m img');
let now={};
const run={cover:p=>things.forEach(([e,x,y,r])=>e.style.transform=`translate3d(${x*p}vw,${y*p}vh,0) rotate(${r*p}deg)`),
 task:p=>{const n=q.length,t=seg(p,.18,.54)*(n+5);q.forEach((e,i)=>e.style.setProperty('--o',C((t-i)/5).toFixed(3)))},cam,
 site:p=>{const t=seg(p,.04,.96);[sd,sm].forEach(i=>{const h=i.parentNode.clientHeight;i.style.transform=`translate3d(0,${-(i.clientHeight-h)*t}px,0)`})}};
function goal(n){const b=secs[n].getBoundingClientRect(),v=innerHeight;return n=='cover'?C(-b.top/b.height):n=='task'?C((v-b.top)/(v+b.height)):C(-b.top/(b.height-v))}
function frame(){for(const n in run){const g=goal(n),o=now[n];let v=o==null?g:Math.abs(g-o)<.0002?g:o+(g-o)*.16;if(v!==o){now[n]=v;run[n](v)}}
 mos.forEach(e=>{const b=e.getBoundingClientRect();if(b.bottom>0&&b.top<innerHeight)e.firstElementChild.style.setProperty('--p',(-10.7*C((innerHeight-b.top)/(innerHeight+b.height))).toFixed(2)+'%')});requestAnimationFrame(frame)}
addEventListener('resize',size);size();
if(still){cam(1);says.forEach(([e],i)=>{if(i<says.length-1)e.style.display='none'})}else frame();
/* цветок: вырастает там, куда нажали */
const fl=$('.fl'),tpl=$('.fw');const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}}),{threshold:.3});io.observe(fl);
const col=['#FFBD98','#FFD3BA','#E8D9C5','#F0C4A8'];let made=[];
fl.addEventListener('click',e=>{const b=fl.getBoundingClientRect(),f=tpl.cloneNode(true),n=made.length;f.classList.remove('on');f.style.cssText=`left:${e.clientX-b.left}px;top:${e.clientY-b.top}px;--s:${[17,26,12,34,20][n%5]}rem;--r:${n*47%72}deg;--c:${col[n%4]};--d:0ms`;fl.insertBefore(f,fl.lastElementChild);f.getBoundingClientRect();f.classList.add('on');made.push(f);if(made.length>40)made.shift().remove()});
const v=$('video');new IntersectionObserver(([e])=>e.isIntersecting&&!still?v.play().catch(()=>{}):v.pause()).observe(v);
