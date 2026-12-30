// The boy's big acts. Each act is drawn live on a canvas from drawn poses of him (media/bx-*.webp):
// physics, spins, trails and sparks are computed here, frame by frame. No video.
(()=>{
const POSES=['crouch','leap','arch','tuck','split','open','land','victory','magic','reveal','freeze','dance','sleep','startle','point','kiss'];
const UNIT=405; // height of the standing boy on the drawing sheets
const img={};
const NAME=document.documentElement.lang==='ar'?'لمسة':'Lamsa';
const load=names=>Promise.all(names.map(n=>{if(!img[n]){img[n]=new Image();img[n].src='/media/bx-'+n+'.webp'}return img[n].decode().catch(()=>{})}));
const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v));
const E={lin:u=>u,io:u=>u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2,out:u=>1-Math.pow(1-u,3),in:u=>u*u*u,back:u=>1+2.70158*Math.pow(u-1,3)+1.70158*Math.pow(u-1,2),sine:u=>-(Math.cos(Math.PI*u)-1)/2,qout:u=>1-(1-u)*(1-u),qin:u=>u*u};
// keyframes: [time, value, easing into this key]
const kf=(t,keys)=>{if(t<=keys[0][0])return keys[0][1];for(let i=1;i<keys.length;i++){const[a,va]=keys[i-1],[b,vb,e]=keys[i];if(t<=b)return va+(vb-va)*(E[e||'io'])((t-a)/(b-a))}return keys[keys.length-1][1]};
const GOLD=['#f2c14e','#ffd978','#c8902f','#fff3c4','#8a5a2b'];
const rnd=(a,b)=>a+Math.random()*(b-a);
const star=(c,x,y,r,col,a,rot=0)=>{if(a<=0||r<=0)return;c.save();c.globalAlpha=a;c.translate(x,y);c.rotate(rot);c.fillStyle=col;c.beginPath();for(let i=0;i<8;i++){const q=i*Math.PI/4,s=i%2?r*.28:r;c.lineTo(Math.cos(q)*s,Math.sin(q)*s)}c.closePath();c.fill();c.restore()};
const dot=(c,x,y,r,col,a)=>{if(a<=0)return;c.save();c.globalAlpha=a;c.fillStyle=col;c.beginPath();c.arc(x,y,r,0,7);c.fill();c.restore()};

