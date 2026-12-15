const $=id=>document.getElementById(id),set=(id,s)=>$(id).textContent=s;
const all=q=>[...document.querySelectorAll(q)],press=(b,on)=>b.setAttribute('aria-pressed',String(!!on));
const home=[.68,.43],closeUp=[1.05,.62];
let tab='paths',pair='both',detail='all',spin=false,refined=false,disk=false;
let [yaw,pitch]=home,zoom=1,focus=0,axis='',raf=0,last=0,drag=false,travel=null;
let current='00',selected=null,hitCells=[],validWord='01011',sampleData=null,secret=null;
function refresh(){if(!raf)raf=requestAnimationFrame(draw)}
function draw(t){
  raf=0;
  if(spin&&last)yaw+=Math.min(t-last,130)*.00027;
  last=t;
  if(travel){
    const f=clamp((t-travel.start)/1100,0,1),a=f*f*(3-2*f);
    focus=travel.from+(travel.to-travel.from)*a;
    if(f===1)travel=null
  }
  paint(spin||drag||!!travel);
  if(spin||travel)refresh()
}
const side=(b,s)=>'<span class="key '+(+b?'sea':'gold')+'">'+s+'</span>';
function update(){
  const inLink=tab==='paths',near=detail!=='all';
  all('[data-tab]').forEach(b=>{press(b,b.dataset.tab===tab);$(b.dataset.tab).hidden=b.dataset.tab!==tab});
  all('[data-pair]').forEach(b=>press(b,b.dataset.pair===pair));
  all('[data-detail]').forEach(b=>press(b,b.dataset.detail===detail));
  all('[data-axis]').forEach(b=>press(b,b.dataset.axis===axis));
  press($('spin'),spin);press($('refine'),refined);press($('disk'),disk);
  $('detailOptions').hidden=!near;$('focusLink').hidden=!inLink||!!axis;
  set('focusLink',near?'↙ Whole pair':'Enter the link ↗');
  set('refine',refined?'First routes':'Refine routes');
  set('disk',disk?'Hide disk':'Show disk');
  $('disk').disabled=refined||pair!=='both';
  const hdr={
    paths:['Every point knows its shape','Two of the uncountably many components in one self-similar fractal. Every point belongs to exactly one component and identifies its entire structure.'],
    decode:['Three coordinates give the whole object','Each grid digit of the point belongs to just one of the two patterns. Read those choices in order to reconstruct the component, level by level.'],
    lost:['Recover the shape after a zoom','The original point and the depth of magnification are both hidden. Can a single point in the enlarged view tell us where we began?']
  };
  set('title',hdr[tab][0]);set('desc',hdr[tab][1]);
  set('tip',tab==='decode'?'Click a cell to sample · Drag to rotate':'Drag to rotate · Scroll to zoom');
  set('axisInfo',axis?'Looking along '+axis+'. Each component has the same projected mass. Select either colour to see its unshaded projection.':'Try the X, Y and Z views. Switch colours to compare the projected masses along each axis.');
  set('explainer',!near?'The dashed circle locates a pair of loops. Enter the link to see one pass through the other.':
    refined?'The 16-cell cycles have become routes through 3,780 and 4,186 smaller cells. Rotate to follow them in depth.':
    disk?'The aqua loop passes through the gold rectangle at the white point. Its other crossing of the same plane lies outside the rectangle.':
    'Each loop follows 16 neighbouring cells. The lines connect their centres. The proof carries the link to the infinite limit.');
  let leg=pair==='both'?side(0,'All zeros')+side(1,'All ones'):side(pair,+pair?'All ones':'All zeros');
  if(!inLink)leg=side(current[0],tab==='lost'?'Magnified component':'Selected component');
  if(axis)leg='<span class="sub">'+axis+' projection · '+(inLink&&pair==='both'?'both overlaid':'single mass')+'</span>';
  $('legend').innerHTML=leg;
  set('caption',near?'Centre routes are finite guides · drag for a different angle':axis?'Unshaded axial view · two levels, up to pixel rounding':'Two construction levels · depth shading · exact fractions in the reader');
  refresh()
}
function resetCamera(){
  spin=false;travel=null;zoom=1;axis='';focus=detail==='all'?0:1;
  [yaw,pitch]=focus?closeUp:home
}
function moveTo(which){
  const init=focus;detail=which;pair='both';disk=false;refined=false;
  resetCamera();
  if(init!==focus&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
    travel={start:performance.now(),from:init,to:focus};focus=init
  }
  update()
}
function show(t){
  tab=t;detail='all';refined=disk=false;pair='both';resetCamera();
  if(t==='decode'){
    if(!sampleData)loadPoint(samplePoint(validWord));
    else loadPoint(sampleData)
  }
  if(t==='lost'){if(!secret)newSecret(5,13);else lostInfo()}
  update()
}
function bitstrip(id,s){
  $(id).innerHTML=Array.from(s,b=>'<span class="bit '+(+b?'b':'a')+'">'+b+'</span>').join('')
}
function fields(){return ['x','y','z'].map(id=>$(id).value)}
function identify(){
  set('error','');
  try{
    const data=fields().map(read),sol=decodePoint(data);
    sampleData=data;current=digitsOf(sol,16);
    set('example',data.every(([p,q])=>2n*p===q)?'Set z to 8/9':'Centre');
    selected=data.map(([p,q])=>Number((p*91000000000n)/q)/1e9-.5);
    bitstrip('bitrow',current.slice(0,10));
    const clip=s=>s.length<=35?s:s.slice(0,32)+'…';
    set('decoded',(sol.pre?'Prefix '+clip(sol.pre)+' · ':'')+'Repeating block '+clip(sol.period));
    set('seam',sol.count===2?'Two valid spatial addresses meet here. Both give exactly the same infinite component code.':'One valid spatial address. The entire code is recovered from the exact fractions.');
    if(!sol.pre&&sol.period.length<=24){validWord=sol.period;$('word').value=validWord}
    update()
  }catch(e){set('error',e.message);$('bitrow').replaceChildren();set('decoded','No result for these inputs');set('seam','')}
}
function loadPoint(v){
  ['x','y','z'].forEach((id,i)=>$(id).value=fmt(v[i]));identify()
}
function generate(face=false){
  if(!$('word').reportValidity())return;
  validWord=$('word').value;axis='';spin=false;
  loadPoint(face?facePoint(validWord):samplePoint(validWord))
}
function newSecret(p,q){
  const depth=1000+Math.floor(900000*Math.random()),w=slope(p,q);
  const suffix=w.slice(depth%q)+w.slice(0,depth%q);
  // Only the observed XYZ fractions go into the decoder.
  const point=samplePoint(suffix),decoded=decodePoint(point);
  secret={p,q,depth,point,observed:digitsOf(decoded,512)};
  $('truth').hidden=true;set('reveal','Reveal depth');lostInfo()
}
function lostInfo(){
  const {p,q,depth,point,observed}=secret;
  current=observed.slice(0,16);selected=point.map(([a,b])=>Number(a*91000000000n/b)/1e9-.5);
  const n=Number($('length').value),bits=observed.slice(0,n),{count,candidates}=recover(bits);
  bitstrip('lostbits',bits.slice(0,10));set('lengthVal',n);
  set('range',count+' ones in '+n+' digits · the original slope differs from '+count+'/'+n+' by less than 1/'+n+'.');
  const found=candidates.length===1;
  set('report',found?'Recovered slope '+candidates[0].join('/') :candidates.length+' slopes within the bound');
  set('recovered',found?'The original component repeats '+slope(...candidates[0])+'. The estimate used only the digits recovered from the new point.':'Read more digits to narrow the frequency bound. Only the first ten observed digits are shown above.');
  set('truth','Original slope '+p+'/'+q+' · '+depth.toLocaleString('en-US')+' levels removed. The original block was '+slope(p,q)+'.');
  update()
}
all('[data-tab]').forEach(b=>b.onclick=()=>show(b.dataset.tab));
all('[data-detail]').forEach(b=>b.onclick=()=>moveTo(b.dataset.detail));
all('[data-pair]').forEach(b=>b.onclick=()=>{pair=b.dataset.pair;disk=false;update()});
all('[data-axis]').forEach(b=>b.onclick=()=>{
  const a=b.dataset.axis;detail='all';disk=refined=false;
  const old=axis;resetCamera();axis=old===a?'':a;update()
});
$('home').onclick=()=>{resetCamera();update()};
$('focusLink').onclick=()=>moveTo(detail==='all'?'near':'all');
$('spin').onclick=()=>{spin=!spin;axis='';last=0;update()};
$('disk').onclick=()=>{disk=!disk;update()};
$('refine').onclick=()=>{refined=!refined;disk=false;update()};
$('generate').onsubmit=e=>{e.preventDefault();generate()};
$('sample').onclick=()=>generate();$('boundary').onclick=()=>generate(true);
$('example').onclick=()=>{
  const flip=sampleData&&sampleData.every(([p,q])=>2n*p===q);
  resetCamera();loadPoint([[1n,2n],[1n,2n],flip?[8n,9n]:[1n,2n]])
};
$('addresses').onsubmit=e=>{e.preventDefault();axis='';identify()};
$('x').onpaste=e=>{
  const parts=e.clipboardData.getData('text/plain').trim().split(/\s*,\s*/);
  if(parts.length===3){e.preventDefault();['x','y','z'].forEach((id,i)=>$(id).value=parts[i])}
};
$('copy').onclick=async()=>{
  try{await navigator.clipboard.writeText(fields().join(', '));set('copy','Copied');setTimeout(()=>set('copy','Copy XYZ'),1300)}
  catch{set('error','Clipboard access unavailable. Copy the three fields individually.')}
};
$('mystery').onclick=()=>{
  const pool=recover('1',16).candidates.filter(([p,q])=>p>0&&q>3);
  const sel=choose(pool.filter(([p,q])=>p!==secret.p||q!==secret.q));
  $('length').value=24;newSecret(...sel)
};
$('erase').onclick=()=>newSecret(secret.p,secret.q);
$('reveal').onclick=()=>{$('truth').hidden=!$('truth').hidden;set('reveal',$('truth').hidden?'Reveal depth':'Hide depth')};
$('length').oninput=lostInfo;$('longer').onclick=()=>{$('length').value=512;lostInfo()};
$('notes').onclick=()=>{spin=false;update();$('proof').showModal()};
$('close').onclick=()=>$('proof').close();
const cv=$('art');let startX,startY,x0,y0;
cv.onpointerdown=e=>{
  cv.setPointerCapture(e.pointerId);startX=x0=e.clientX;startY=y0=e.clientY;spin=false;update()
};
cv.onpointermove=e=>{
  if(!cv.hasPointerCapture(e.pointerId))return;
  if(Math.hypot(e.clientX-startX,e.clientY-startY)>3)drag=true;
  if(drag){
    if(axis){axis='';update()}
    yaw+=(e.clientX-x0)*.008;pitch=clamp(pitch+(e.clientY-y0)*.008,-1.56,1.56);refresh()
  }
  x0=e.clientX;y0=e.clientY
};
cv.onpointerup=e=>{
  if(!drag&&tab==='decode'&&!axis&&hitCells.length){
    const r=cv.getBoundingClientRect(),x=(e.clientX-r.left)*cv.width/r.width,y=(e.clientY-r.top)*cv.height/r.height;
    const dist=p=>(p.x-x)**2+(p.y-y)**2;
    const cell=hitCells.reduce((a,b)=>dist(a)<dist(b)?a:b);
    const word=validWord[0]===cell.bit?validWord:current.slice(0,12);
    loadPoint(samplePoint(word,cell.p))
  }
};
cv.onlostpointercapture=()=>{drag=false;refresh()};
cv.addEventListener('wheel',e=>{e.preventDefault();zoom=clamp(zoom*Math.exp(-e.deltaY*.0012),.52,2.6);refresh()},{passive:false});
$('save').onclick=()=>{
  spin=false;if(travel){focus=travel.to;travel=null}update();paint();
  const link=document.createElement('a');link.download='Parallax-IV-'+tab+'-'+detail+'.png';link.href=cv.toDataURL();link.click()
};
new ResizeObserver(refresh).observe($('space'));
show('paths');
