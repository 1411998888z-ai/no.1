var RM=false;try{RM=matchMedia('(prefers-reduced-motion: reduce)').matches}catch(e){}
function safe(f){try{f()}catch(e){if(window.console)console.warn(e)}}

/* 最初の画面：ロゴの5枚を光の線で立体に組む */
safe(function(){
 var hero=document.querySelector('.hero'),cv=document.getElementById('fx');if(!hero||!cv||!cv.getContext)return;
 var ctx=cv.getContext('2d'),N=64,CX=447,CY=372,ids=['p1','p3','p2','p4','p5'];
 var bl=ids.map(function(id){var p=document.getElementById(id),L=p.getTotalLength(),a=new Float32Array(N*2);
  for(var i=0;i<N;i++){var q=p.getPointAtLength(L*i/N);a[i*2]=q.x-CX;a[i*2+1]=q.y-CY}return a});
 var W=0,H=0,S=1,ox=0,oy=0,K=30,D=300,F=1500,mx=0,my=0,tx=0,ty=0,sp=0,vis=true,raf=0,t0=0;
 function size(){var r=hero.getBoundingClientRect();W=r.width;H=r.height;var d=Math.min(window.devicePixelRatio||1,W<700?1.5:2);
  cv.width=Math.round(W*d);cv.height=Math.round(H*d);ctx.setTransform(d,0,0,d,0,0);
  var sm=W<600,kk=hero.querySelector('.kick'),top=kk?kk.getBoundingClientRect().top-r.top:H*.6,av=Math.max(160,top-64);
  S=Math.min(W*(sm?.7:.5),av*(sm?.78:W<900?.9:1.02)*765/615,640)/765;ox=W/2;oy=64+av*(sm?.47:.5)}
 var cy_,sy_,cp_,sp_;
 function pr(x,y,z,o){var X=x*cy_+z*sy_,Z=-x*sy_+z*cy_,Y=y*cp_-Z*sp_,Z2=y*sp_+Z*cp_,f=F/(F+Z2);o[0]=ox+X*f*S;o[1]=oy+Y*f*S}
 var o=[0,0];
 function trace(a,c,s,sc,z){for(var i=0;i<N;i++){var x=a[i*2],y=a[i*2+1];pr((x*c-y*s)*sc,(x*s+y*c)*sc,z,o);if(i)ctx.lineTo(o[0],o[1]);else ctx.moveTo(o[0],o[1])}ctx.closePath()}
 function draw(now){
  var t=now/1000,e=RM?1:Math.min(1,(now-t0)/3400);e=1-Math.pow(1-e,3);
  mx+=(tx-mx)*.05;my+=(ty-my)*.05;
  var yaw=RM?.34:.42*Math.sin(t*.23)+mx*.4,pit=RM?-.12:.16*Math.sin(t*.17+1)+my*.25;
  cy_=Math.cos(yaw);sy_=Math.sin(yaw);cp_=Math.cos(pit);sp_=Math.sin(pit);
  var tw=(1-e)*2.4+(RM?.3:.3*Math.sin(t*.31))+sp*1.6,spr=e*(1+sp*.9);
  ctx.clearRect(0,0,W,H);ctx.globalCompositeOperation='lighter';ctx.lineWidth=1;
  for(var r=0;r<3;r++){var R=400+r*95,ti=1.15+r*.2,ph=t*(RM?0:.1+r*.04)+r*2.1,ct=Math.cos(ti),st=Math.sin(ti);
   ctx.beginPath();for(var i=0;i<=90;i++){var a=i/90*6.2832,x=R*Math.cos(a),y=R*Math.sin(a)*ct,z=R*Math.sin(a)*st,c=Math.cos(ph),s=Math.sin(ph);pr(x*c-z*s,y,x*s+z*c,o);if(i)ctx.lineTo(o[0],o[1]);else ctx.moveTo(o[0],o[1])}
   ctx.strokeStyle='rgba(140,158,255,'+(.2*e)+')';ctx.stroke();
   var a2=t*(.35-r*.08)+r*1.7,x2=R*Math.cos(a2),y2=R*Math.sin(a2)*ct,z2=R*Math.sin(a2)*st,c2=Math.cos(ph),s2=Math.sin(ph);pr(x2*c2-z2*s2,y2,x2*s2+z2*c2,o);
   ctx.fillStyle='rgba(255,255,255,'+(.9*e)+')';ctx.beginPath();ctx.arc(o[0],o[1],2.2,0,6.2832);ctx.fill();
   ctx.fillStyle='rgba(125,144,255,'+(.3*e)+')';ctx.beginPath();ctx.arc(o[0],o[1],6,0,6.2832);ctx.fill()}
  for(var k=0;k<K;k++){var z=k/(K-1)*2-1,az=Math.abs(z),sc=1+.5*z*z+(RM?0:.05*Math.sin(t*.6+z*4)),rot=z*tw,c=Math.cos(rot),s=Math.sin(rot),zz=z*D*spr,al=(.06+.25*Math.pow(1-az,1.2))*e;
   ctx.beginPath();trace(bl[0],c,s,sc,zz);trace(bl[1],c,s,sc,zz);ctx.strokeStyle='rgba(225,232,255,'+al+')';ctx.stroke();
   ctx.beginPath();trace(bl[2],c,s,sc,zz);trace(bl[3],c,s,sc,zz);trace(bl[4],c,s,sc,zz);ctx.strokeStyle='rgba(91,115,255,'+(al*1.4)+')';ctx.stroke()}
  ctx.globalCompositeOperation='source-over';ctx.globalAlpha=Math.min(1,e*1.2);
  ctx.beginPath();trace(bl[2],1,0,1,0);trace(bl[3],1,0,1,0);trace(bl[4],1,0,1,0);ctx.fillStyle='#4f66f5';ctx.fill();
  ctx.beginPath();trace(bl[0],1,0,1,0);trace(bl[1],1,0,1,0);ctx.fillStyle='#fff';ctx.fill();ctx.globalAlpha=1}
 function loop(now){raf=0;if(!vis)return;draw(now);raf=requestAnimationFrame(loop)}
 function kick(){if(!raf&&vis&&!RM)raf=requestAnimationFrame(loop)}
 size();hero.classList.add('live');t0=performance.now();
 if(RM){draw(t0);addEventListener('resize',function(){size();draw(performance.now())});return}
 addEventListener('resize',function(){size()});
 hero.addEventListener('pointermove',function(ev){tx=ev.clientX/W*2-1;ty=ev.clientY/H*2-1});
 addEventListener('scroll',function(){sp=Math.max(0,Math.min(1,scrollY/(H||1)))},{passive:true});
 if('IntersectionObserver' in window)new IntersectionObserver(function(en){vis=en[0].isIntersecting&&!document.hidden;kick()}).observe(hero);
 document.addEventListener('visibilitychange',function(){vis=!document.hidden&&hero.getBoundingClientRect().bottom>0;kick()});
 kick();
});

