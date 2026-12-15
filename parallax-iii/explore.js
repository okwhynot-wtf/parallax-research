const $=id=>document.getElementById(id),all=q=>[...document.querySelectorAll(q)];
const set=(id,s)=>$(id).textContent=s,active=(el,v)=>el.setAttribute('aria-pressed',String(!!v));
const clamp=(v,l,r)=>Math.min(r,Math.max(l,v));
const repeat=(s,n)=>s.repeat(Math.ceil(n/s.length)).slice(0,n);
const mapDigits=(s,f)=>Array.from(s,f).join('');
const octal=s=>Array.from(s).reduceRight((x,k)=>(x+(+k))/8,0);
const toZ=s=>mapDigits(s,k=>DATA.inverse[k]);
const toCode=s=>mapDigits(s,k=>Math.max(...DATA.line[k]));
function rational(s){
  let a=BigInt('0o'+s),b=8n**BigInt(s.length)-1n;
  let m=a,n=b;while(n)[m,n]=[n,m%n];
  return String(a/m)+'/'+String(b/m)
}
// Random access to the concatenation of all words in shortlex order.
// Index calculations are exact even for the 32-level requests.
function sequence(n,m,alpha){
  const b=BigInt(alpha.length);
  let len=1n,pow=b,res='';
  while(n>=len*pow){n-=len*pow;len++;pow*=b}
  while(res.length<m){
    let rank=n/len,skip=Number(n%len);
    let block=rank.toString(Number(b)).padStart(Number(len),'0');
    res+=mapDigits(block.slice(skip),j=>alpha[j]);
    n+=len-BigInt(skip);
    if(n===len*pow){n=0n;len++;pow*=b}
  }
  return res.slice(0,m)
}
function locate(s,alpha){
  const b=BigInt(alpha.length);
  let n=0n,r=0n;
  for(let j=0;j<s.length;j++){
    const idx=alpha.indexOf(s[j]);
    if(idx<0)throw Error('Invalid target');
    r=b*r+BigInt(idx);n+=BigInt(j)*b**BigInt(j)
  }
  return n+BigInt(s.length)*r
}
const home=[3*Math.PI/4,Math.asin(1/Math.sqrt(3))];
let [yaw,pitch]=home,axis='',factor=1,guide=true,spin=false,run=false,drag=false;
let mode='catalogue',sample='1',alpha='2345',depth=0n,goal='2',layer='p',phase=0;
const atQ=()=>mode==='zoom'&&$('focus').value==='Q';
let raf=0,last=0,move=null,runner=0;
const layers={
  p:['Private to Thread','pppp',40,'Among the four rules, 40 cells in Thread belong to Thread’s rule alone. Keep only these at every level. Away from grid boundaries, each remaining point singles out Thread by membership alone.','Every member has a set of unique points of this dimension, even a dust. Its natural mass is zero. The display includes boundary limits, which can have two addresses.'],
  s:['Private with fixed shadows','ssss',64,'Restrict the search to shapes with all three of Thread’s axial shadows. This leaves rules 2 and 4. Exactly 64 cells in Thread exclude rule 4.','Here the unique points have dimension exactly two. Their fractal geometry does not imply a smooth surface. The display includes the grid boundary limits.'],
  c:['Shared by everyone','cccccc',6,'Six cells belong to every rule. Repeating them gives the exact intersection of every member of the four-rule family, including Thread and Dust.','The points in this small set tell us nothing about which member they came from. Any sequence of the four rules can pass through each of them.'],
  u:['The whole family','uuu',286,'Combine all cells that occur in any rule. The resulting 286 contractions make one connected, exactly self-similar spatial fractal containing the entire family.','An address in this union can always be assigned an admissible rule at each level. This proves equality with the union of all individual members. Zooming into this whole set by its grid reproduces itself.']
};
const names={'2':'Thread','3':'Reflected Dust','4':'Dust','5':'Reflected Thread'};
function position(n=depth){
  const w=mode==='zoom'?sequence(n,64,alpha):repeat(toCode(sample),64);
  return {w,z:toZ(w)}
}
function draw(t){
  raf=0;
  // Browsers can briefly expose a zero-sized viewport while resizing.
  // The ResizeObserver requests a new frame as soon as layout is available.
  if(!$('left').clientWidth||!$('left').clientHeight)return;
  if(spin){if(last)yaw+=Math.min(t-last,120)*.00039;last=t}
  let travel=null;
  if(move){
    const k=clamp((t-move.start)/1050,0,1);
    if(k>=1){depth++;move=null;info();schedule()}
    else travel={t:k*k*(3-2*k)}
  }
  const quick=!!(drag||spin||travel);
  const p=mode==='owners'?null:position();
  paint($('left'),'222',0,p,travel?{...travel,word:'222'}:null,quick);
  paint($('right'),p?p.w.slice(0,3):layers[layer][1],1,p,travel?{...travel,word:p.w.slice(1,4)}:null,quick);
  if(spin||move)refresh()
}
function refresh(){if(!raf)raf=requestAnimationFrame(draw)}
function animate(){
  if(move)return;
  if(matchMedia('(prefers-reduced-motion: reduce)').matches){depth++;info();schedule();return}
  move={start:performance.now()};refresh()
}
function schedule(){
  clearTimeout(runner);
  if(run)runner=setTimeout(animate,850)
}
function halt(){
  run=false;move=null;clearTimeout(runner);set('auto','Play');active($('auto'),false);refresh()
}
const sectionDigits='1235';
const section=Array.from({length:4096},(_,i)=>{
  const s=mapDigits(i.toString(4).padStart(6,'0'),j=>sectionDigits[j]);
  return [octal(s)/(1-8**-6),s]
});
function rail(){
  const cv=$('rail'),w=cv.clientWidth,h=cv.clientHeight,px=2;
  if(!w)return;
  cv.width=w*px;cv.height=h*px;
  const ctx=cv.getContext('2d');ctx.scale(px,px);
  const pos=t=>10+(w-20)*(t-1/7)*7/4;
  for(let i=0;i<4;i++){
    const x=pos((+sectionDigits[i]+1/7)/8),r=pos((+sectionDigits[i]+5/7)/8);
    ctx.fillStyle='#202931';ctx.fillRect(x,4,r-x,22);
    ctx.fillStyle='#bfc8d5';ctx.font='13px Consolas,monospace';ctx.textAlign='center';
    ctx.fillText(sectionDigits[i]+'…',(x+r)/2,48);
    ctx.strokeStyle='#5e7180';ctx.beginPath();ctx.moveTo(x,29);ctx.lineTo(r,29);ctx.stroke()
  }
  ctx.fillStyle='#ffbf75';
  for(const [t] of section)ctx.fillRect(pos(t)-.42,4,.84,22);
  const x=pos(octal(repeat(sample,25)));
  ctx.fillStyle='#fff';ctx.fillRect(x-1,0,2,33);
  ctx.beginPath();ctx.arc(x,15,5,0,7);ctx.fill();ctx.strokeStyle='#10141b';ctx.lineWidth=2;ctx.stroke()
}
function pick(ev){
  const rect=$('rail').getBoundingClientRect(),t=1/7+4/7*(ev.clientX-rect.left-10)/(rect.width-20);
  const [val,s]=section.reduce((a,b)=>Math.abs(a[0]-t)<Math.abs(b[0]-t)?a:b);
  sample=[...s].every(x=>x===s[0])?s[0]:s;
  $('sample').value=sample;info()
}
$('rail').onpointerdown=e=>{$('rail').setPointerCapture(e.pointerId);pick(e)};
$('rail').onpointermove=e=>{if($('rail').hasPointerCapture(e.pointerId))pick(e)};
$('address').onsubmit=e=>{e.preventDefault();sample=$('sample').value;info()};
$('random').onclick=()=>{sample=Array.from({length:6},()=>sectionDigits[Math.random()*4|0]).join('');$('sample').value=sample;info()};
function zoomText(p){
  set('depth',depth.toLocaleString('en-US'));
  $('back').disabled=depth===0n;
  const compare=repeat(goal,p.w.length+phase).slice(phase);
  let m=0;while(m<compare.length&&p.w[m]===compare[m])m++;
  $('reveal').hidden=!m||m===compare.length;
  $('reveal').onclick=()=>{halt();depth+=BigInt(m);phase=(phase+m)%goal.length;info()};
  set('reveal','First difference · +'+m);
  $('progress').innerHTML=Array.from(p.w.slice(0,16),(x,i)=>i<m?'<b>'+x+'</b>':'<span>'+x+'</span>').join('')+'…';
  set('atPoint',atQ()?'On the right, t = 0.'+p.w.slice(0,10)+'…₈. Each zoom drops one digit. The remaining digits identify the whole new view.':'P now has z = 0.'+p.z.slice(0,10)+'…₈. Each step enlarges the grid cell containing the same original P.');
  const target=names[goal]||('0.'+compare.slice(0,goal.length)+'…₈');
  let bound='Their very first rules differ. The shapes are at least 1/28 of a cube width apart.';
  if(m){
    // Round the bound upwards with slack for floating-point roundoff.
    const exact=Math.sqrt(3)/8**m,unit=10**(Math.floor(Math.log10(exact))-2);
    const val=Math.ceil(exact/unit+1e-8)*unit;
    const fmt=val>=.001?Number(val.toPrecision(3)).toString():val.toExponential(2).replace('e-',' × 10⁻').replace(/⁻(\d+)$/,(_,s)=>'⁻'+mapDigits(s,d=>'⁰¹²³⁴⁵⁶⁷⁸⁹'[d]));
    bound='The shapes differ by at most '+fmt+' cube widths in Hausdorff distance.'
  }
  set('result',target+' · '+(m===compare.length?'at least ':'')+m+' matching '+(m===1?'level':'levels')+'. '+bound)
}
function info(){
  const cat=mode==='catalogue',deep=mode==='zoom',pts=mode==='owners';
  all('[data-tab]').forEach(b=>{active(b,b.dataset.tab===mode);$(b.dataset.tab).hidden=b.dataset.tab!==mode});
  $('enter').hidden=!cat;$('family').hidden=!deep;$('legend').hidden=pts||!!axis||!guide;$('guide').hidden=pts;
  $('guide').disabled=!!axis;
  $('pLabel').hidden=atQ();
  set('qLabel',atQ()?'Q   Diagonal hit in each shape':'Q   Diagonal hit');
  active($('guide'),guide&&!axis);active($('spin'),spin);
  all('[data-axis]').forEach(b=>active(b,b.dataset.axis===axis));
  set('aMetric','222222…');set('aCaption','Path connected · linked curves at every scale');
  const p=position();
  if(cat){
    set('title','One line through Thread holds the family');
    set('desc','Choose a height on the dotted line. The white point belongs to both shapes. Its height chooses the entire fractal on the right.');
    const code=toCode(sample);
    const constant=[...code].every(x=>x===code[0]);
    set('bTitle',constant?names[code[0]]:/[34]/.test(code)?'Periodic dust':'Connected mixture');
    set('bMetric',p.w.slice(0,6)+'…');
    set('bCaption',(/[34]/.test(code)?'Cantor dust':'Path connected')+' · '+(/[35]/.test(code)?'same diffraction':'same diffraction and three shadows'));
    set('heightWord','0.'+p.z.slice(0,12)+'…₈');set('hitWord','0.'+p.w.slice(0,12)+'…₈');
    set('heightVal',rational(sample));set('hitVal',rational(code));rail()
  }else if(deep){
    set('title','How close can dust come to Thread?');
    set('desc','The rules of this dust list every finite word in order of length. Zooms can approach any family member. At every finite depth the shape is still dust.');
    set('bTitle','Universal dust');set('bMetric',p.w.slice(0,8)+'…');
    set('bCaption',alpha==='24'?'Same diffraction and three shadows at every depth':'Same diffraction at every depth');
    zoomText(p)
  }else{
    set('title','How much can one point tell us?');
    set('desc','Some points belong to just one shape. Others lie in every shape in the family. Compare those sets with the original Thread.');
    all('[data-layer]').forEach(b=>active(b,b.dataset.layer===layer));
    const [title,w,n,why,what]=layers[layer];
    set('bTitle',title);set('bMetric',n+' cells per level');
    set('bCaption',({p:'Unique among four rules, apart from possible boundary points',s:'Unique among two rules, apart from possible boundary points',c:'Intersection of every member',u:'Union of every member'})[layer]);
    set('dimension',(Math.log(n)/Math.log(8)).toFixed(6));
    set('layerInfo',why);set('layerText',what)
  }
  const q=pts?layers[layer][1]:'222';
  set('resolution',axis?'Unshaded '+axis+' projection · markers hidden · finite cell centres':(pts?'Levels 3 and '+q.length+(['s','u'].includes(layer)?' · sampled right view':''):'Three levels · 1,404,928 centres per shape')+' · depth shading');
  refresh()
}
function show(tab){halt();mode=tab;axis='';guide=true;factor=1;info()}
all('[data-tab]').forEach(b=>b.onclick=()=>show(b.dataset.tab));
$('enter').onclick=()=>{show('zoom');$('zoom').scrollIntoView({block:'nearest'})};
all('[data-layer]').forEach(b=>b.onclick=()=>{layer=b.dataset.layer;info()});
all('[data-axis]').forEach(b=>b.onclick=()=>{axis=axis===b.dataset.axis?'':b.dataset.axis;spin=false;factor=1;info()});
$('guide').onclick=()=>{guide=!guide;info()};
$('spin').onclick=()=>{spin=!spin;last=0;axis='';info()};
$('home').onclick=()=>{[yaw,pitch]=atQ()?[Math.PI/4,home[1]]:home;axis='';spin=false;factor=1;info()};
function jump(code){
  halt();goal=code;phase=0;$('goal').value=code;
  const target=repeat(code,Number($('precision').value));
  depth=locate(target,alpha);info()
}
for(let i=1;i<=32;i++)$('precision').add(new Option(i+' '+(i===1?'level':'levels'),i));
$('precision').value='6';
function constraints(){
  $('goal').pattern='['+alpha+']+';$('goal').title='Use digits '+[...alpha].join(', ')+' only'
}
constraints();
$('branch').onchange=()=>{halt();alpha=$('branch').value;constraints();goal='2';phase=0;$('goal').value=goal;depth=0n;info()};
$('focus').onchange=()=>{
  halt();axis='';spin=false;guide=true;factor=1;
  [yaw,pitch]=atQ()?[Math.PI/4,home[1]]:home;info()
};
$('targetBar').onsubmit=e=>{e.preventDefault();jump($('goal').value)};
$('thread').onclick=()=>jump('2');$('dust').onclick=()=>jump('4');
$('next').onclick=()=>{if(!move){halt();animate()}};
$('auto').onclick=()=>{if(run)halt();else{run=true;set('auto','Pause');active($('auto'),true);animate()}};
$('back').onclick=()=>{halt();if(depth>0n)depth--;info()};
$('start').onclick=()=>{halt();depth=0n;phase=0;info()};
$('notes').onclick=()=>{halt();spin=false;info();$('proof').showModal()};
$('close').onclick=()=>$('proof').close();
for(const cv of [$('left'),$('right')]){
  let x=0,y=0;
  cv.onpointerdown=e=>{cv.setPointerCapture(e.pointerId);drag=true;x=e.clientX;y=e.clientY;spin=false;axis='';info()};
  cv.onpointermove=e=>{
    if(!drag||!cv.hasPointerCapture(e.pointerId))return;
    yaw+=(e.clientX-x)*.008;pitch=clamp(pitch+(e.clientY-y)*.008,-1.56,1.56);
    x=e.clientX;y=e.clientY;refresh()
  };
  cv.onlostpointercapture=()=>{drag=false;refresh()};
  cv.addEventListener('wheel',e=>{e.preventDefault();factor=clamp(factor*Math.exp(-e.deltaY*.0012),.6,4);refresh()},{passive:false})
}
$('save').onclick=()=>{
  halt();spin=false;info();
  requestAnimationFrame(()=>{
    const a=$('left'),b=$('right'),out=document.createElement('canvas');
    out.width=a.width+b.width;out.height=a.height+142;
    const g=out.getContext('2d');g.fillStyle='#090c12';g.fillRect(0,0,out.width,out.height);
    g.drawImage(a,0,68);g.drawImage(b,a.width,68);
    g.textAlign='center';g.font='32px Georgia';
    g.fillStyle='#ffbf75';g.fillText('Thread',a.width/2,48);
    g.fillStyle='#7fe4df';g.fillText($('bTitle').textContent,a.width+b.width/2,48,b.width-14);
    g.fillStyle='#bfcbd9';g.font='22px Consolas,monospace';
    g.fillText('Parallax III   /   '+$('bMetric').textContent+(mode==='zoom'?'   /   depth '+depth:'')+(axis?'   /   '+axis+' projection':''),out.width/2,out.height-26,out.width-28);
    const link=document.createElement('a');link.download='Parallax-III-'+mode+'.png';link.href=out.toDataURL();link.click()
  })
};
new ResizeObserver(()=>{refresh();if(mode==='catalogue')rail()}).observe($('left').parentElement);
window.addEventListener('resize',()=>{refresh();if(mode==='catalogue')rail()});
info()