function stage(pic,host){
const cv=document.createElement('canvas'),dpr=Math.min(2,devicePixelRatio||1),r=pic.getBoundingClientRect();
// his play area: a fixed box standing on his spot. Nothing he does leaves it
const SW=document.documentElement.clientWidth,W=Math.min(SW,r.height*2.9),Ht=r.height*3+10,
bx=clamp(r.left+r.width/2-W/2,0,SW-W),by=r.bottom+6-Ht;
cv.className='act';cv.setAttribute('aria-hidden','true');cv.width=W*dpr;cv.height=Ht*dpr;cv.style.width=W+'px';cv.style.height=Ht+'px';cv.style.left=bx+'px';cv.style.top='auto';cv.style.bottom=(innerHeight-r.bottom-6)+'px';host.append(cv);
const c=cv.getContext('2d');c.scale(dpr,dpr);c.imageSmoothingQuality='high';
const s={c,cv,W,Ht,bx,by,H:r.height,x:r.left+r.width/2-bx,g:r.bottom-by,parts:[],trail:[]};
s.k=s.H/UNIT;
// draw a pose. y is its feet (foot:1) or its middle
s.pose=(n,x,y,o={})=>{const m=img[n];if(!m||!m.naturalWidth)return;const{rot=0,sx=1,sy=1,a=1,foot=0,z=1}=o,w=m.naturalWidth*s.k*z,h=m.naturalHeight*s.k*z;
c.save();c.globalAlpha=a;c.translate(x,foot?y:y);c.rotate(rot*Math.PI/180);c.scale(sx,sy);c.drawImage(m,-w/2,foot?-h:-h/2,w,h);c.restore()};
s.emit=(n,make)=>{for(let i=0;i<n;i++)s.parts.push(make(i))};
// particles: {x,y,vx,vy,g,born,life,r,col,kind}
s.sparks=t=>{s.parts=s.parts.filter(p=>t-p.born<p.life);for(const p of s.parts){const u=(t-p.born)/p.life,d=(t-p.born)/1000;if(u<0)continue;const x=p.x+p.vx*d,y=p.y+p.vy*d+.5*(p.g||0)*d*d,a=1-u*u;
if(p.kind==='dust')dot(c,x,y,p.r*(.5+u),p.col,a*.55);else if(p.kind==='conf'){c.save();c.globalAlpha=a;c.translate(x,y);c.rotate(p.spin*d);c.fillStyle=p.col;c.fillRect(-p.r,-p.r*.5*Math.abs(Math.cos(d*9+p.r)),p.r*2,p.r*Math.abs(Math.cos(d*9+p.r))+1);c.restore()}else star(c,x,y,p.r*(1-u*.4),p.col,a,d*3)}};
s.ring=(x,y,u,rx,col,lw)=>{if(u<=0||u>=1)return;c.save();c.globalAlpha=1-u;c.strokeStyle=col;c.lineWidth=lw*(1-u)+.5;c.beginPath();c.ellipse(x,y,rx*E.out(u),rx*E.out(u)*.26,0,0,7);c.stroke();c.restore()};
s.shadow=(x,lift,a=1)=>{const q=clamp(1-lift/(s.H*2.4),.25,1);c.save();c.globalAlpha=.22*q*a;c.fillStyle='#3b2412';c.beginPath();c.ellipse(x,s.g-3,s.H*.3*q,s.H*.055*q,0,0,7);c.fill();c.restore()};
s.halo=(x,y,r,a,t)=>{if(a<=0)return;c.save();c.globalAlpha=a;const gr=c.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,'rgba(255,224,150,.95)');gr.addColorStop(.5,'rgba(242,193,78,.35)');gr.addColorStop(1,'rgba(242,193,78,0)');c.fillStyle=gr;c.beginPath();c.arc(x,y,r,0,7);c.fill();
c.translate(x,y);c.rotate(t/1400);c.fillStyle='rgba(255,215,120,.28)';for(let i=0;i<12;i++){c.rotate(Math.PI/6);c.beginPath();c.moveTo(0,0);c.lineTo(r*1.35,-r*.07);c.lineTo(r*1.35,r*.07);c.fill()}c.restore()};
s.dim=()=>{};
s.text=(txt,x,y,size,a,rot=0)=>{if(a<=0||size<=0)return;c.save();c.globalAlpha=a;c.translate(x,y);c.rotate(rot);c.font=`800 ${size}px ${getComputedStyle(document.body).fontFamily}`;c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';c.lineWidth=size*.2;c.strokeStyle='#4a2c14';c.strokeText(txt,0,0);c.fillStyle='#ffd978';c.fillText(txt,0,0);c.restore()};
return s}