/* メニュー：項目を押したら閉じる */
safe(function(){var m=document.querySelector('.menu');if(!m)return;m.addEventListener('click',function(e){if(e.target.closest('a'))m.open=false})});

/* 読み進み具合の線と、背景の英字の横移動 */
safe(function(){
 var bar=document.getElementById('prog'),ds=[].slice.call(document.querySelectorAll('[data-drift]')),rs=[].slice.call(document.querySelectorAll('[data-rise]')),tick=0;
 function run(){tick=0;var vh=innerHeight,max=document.documentElement.scrollHeight-vh;
  if(bar)bar.style.transform='scaleX('+(max>0?Math.min(1,scrollY/max):0)+')';
  if(RM)return;
  ds.forEach(function(el){var r=el.parentNode.getBoundingClientRect();if(r.bottom<-200||r.top>vh+200)return;
   var p=(r.top-vh*.5)/vh;el.style.transform='translate3d('+(p*(+el.dataset.drift)*14).toFixed(2)+'vw,0,0)'});
  rs.forEach(function(el){var r=el.parentNode.getBoundingClientRect();if(r.bottom<-200||r.top>vh+200)return;
   var p=(r.top+r.height/2-vh/2)/vh;el.style.transform='translate3d(0,'+(p*70).toFixed(1)+'px,0) rotate('+(p*-7).toFixed(2)+'deg)'})}
 addEventListener('scroll',function(){if(!tick)tick=requestAnimationFrame(run)},{passive:true});addEventListener('resize',run);run();
});

