const $=id=>document.getElementById(id), set=(id,t)=>$(id).textContent=t;
const press=(id,v)=>$(id).setAttribute('aria-pressed',String(!!v));
const clamp=(v,a,b)=>Math.min(b,Math.max(a,v));
const warm='#ffbf71',cool='#78dce5', ink=d=>'25'.includes(d)?warm:cool;
const cached=new Map(),digits=d=>MASKS[d].cells;
const home=[Math.PI/4,Math.asin(1/Math.sqrt(3))], pi=Math.PI;
let pre='',cycle='22222222',style='repeat',offset=0,chosen=0,preset='thread';
let [yaw,pitch]=home, view='oblique',spin=false,guide=true,last=0,frame=0,zoom=1;
const digit=j=>j<pre.length?pre[j]:cycle[(j-pre.length)%cycle.length];
const word=(j,n)=>Array.from({length:n},(_,i)=>digit(j+i)).join('');
const eight=()=>word(0,8);
function gcd(a,b){while(b)[a,b]=[b,a%b];return a<0n?-a:a}
function fraction(a,b){
  const k=gcd(a,b);
  return b===k?String(a/k):String(a/k)+'/'+String(b/k)
}
function series(base,coeff,n=0){
  const prefix=word(n,Math.max(0,pre.length-n));
  const period=word(Math.max(n,pre.length),cycle.length);
  const val=s=>[...s].reduce((a,d)=>base*a+BigInt(coeff(d)),0n);
  const f=base**BigInt(period.length)-1n;
  return fraction(val(prefix)*f+val(period),base**BigInt(prefix.length)*f)
}
const hit=n=>series(8n,d=>d,n);
const moment=()=>series(512n,d=>MASKS[d].height14);
function tvalue(n){
  let t=0;
  for(let j=19;j>=0;j--)t=(Number(digit(n+j))+t)/8;
  return t
}
function decide(){
  let j=Math.max(pre.lastIndexOf('3'),pre.lastIndexOf('4'))+1;
  if(/[34]/.test(cycle))return ['Cantor dust','A breaking digit keeps returning. Every connected component shrinks to one point.'];
  if(j===0)return ['Path connected','Every level joins up. A continuous path runs between any two points.'];
  let c=1n,m=1n,e=0n;
  for(let n=1;n<=j;n++){c=4n*m-e;e=150n*m+2n*e;m*=112n}
  const text=String(c).length>24?'A finite collection of components':c.toLocaleString('en-US')+' components';
  return [text,'The final break is at level '+j+'. From there, each smaller copy stays connected.']
}
function fail(message){$('warn').hidden=false;set('warn',message)}
function decode(str){
  const fromM=$('quantity').value==='moment';
  const m=/^\s*([+-]?\d+)\s*\/\s*(\d+)\s*$/.exec(str);
  if(!m||m[1].length+m[2].length>12000)return fail(fromM?'Use a fraction such as −75/511.':'Use a fraction such as 2/7 or 4/7.');
  let a=BigInt(m[1]),b=BigInt(m[2]);
  if(!b)return fail('The denominator must be positive.');
  if(!fromM&&(a<=0n||a>=b))return fail('Enter a fraction strictly between 0 and 1.');
  const key=fraction(a,b);
  let s='',seen=new Map();
  while(!seen.has(a)){
    if(s.length>=2048)return fail('The period exceeds the explorer’s 2,048-step limit. The position has not been classified.');
    seen.set(a,s.length);
    if(fromM){
      a*=512n;
      const digit='2345'.split('').find(d=>{
        const diff=511n*(a-BigInt(MASKS[d].height14)*b);
        return diff>=-411n*b&&diff<=411n*b
      });
      if(!digit)return fail('Moment outside the allowed intervals at level '+(s.length+1)+'. The previous shape remains on screen.');
      a-=BigInt(MASKS[digit].height14)*b;s+=digit
    }else{
      a*=8n;let d=a/b;a%=b;
      if(d<2n||d>5n)return fail('No matching shape. Level '+(s.length+1)+' has digit '+d+', outside 2–5. The previous shape remains on screen.');
      s+=d
    }
  }
  const j=seen.get(a);
  pre=s.slice(0,j);cycle=s.slice(j);style='custom';
  if(j===0&&8%cycle.length===0)program(eight(),'repeat');
  else if(j<=7&&cycle.length===1)program(eight(),'hold');
  if(key!==(fromM?moment():hit(0)))throw Error('Fraction mismatch');
  preset='';chosen=offset=0;refresh()
}
$('pos').onsubmit=e=>{e.preventDefault();decode($('fraction').value.replaceAll('−','-'))};
$('quantity').onchange=()=>refresh();
function program(s,mode){
  if(mode==='repeat'){pre='';cycle=s}
  if(mode==='hold'){pre=s.slice(0,-1);cycle=s.at(-1)}
  if(mode==='custom'){
    const tail=word(8,Math.max(pre.length-8,0)),next=word(Math.max(8,pre.length),cycle.length);
    pre=s+tail;cycle=next;
  }
  style=mode
}
function edit(i,d){
  let s=eight();
  program(s.slice(0,i)+d+s.slice(i+1),style);
  preset='';chosen=i;offset=0;
  refresh()
}
function select(id,s){
  preset=id;program(s,'repeat');offset=0;chosen=id==='break'?4:0;
  reset();refresh()
}
function displayName(){
  const s=pre+cycle;
  if(preset==='break')return 'Hidden break';
  if(new Set(s).size===1)return {2:'Thread',3:'Reflected Dust',4:'Dust',5:'Reflected Thread'}[s[0]];
  return !/[34]/.test(s)?'Connected variation':/[34]/.test(cycle)?'Dust variation':'Separate worlds'
}
function refresh(){
  $('warn').hidden=true;
  const s=eight(),c=ink(digit(offset));
  document.documentElement.style.setProperty('--accent',c);
  for(let id of ['thread','dust','break','random'])press(id,id===preset);
  for(let id of ['hold','repeat'])press(id,id===style);
  const matched=!/[35]/.test(pre+cycle);
  $('shadow').disabled=matched;
  set('shadow',matched?'Shadows matched':'Match shadows');
  const byMoment=$('quantity').value==='moment';
  $('fraction').value=byMoment?moment():hit(0);
  $('fraction').title=byMoment?'Exact value of 14 times the third central moment of x + y − 2z':hit(0)+' of the diagonal from the low corner';
  set('read','0.'+s+'…₈'+(style==='custom'?'   ·   input tail retained':''));
  const [title,fact]=decide();
  set('property',title);
  set('fact',preset==='break'?'The first four levels agree with Thread. Level 5 breaks the paths, and the break repeats every eight levels.':fact);
  set('shadows',matched?'Match Thread':'Differ from Thread');
  const M=moment();
  let mval=0;
  for(let j=12;j>=0;j--)mval=(mval+MASKS[digit(j)].height14)/512;
  set('moment',M.length>26?'≈ '+mval.toFixed(10):M);
  $('moment').title=M;
  set('level',offset?'Inside a copy  /  level '+(offset+1)+' onwards':'Whole object  /  3 levels shown');
  set('name',offset?'Level '+(offset+1)+' · '+({2:'Thread',3:'Reflected Dust',4:'Dust',5:'Reflected Thread'})[digit(offset)]:displayName());
  set('descr',offset?'This copy starts at '+word(offset,3)+'. Its own diagonal hit is '+shorten(hit(offset))+'.':preset==='break'?'Looks like Thread at this depth. Inspect level 5 to find the break.':'The marked point is '+shorten(hit(0))+' of the way along the diagonal.');
  set('inspect',offset?'Whole object':chosen?'Inspect level '+(chosen+1):'Inspect level 2');
  for(let i=0;i<8;i++){
    let col=$('digits').children[i];col.classList.toggle('here',i===chosen);
    [...col.children].slice(1).forEach(b=>b.setAttribute('aria-pressed',String(b.textContent===s[i])))
  }
  paintRuler();updates()
}
function shorten(s){return s.length>32?s.slice(0,15)+'…':s}
function updates(){
  for(let id of ['oblique','diag','X','Y','Z'])press(id,id===view);
  press('line',guide&&view==='oblique');press('orbit',spin);set('orbit',spin?'Ⅱ Pause':'▷ Orbit');
  const flat=['X','Y','Z'].includes(view);
  const hint=flat?'Unshaded axis projection. The guide is hidden.':view==='diag'?'Looking along the diagonal. Vertical mass gives the third moment.':'Drag to turn · Scroll or pinch to zoom · Select a level number to look inside';
  set('hint',hint);redraw()
}
function paintRuler(){
  const r=$('ruler'),W=r.clientWidth,H=r.clientHeight;if(!W||!H)return;
  const ctx=r.getContext('2d'),scale=2;
  r.width=scale*W;r.height=scale*H;ctx.scale(scale,scale);
  const pad=12,width=W-2*pad,t=tvalue(0),x=v=>pad+width*((7*v-2)/3);
  ctx.fillStyle='#34414f';ctx.fillRect(pad,26,width,1);
  const mark=(a,d,n)=>{
    let u=x(a+2/7/8**n),v=x(a+5/7/8**n);
    ctx.fillStyle=ink(d);ctx.globalAlpha=n===1?.55:1;
    ctx.fillRect(u,29+6*(n-1),Math.max(.6,v-u),n===1?4:3);
    if(n===1){
      ctx.font='12px Consolas, monospace';ctx.textAlign='center';
      ctx.globalAlpha=1;ctx.fillText(d,(u+v)/2,18)
    }
    if(n<3)for(let j=2;j<=5;j++)mark(a+j/8**(n+1),j,n+1)
  };
  for(let j=2;j<=5;j++)mark(j/8,j,1);
  ctx.textAlign='left';ctx.fillStyle='#aab5c3';ctx.font='12px Consolas,monospace';
  ctx.fillText('2/7',0,70);ctx.textAlign='right';ctx.fillText('5/7',W,70);
  ctx.textAlign='center';ctx.fillText('Allowed positions',W/2,70);
  let xx=x(t);ctx.strokeStyle='white';ctx.lineWidth=1.5;
  ctx.beginPath();ctx.moveTo(xx,22);ctx.lineTo(xx,52);ctx.stroke();
  ctx.beginPath();ctx.arc(xx,24,3.3,0,2*pi);ctx.fillStyle='white';ctx.fill()
}
function rulerPoint(x){
  let v=(2+3*clamp((x-12)/($('ruler').clientWidth-24),0,1))/7;
  let s='';
  for(let i=0;i<8;i++){
    const d=clamp(Math.floor(v*8),2,5);
    s+=d;v=clamp(v*8-d,2/7,5/7)
  }
  preset='';program(s,'hold');offset=chosen=0;refresh()
}
$('ruler').onpointerdown=e=>{rulerPoint(e.offsetX)};
$('ruler').onkeydown=e=>{
  if(!['ArrowRight','ArrowLeft'].includes(e.key))return;
  e.preventDefault();edit(chosen,String(clamp(+digit(chosen)+(e.key==='ArrowRight'?1:-1),2,5)))
};
function inspect(i){chosen=i;offset=i;refresh()}
$('inspect').onclick=()=>{if(offset){offset=0;refresh()}else inspect(chosen||1)};
for(let i=0;i<8;i++){
  const col=document.createElement('div');col.className='column';
  const label=document.createElement('button');label.className='which';label.textContent=i+1;
  label.title='View from level '+(i+1);label.onclick=()=>inspect(i);
  col.append(label);
  for(const d of '2345'){
    const btn=document.createElement('button');btn.textContent=d;
    btn.style.setProperty('--ink',ink(d));btn.setAttribute('aria-label','Level '+(i+1)+' digit '+d);
    btn.onclick=()=>edit(i,d);col.append(btn)
  }
  $('digits').append(col)
}
for(let id of ['repeat','hold'])$(id).onclick=()=>{program(eight(),id);preset='';refresh()};
$('shadow').onclick=()=>{
  const lock=s=>s.replaceAll('3','4').replaceAll('5','2');
  pre=lock(pre);cycle=lock(cycle);preset='';refresh()
};
$('thread').onclick=()=>select('thread','22222222');
$('dust').onclick=()=>select('dust','44444444');
$('break').onclick=()=>select('break','22224222');
$('random').onclick=()=>select('random',Array.from({length:8},()=>2+Math.floor(Math.random()*4)).join(''));
function camera(){
  const cv=$('art'),w=cv.clientWidth,h=cv.clientHeight,px=clamp(devicePixelRatio,1.4,2);
  const W=Math.round(w*px),H=Math.round(h*px);
  if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H}
  let ctx=cv.getContext('2d');
  let a=Math.cos(yaw),b=Math.sin(yaw),c=Math.cos(pitch),d=Math.sin(pitch);
  if(view==='X'){a=0;b=1;c=1;d=0}
  if(view==='Y'){a=1;b=0;c=1;d=0}
  if(view==='Z'){a=1;b=0;c=0;d=1}
  const line=guide&&view==='oblique';
  let ox=0,oy=0,s=1;
  function point(x,y,z){return [ox+s*(a*x+b*y),oy+s*(b*d*x-a*d*y-c*z)]}
  const L=t=>point(t-.5,t-.5,t-.5);
  const pts=digits(digit(offset)).map(v=>point(...v.map(x=>(x-3.5)/8)));
  if(line)pts.push(L(0),L(1));
  const [l,r,top,bot]=[0,1].flatMap(k=>[Math.min(...pts.map(p=>p[k])),Math.max(...pts.map(p=>p[k]))]);
  s=Math.min(.96*W/(r-l+.145),.98*H/(bot-top+.145))*zoom;
  ox=W/2-s*(l+r)/2;oy=H/2-s*(top+bot)/2;
  return {W,H,ox,oy,s,a,b,c,d,ctx,px,line,L}
}
function lineOverlay(cam){
  let {ctx,L,px}=cam;
  const [u,v]=L(0),[U,V]=L(1),[x,y]=L(tvalue(offset));
  ctx.save();ctx.lineCap='round';ctx.beginPath();ctx.moveTo(u,v);ctx.lineTo(U,V);
  ctx.strokeStyle='#04080ca8';ctx.lineWidth=3*px;ctx.stroke();
  ctx.setLineDash([4*px,4*px]);ctx.strokeStyle='#f8f6e9dd';ctx.lineWidth=1.1*px;ctx.stroke();ctx.setLineDash([]);
  for(let [a,b,n] of [[u,v,0],[U,V,1]]){
    ctx.fillStyle='#080b11';ctx.strokeStyle='#dae1ec';ctx.lineWidth=1*px;
    ctx.beginPath();ctx.arc(a,b,4*px,0,2*pi);ctx.fill();ctx.stroke();
    ctx.font=(12*px)+'px Consolas, monospace';ctx.textAlign='center';
    ctx.lineWidth=3*px;ctx.strokeStyle='#090c12';ctx.strokeText(String(n),a,b+(b>cam.H/2?-10:18)*px);
    ctx.fillStyle='#e0e6ee';ctx.fillText(String(n),a,b+(b>cam.H/2?-10:18)*px)
  }
  ctx.beginPath();ctx.arc(x,y,9*px,0,2*pi);
  ctx.lineWidth=2*px;ctx.strokeStyle='white';ctx.fillStyle='#080c13';ctx.fill();ctx.stroke();
  ctx.fillStyle=ink(digit(offset));ctx.beginPath();ctx.arc(x,y,4.2*px,0,2*pi);ctx.fill();ctx.restore()
}
function paint(){
  const cam=camera();mass(cam,word(offset,3),'25'.includes(digit(offset))?0:1);
  if(cam.line)lineOverlay(cam)
}
function draw(t){
  frame=0;
  if(spin){if(last)yaw+=Math.min(t-last,130)*.00032;last=t}
  paint();if(spin)redraw()
}
function redraw(){if(!frame)frame=requestAnimationFrame(draw)}
function halt(){spin=false;last=0}
function reset(){halt();[yaw,pitch]=home;zoom=1;view='oblique';guide=true}
for(const id of ['oblique','diag','X','Y','Z'])$(id).onclick=()=>{
  reset();view=id;
  if(id==='diag'){yaw=3*pi/4;pitch=Math.asin(1/Math.sqrt(3))}
  if(id==='X'||id==='Y'||id==='Z'){yaw=id==='X'?pi/2:0;pitch=id==='Z'?pi/2:0}
  updates()
};
$('line').onclick=()=>{if(view!=='oblique')reset();else guide=!guide;updates()};
$('orbit').onclick=()=>{spin=!spin;last=0;view='oblique';updates()};
$('more').onclick=()=>{halt();updates();$('notes').showModal()};
$('close').onclick=()=>$('notes').close();
$('notes').onclick=e=>{if(e.target===$('notes'))$('notes').close()};
$('save').onclick=()=>{
  paint();const a=document.createElement('a');
  a.download='Parallax-II-'+eight()+'-level-'+(offset+1)+'.png';a.href=$('art').toDataURL();a.click()
};
const touches=new Map(),cv=$('art');
function gap(){const [p,q]=touches.values();return Math.max(1,Math.hypot(p.x-q.x,p.y-q.y))}
function turn(dx,dy){halt();yaw+=dx;pitch=clamp(pitch+dy,-pi/2,pi/2);view='oblique';updates()}
cv.onpointerdown=e=>{cv.setPointerCapture(e.pointerId);touches.set(e.pointerId,{x:e.clientX,y:e.clientY})};
cv.onpointermove=e=>{
  const p=touches.get(e.pointerId);if(!p)return;
  let dx=e.clientX-p.x,dy=e.clientY-p.y,dist=touches.size===2?gap():0;
  p.x=e.clientX;p.y=e.clientY;
  if(dist){zoom=clamp(zoom*gap()/dist,.55,5);redraw()}else if(dx||dy)turn(-.007*dx,.007*dy)
};
cv.onlostpointercapture=cv.onpointerup=cv.onpointercancel=e=>touches.delete(e.pointerId);
cv.onwheel=e=>{e.preventDefault();zoom=clamp(zoom*Math.exp(-.0013*e.deltaY),.55,5);redraw()};
cv.onkeydown=e=>{
  const delta={ArrowLeft:[-.12,0],ArrowRight:[.12,0],ArrowUp:[0,-.12],ArrowDown:[0,.12]}[e.key];
  if(delta){e.preventDefault();turn(...delta)}
};
new ResizeObserver(()=>{redraw();paintRuler()}).observe($('space'));
window.addEventListener('resize',()=>{redraw();paintRuler()});
refresh();