const ACTS={
// the signature act: wind-up, leap to centre stage, spin, frozen moment upside down, dive, hero landing
superflip:{poses:['crouch','leap','arch','tuck','split','open','land','victory'],ms:5200,draw(s,t,dt){
const{H,x:x0,g,W,Ht}=s,c=s.c,air=Math.min(H*.75,g-H*1.6),cx=x0+(W/2-x0)*.92;
const T0=950,T1=4050; // take-off and touch-down
const x=kf(t,[[T0,x0],[2000,cx,'qout'],[2900,cx+(x0-cx)*.04],[T1,x0,'qin']]);
const lift=kf(t,[[T0,0],[1950,air,'qout'],[2950,air+H*.08,'sine'],[T1,0,'in']]);
const y=g-H*.5-lift,z=kf(t,[[T0,1],[2050,1.16,'out'],[2950,1.22,'sine'],[T1,1,'in']]);
const th=kf(t,[[T0,0],[1180,-30,'qin'],[1350,-95,'lin'],[2000,-505,'out'],[2900,-578,'lin'],[3650,-690,'in'],[3900,-720,'out']]);
s.dim(x,y,kf(t,[[300,0],[900,.22],[1900,.55],[2900,.6],[3600,0]]));
s.halo(x,y,H*.95,kf(t,[[1850,0],[2150,1,'out'],[2850,.85],[3150,0]]),t);
s.shadow(x,lift,t<T1+900?1:0);
// charge: sparks rush into him while the ring tightens
if(t<T0){const u=t/T0;for(let i=0;i<14;i++){const q=i/14*6.283+t/260,d=H*(1.15-((u*2.6+i*.137)%1));star(c,x0+Math.cos(q)*d,g-H*.42+Math.sin(q)*d*.7,3+u*3,GOLD[i%3],u*.95,q)}
for(let n=0;n<3;n++){const v=(t/380+n/3)%1;s.ring(x0,g-4,1-v,H*.85,'#f2c14e',5)}}
if(dt.cross(T0)){s.emit(26,()=>({kind:'dust',x:x0+rnd(-12,12),y:g-6,vx:rnd(-190,190),vy:rnd(-90,10),g:120,born:t,life:rnd(350,650),r:rnd(5,11),col:'#d9bb8c'}));s.shockAt=t}
s.ring(x0,g-4,(t-T0)/420,H*1.2,'#f2c14e',8);
// which drawing, and how it is turned (each drawing already carries its own lean)
const show=(p,rot,o)=>s.pose(p,x,y,{rot,z,...o});
let cur=null;
if(t<T0){const tremble=t>520?Math.sin(t/14)*1.7*((t-520)/430):0,sq=kf(t,[[0,0],[240,1,'out'],[520,.6],[900,1.25]]);
 s.pose('crouch',x0+tremble,g+1,{foot:1,sx:1+.09*sq,sy:1-.12*sq})}
else if(t<1150)cur=['leap',th*.6,{sx:kf(t,[[T0,.82],[1150,1]]),sy:kf(t,[[T0,1.22],[1150,1]])}];
else if(t<1340)cur=['arch',th+62,{}];
else if(t<1990)cur=['tuck',th+28,{}];
else if(t<2930){const pop=kf(t,[[1990,.8],[2130,1.12,'back'],[2300,1]]);cur=['split',(th+540)*.85,{sx:pop,sy:pop}]}
else if(t<3600)cur=['tuck',th+28,{}];
else if(t<T1)cur=['open',th+720,{sy:kf(t,[[3600,.94],[T1,1.1]])}];
else if(t<4520){const u=kf(t,[[T1,1],[4200,-.25,'out'],[4340,0]]);s.pose('land',x0,g+2,{foot:1,sx:1+.2*u,sy:1-.22*u,z:1.06})}
else{const u=(t-4520)/680,hop=Math.abs(Math.sin(u*Math.PI*2))*H*.14*(1-u),pop=kf(t,[[4520,.86],[4700,1.08,'back'],[4860,1]]);s.pose('victory',x0,g-hop,{foot:1,sx:pop,sy:pop})}
if(cur){const[p,rot,o]=cur,fast=(t<1990&&t>1150)||(t>2930&&t<3850);
 if(fast){for(let i=s.trail.length-1,n=0;i>=0&&n<4;i-=2,n++){const q=s.trail[i];s.pose(q.p,q.x,q.y,{rot:q.rot,z:q.z,a:.26-n*.055})}}
 s.trail.push({p,x,y,rot,z});if(s.trail.length>12)s.trail.shift();show(p,rot,o)}
// frozen moment: stars hang in the air around him
if(t>1990&&t<2930){const u=(t-1990)/940;for(let i=0;i<16;i++){const q=i*2.39+u*.7,d=H*(.55+(i%4)*.13)*E.out(Math.min(1,u*3));star(c,x+Math.cos(q)*d,y+Math.sin(q)*d*.85,4+(i%3)*2.5+Math.sin(t/90+i)*1.5,GOLD[i%4],Math.min(1,u*5)*(u>.85?(1-u)/.15:1),q+u)}
 s.text(NAME,x,y-H*.82,H*.26*kf(t,[[2150,0],[2350,1,'back']]),kf(t,[[2150,1],[2750,1],[2930,0]]))}
if(dt.cross(3000))s.trail.length=0;
// touch-down
if(dt.cross(T1)){s.emit(34,i=>({kind:'dust',x:x0+rnd(-22,22),y:g-5,vx:(i%2?1:-1)*rnd(60,300),vy:rnd(-120,0),g:200,born:t,life:rnd(400,800),r:rnd(6,14),col:'#d9bb8c'}));
 s.emit(22,i=>({x:x0,y:g-H*.45,vx:rnd(-260,260),vy:rnd(-360,-60),g:520,born:t,life:rnd(600,1100),r:rnd(4,9),col:GOLD[i%4]}))}
s.ring(x0,g-4,(t-T1)/500,H*1.9,'#f2c14e',11);s.ring(x0,g-4,(t-T1-110)/500,H*1.3,'#fff3c4',7);
if(dt.cross(4560))s.emit(60,i=>({kind:'conf',x:x0+rnd(-10,10),y:g-H*1.05,vx:(cx-x0)*rnd(0,1.6)+rnd(-90,90),vy:rnd(-520,-180),g:700,born:t,life:rnd(900,1500),r:rnd(3,6),spin:rnd(-9,9),col:['#f2c14e','#8a5a2b','#e4572e','#2a9d8f','#fff3c4'][i%5]}));
s.sparks(t)},shake:4050},
// magic: the hat, the wand, then the agency's name flies out
magic:{poses:['magic','reveal','victory'],ms:3900,draw(s,t,dt){const{H,g,c,W}=s,x0=s.x,x=x0+(W/2-x0)*kf(t,[[0,0],[420,.34,'out'],[3450,.34],[3850,0]]),dir=Math.sign(W/2-x0)||-1;
s.shadow(x,0);
if(t<1500){const wob=Math.sin(t/85)*(t>500?3.5:1);s.pose('magic',x,g,{foot:1,rot:wob*.5,sx:kf(t,[[0,.85],[220,1,'back']]),sy:kf(t,[[0,.85],[220,1,'back']])});
 const hx=x+H*.27,hy=g-H*.5;s.halo(hx,hy,H*.5,kf(t,[[500,0],[1450,1]]),t);
 for(let i=0;i<10;i++){const u=((t/600)+i/10)%1,q=i*2.1+t/200;star(c,hx+Math.cos(q)*H*.4*(1-u),hy+Math.sin(q)*H*.3*(1-u),3+4*u,GOLD[i%4],t>450?u:0,q)}}
else{const pop=kf(t,[[1500,.8],[1720,1.08,'back'],[1900,1]]),out=t<3500?'reveal':'victory';
 if(dt.cross(1500)){s.emit(26,i=>({kind:'dust',x:x+H*.3,y:g-H*.55,vx:rnd(-150,150),vy:rnd(-170,60),born:t,life:rnd(450,800),r:rnd(8,18),col:i%2?'#fff3c4':'#e9d3ac'}));
  s.emit(46,i=>({kind:i%2?'conf':undefined,x:x+H*.4,y:g-H*.75,vx:dir*rnd(-60,240),vy:rnd(-430,-90),g:560,born:t,life:rnd(900,1700),r:rnd(3,7),spin:rnd(-9,9),col:GOLD[i%5]}))}
 const u=kf(t,[[1500,0],[2300,1,'out']]),tx=x+H*.45+(W/2-x-H*.45)*u,ty=g-H*.7-H*1.35*u+Math.sin(t/260)*5;
 s.halo(tx,ty,H*.95,kf(t,[[1600,0],[2200,.8],[3300,.8],[3800,0]]),t);
 s.pose(out,x,g,{foot:1,sx:pop,sy:pop});
 s.text(NAME,tx,ty,H*.42*kf(t,[[1500,.1],[2300,1,'back']]),kf(t,[[1500,1],[3300,1],[3800,0]]),Math.sin(t/300)*.06)}
s.sparks(t)}},
// breakdance: down on one hand, spins like a top, springs up dancing
breakdance:{poses:['dance','freeze','crouch','victory'],ms:4300,draw(s,t,dt){const{H,x,g,c,W}=s,X=x+(W/2-x)*kf(t,[[700,0],[1500,.55,'out'],[3000,.55],[3500,0]]);
const beat=Math.abs(Math.sin(t/165));
s.shadow(X,0);
if(t<900){s.pose('dance',X,g-beat*H*.09,{foot:1,sx:Math.floor(t/300)%2?-1:1,sy:1-(1-beat)*.05})}
else if(t<1080)s.pose('crouch',X,g,{foot:1,sy:.9,sx:1.08});
else if(t<2950){const a=kf(t,[[1080,0],[2600,Math.PI*10,'io'],[2950,Math.PI*10]]),co=Math.cos(a),sp=t<2600?1:0;
 for(let n=0;n<3;n++){c.save();c.strokeStyle=GOLD[n];c.lineWidth=3.5-n;c.globalAlpha=sp*.85;c.beginPath();c.ellipse(X,g-H*(.12+n*.3),H*(.55-n*.07),H*.1,0,a+n*2,a+n*2+3.6);c.stroke();c.restore()}
 if(dt.cross(1100)||dt.cross(1700)||dt.cross(2300))s.emit(14,i=>({x:X,y:g-8,vx:rnd(-240,240),vy:rnd(-220,-40),g:500,born:t,life:rnd(400,800),r:rnd(3,7),col:GOLD[i%4]}));
 if(sp){s.pose('freeze',X,g,{foot:1,sx:Math.cos(a-.6),a:.25});}
 s.pose('freeze',X,g,{foot:1,sx:sp?(Math.abs(co)<.12?.12*(co<0?-1:1):co):1,z:1.04});
 if(!sp){s.ring(X,g-4,(t-2600)/350,H*1.2,'#f2c14e',7)}}
else if(t<3500){const u=(t-2950)/550;s.pose('dance',X,g-Math.sin(u*Math.PI)*H*.55,{foot:1,rot:u*360*(x>W/2?-1:1)*0+Math.sin(u*Math.PI*2)*8})}
else{const pop=kf(t,[[3500,.88],[3700,1.07,'back'],[3850,1]]);s.pose('victory',X,g,{foot:1,sx:pop,sy:pop});
 if(dt.cross(3550))s.emit(30,i=>({x:X,y:g-H,vx:rnd(-200,200),vy:rnd(-300,-60),g:450,born:t,life:rnd(500,900),r:rnd(4,8),col:GOLD[i%4]}))}
s.sparks(t)}},
// dozing when nobody is around
sleep:{poses:['sleep'],ms:1e9,draw(s,t){const{H,x,g}=s,br=Math.sin(t/650);s.shadow(x,0);s.pose('sleep',x,g,{foot:1,sy:1+br*.025,sx:1-br*.012});
for(let i=0;i<3;i++){const u=((t/2600)+i/3)%1;s.text('z',x+(s.x>s.W/2?-1:1)*H*(.12+u*.35),g-H*(.75+u*.65),H*(.09+u*.13),Math.sin(u*Math.PI)*.95,Math.sin(t/500+i)*.2)}}},
// woken: a start, a hop, then a kiss of welcome
wake:{poses:['startle','kiss'],ms:2100,draw(s,t,dt){const{H,x,g,c}=s,hop=t<650?Math.sin(clamp(t/650)*Math.PI)*H*.45:0;s.shadow(x,hop);
if(t<800){s.pose('startle',x,g-hop,{foot:1,rot:Math.sin(t/40)*4*(1-t/800)});s.text('!',x,g-H*1.2-hop,H*.3*kf(t,[[0,0],[150,1,'back']]),1)}
else{const pop=kf(t,[[800,.9],[1000,1.05,'back'],[1150,1]]);s.pose('kiss',x,g,{foot:1,sx:pop,sy:pop});
 if(dt.cross(850))s.emit(9,i=>({x:x+rnd(-14,14),y:g-H*.6,vx:rnd(-50,50),vy:rnd(-130,-50),born:t+i*70,life:1000,r:rnd(5,9),col:i%2?'#e4572e':'#f2c14e',kind:'heart'}))}
for(const p of s.parts){const u=(t-p.born)/p.life,d=(t-p.born)/1000;if(u<0||u>1)continue;const X=p.x+p.vx*d+Math.sin(d*8+p.r)*4,Y=p.y+p.vy*d,r=p.r;c.save();c.globalAlpha=1-u;c.fillStyle=p.col;c.beginPath();c.moveTo(X,Y+r);c.bezierCurveTo(X-r*1.6,Y-r*.2,X-r*.7,Y-r*1.3,X,Y-r*.4);c.bezierCurveTo(X+r*.7,Y-r*1.3,X+r*1.6,Y-r*.2,X,Y+r);c.fill();c.restore()}}},
// points at the button that reaches us
point:{poses:['point'],ms:2600,draw(s,t){const{H,x,g}=s,left=(s.tx??0)<x,nudge=Math.sin(t/140)*H*.035*(t>300?1:0),pop=kf(t,[[0,.85],[230,1.05,'back'],[360,1]]);
s.shadow(x,0);s.pose('point',x+(left?-nudge:nudge),g,{foot:1,sx:(left?-1:1)*pop,sy:pop});
if(s.tx!=null&&s.tx>0&&s.tx<s.W)for(let n=0;n<2;n++){const u=(t/800+n/2)%1;s.c.save();s.c.globalAlpha=(1-u)*.9;s.c.strokeStyle='#f2c14e';s.c.lineWidth=3;s.c.beginPath();s.c.arc(s.tx,s.ty,24+u*22,0,7);s.c.stroke();s.c.restore()}}}};