/* 工程の線と数字：画面に入ったら動かす（JSがなければ最初から完成形） */
safe(function(){
 if(RM||!('IntersectionObserver' in window))return;
 var els=[].slice.call(document.querySelectorAll('.lane,.nums'));if(!els.length)return;
 document.documentElement.classList.add('anim');
 var io=new IntersectionObserver(function(en){en.forEach(function(x){if(x.isIntersecting){x.target.classList.add('on');if(x.target.classList.contains('nums'))io.unobserve(x.target)}else if(x.target.classList.contains('lane')&&x.boundingClientRect.top>0)x.target.classList.remove('on')})},{threshold:.35});
 els.forEach(function(el){io.observe(el)});
});

/* 事業のつながりの図：線を順に光らせ、押した線の内容を出す */
safe(function(){
 var sec=document.getElementById('cross');if(!sec)return;
 var ls=[].slice.call(sec.querySelectorAll('.rel line')),ns=[].slice.call(sec.querySelectorAll('.rn')),bs=[].slice.call(sec.querySelectorAll('.rl')),cap=sec.querySelector('.rcap'),
  rt=document.getElementById('rt'),rd=document.getElementById('rd'),n=0,tm=0,auto=true,seen=false;
 function show(i,an){n=i;var b=bs[i];ls.forEach(function(l,k){l.classList.toggle('on',k===i)});bs.forEach(function(x,k){x.classList.toggle('on',k===i);x.setAttribute('aria-pressed',k===i?'true':'false')});
  ns.forEach(function(x,k){x.classList.toggle('on',k==b.dataset.a||k==b.dataset.b)});
  rt.innerHTML=b.dataset.t.replace('×','<i>×</i>');rd.textContent=b.dataset.d;
  if(an){cap.classList.remove('sw');void cap.offsetWidth;cap.classList.add('sw')}}
 function stop(){if(tm){clearInterval(tm);tm=0}}
 function start(){stop();if(auto&&seen&&!RM)tm=setInterval(function(){show((n+1)%bs.length,true)},3000)}
 bs.forEach(function(b,i){b.addEventListener('click',function(){auto=false;stop();show(i,true)});b.addEventListener('pointerenter',function(e){if(e.pointerType==='mouse'){stop();show(i,true)}});b.addEventListener('pointerleave',function(){start()})});
 show(0,false);
 if('IntersectionObserver' in window)new IntersectionObserver(function(en){seen=en[0].isIntersecting;if(seen)start();else stop()},{threshold:.25}).observe(sec);
});

safe(function(){
// 送信先のURL。空の間は送信せず、その旨を表示する。
const ENDPOINT='';
const f=document.getElementById('form'),m=document.getElementById('msg');if(!f)return;
f.addEventListener('submit',async e=>{e.preventDefault();
 if(!ENDPOINT){m.textContent='入力内容に問題はありません。サイト案のため、まだ送信はされません。';return}
 const b=f.querySelector('button');b.disabled=true;m.textContent='送信しています。';
 try{const r=await fetch(ENDPOINT,{method:'POST',body:new FormData(f)});if(!r.ok)throw 0;f.reset();m.textContent='送信しました。ご連絡をお待ちください。'}
 catch{m.textContent='送信できませんでした。お手数ですが info@x-en.jp へご連絡ください。'}
 b.disabled=false});
});