window.LamsaActs={load:n=>load(ACTS[n]?ACTS[n].poses:POSES),
// play(name, {pic, host, target, shake}) -> {done, stop}
play(name,{pic,host=document.body,target,shake}){const act=ACTS[name];let raf,s,dead=false,end;
const done=new Promise(r=>end=r),W0=document.documentElement.clientWidth,onSize=()=>{if(document.documentElement.clientWidth!==W0)stop()};
const stop=()=>{if(dead)return;dead=true;cancelAnimationFrame(raf);if(s){s.cv.remove();pic.style.visibility=''}removeEventListener('scroll',stop);removeEventListener('resize',onSize);end()};
load(act.poses).then(()=>{if(dead)return;if(!pic.offsetHeight)return stop();s=stage(pic,host);
if(target){const r=target.getBoundingClientRect();if(r.width){s.tx=r.left+r.width/2-s.bx;s.ty=r.top+r.height/2-s.by}}
let t0,prev=-1,shook=false;const frame=now=>{if(dead)return;t0??=now;const t=name==='_'?0:(window.__actClock?window.__actClock():now-t0);
s.c.clearRect(0,0,s.W,s.Ht);act.draw(s,t,{cross:v=>prev<v&&t>=v});prev=t;pic.style.visibility='hidden';
if(act.shake&&!shook&&t>=act.shake){shook=true;shake?.animate([{translate:'0 0'},{translate:'0 7px'},{translate:'0 -4px'},{translate:'0 2px'},{translate:'0 0'}],{duration:300})}
if(t<act.ms)raf=requestAnimationFrame(frame);else stop()};raf=requestAnimationFrame(frame);
addEventListener('scroll',name==='point'?stop:()=>{},{passive:true});addEventListener('resize',onSize)});
return{done,stop}}};
})();
