'use strict';
const $=id=>document.getElementById(id);
const {rev,orig,groups,indices,packets,licenses}=JSON.parse($('book').textContent);
$('book').remove();
const index=Object.fromEntries(indices.map(t=>[t.id,t]));
const sections=Object.fromEntries(groups.map(s=>[s[0],s]));
const title=t=>t.h.replaceAll('$','').replaceAll('\\(','').replaceAll('\\)','').replaceAll('\\sigma','σ').replaceAll('`','').replaceAll('**','');
const e=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const labels={guide:'',sokal:'E(q)',699:'699','699a':'699','699b':'699','699c':'699','1060a':'1060','502':'502+',ref552:'552',ref962:'962'};
const short=g=>labels[g]??g;
const route=[
 ['guide','guide/results','guide/replay','guide/audit'],
 ['104','502','sokal','276'],
 ['699','1100','1060','243','153'],
 ['1041','509','906'],
 ['552','835','962']
];
const sortpref={guide:route[0], '104':['104','104/examples/lower','104/proof','104/census','104/classification','104/eleven'], '502':['502','502/parity','502/parity/parity_odd','502/parity/parity_three','502/pyramids','502/packing','502/packing/packing','502/packing/sample','502/packing/central','502/packing/layers'],'276':['276','276/escape','276/energy276','276/average','276/projective','276/minimum','276/optimal','276/ceiling','276/primefree'],sokal:['sokal','sokal/edge','sokal/arc','sokal/exterior','sokal/winding','sokal/correction','sokal/coefficients','sokal/inverse','sokal/complete','sokal/reliability','sokal/ratio','sokal/extension','sokal/graph_sign','sokal/saddle','sokal/extension/adjacent','sokal/extension/adjacent/convex','sokal/extension/adjacent/renewal'],'699':['699','699/listing/mean','699/listing/batch','699/listing/prism','699/listing/angles','699/listing/residual','699/listing/unified'],'509':['509','509/cubic','509/two'],'906':['906','906/fock','906/spiral','906/phase_rate','906/attainment','906/strict','906/better','906/periods'],'1100':['1100','1100/mark','1100/tall','1100/overlap','1100/strings','1100/mates']};
const pageOrder=group=>{let order=sortpref[group]||[group];let rank=t=>order.includes(t.id)?order.indexOf(t.id):100;
return indices.filter(x=>x.group===group&&x.md).sort((a,b)=>rank(a)-rank(b))};
const flattened=['guide','104','502','sokal','276','699','699a','699b','699c','1100','1060','1060a','243','153','1041','509','906','552','835','962','ref552'].flatMap(pageOrder);
const nav=$('nav'),input=$('search'),reading=$('reading');
let current=null,serial=0;
function link(id,label,cls='',prefix=''){
 const active=current?.id===id;
 return '<a href="#'+id+'" class="'+cls+(active?' selected':'')+'"'+(active?' aria-current="page"':'')+'>'+(prefix?'<span class="id">'+e(prefix)+'</span>':'')+'<span>'+e(label)+'</span></a>';
}
function showNav(reset=true){
 let q=input.value.toLowerCase().replaceAll('#','').trim(), content='';
 if(q){
  const tokens=q.split(/\s+/);
  const match=indices.filter(i=>{let search=(title(i)+' '+i.name+' '+i.id+' '+sections[i.group].slice(1,3).join(' ')+' '+short(i.group)).toLowerCase();return tokens.every(a=>search.includes(a))}).sort((a,b)=>Number(b.md)-Number(a.md));
  content='<div class="navlabel">'+match.length+' matches</div>'+match.map(x=>link(x.id,x.md?title(x):x.name,'results',short(x.group))).join('');
  if(!match.length)content+='<div class="tip">Try a title, problem number, or filename. For example, try “sieve”, “276” or “prism”.</div>';
 }else if(!current||current.group==='guide'){
  const captions=['Notebook','Four starting points','Number theory','Analysis and geometry','Further results'];
  content=route.map((row,k)=>'<span class="navlabel">'+captions[k]+'</span>'+row.filter(id=>index[id]).map(id=>{
    let i=index[id];return link(id,k?sections[i.group][1]:id==='guide'?'Opening page':title(i),'sect',short(i.group));
  }).join('')).join('');
 }else{
  let g=current.group;
  content=link('guide','←  All topics','back')+'<span class="navlabel">'+e(sections[g][1])+'</span>';
  content+=pageOrder(g).map(t=>link(t.id,title(t),'sub')).join('');
  const related={'699':['699a','699b','699c'],'699a':['699','699b','699c'],'699b':['699','699a','699c'],'699c':['699','699a','699b'],'1060':['1060a'],'1060a':['1060'],'sokal':['906'],'906':['sokal','276'],'276':['906'],'1041':['509'],'509':['1041'],'552':['ref552'],'ref552':['552'],'ref962':['962'],'962':['ref962/chunk.c']};
  if(related[g])content+='<span class="navlabel">Related notes</span>'+related[g].map(id=>link(id,sections[index[id].group][2],'sub')).join('');
  const code=indices.filter(x=>x.group===g&&!x.md);
  if(code.length)content+='<span class="navlabel">Code and records</span>'+code.map(t=>link(t.id,t.name,'sub coding')).join('');
 }
 const last=nav.scrollTop;
 nav.innerHTML=content;
 if(reset){const a=nav.querySelector('.selected');nav.scrollTop=a?Math.max(0,a.offsetTop-nav.offsetTop-nav.clientHeight*.4):0}
 else nav.scrollTop=last;
}
const closeRail=()=>{document.body.classList.remove('open');$('contents').setAttribute('aria-expanded','false')};
const openRail=()=>{document.body.classList.add('open');$('contents').setAttribute('aria-expanded','true');showNav()};
$('scrim').onclick=closeRail;
$('contents').onclick=()=>{openRail();nav.querySelector('a')?.focus({preventScroll:true})};
input.oninput=()=>{showNav();nav.scrollTop=0};
input.onkeydown=ev=>{if(ev.key==='Enter')nav.querySelector('a')?.click();if(ev.key==='ArrowDown'){ev.preventDefault();nav.querySelector('a')?.focus()}};
document.addEventListener('click',ev=>{
 const a=ev.target.closest('a[href^="#"]');if(!a)return;
 if(a.id==='skip'){ev.preventDefault();reading.focus();return}
 input.value='';closeRail();
 if(a.hash===location.hash){ev.preventDefault();showNav();window.scrollTo(0,0)}
});
document.addEventListener('keydown',ev=>{
 if($('licenses').open)return;
 if(ev.key==='Escape'){if(input.value){input.value='';showNav()}else{input.blur();closeRail()}}
 if(ev.key==='/'&&ev.target!==input&&!ev.ctrlKey&&!ev.metaKey&&!ev.altKey){ev.preventDefault();if(matchMedia('(max-width:980px)').matches)openRail();input.focus();input.select()}
});
function slug(t){return t.trim().toLowerCase().replace(/[^\p{L}\p{N}\s_-]/gu,'').replace(/\s+/g,'-')}
async function unpack(id){
 const text=atob(packets[id]);
 const block=new Uint8Array(text.length);
 for(let i=0;i<text.length;i++)block[i]=text.charCodeAt(i);
 return new Response(new Blob([block]).stream().pipeThrough(new DecompressionStream('gzip'))).text();
}
function paintCover(){
 const fig={"x": [[0, 0], [0.35877725361, 1.25537387634], [0.06009403308, 2.61201678179], [0.45103508181, 0.83584539156], [0.97112764051, -0.63112080718], [0.00141572941, 0.7396079065], [-0.30932018668, 0.79605301613], [1.51382889001, 1.28972943473], [-0.17187130032, 0.63472143025], [0.22282506759, 0.62928461321], [-0.54896491819, 0.83584539156], [0.92981570137, 0.36802549026], [-0.4931659216, 1.77900812485], [0.54262298853, 0.27241876762], [0.1191844653, -0.10748655867], [0.02253042983, 1.73938496636], [0.91203720829, 2.08838253328], [0.6618857148, 1.81336368324], [1.30297825702, 0.31221114305], [0.96056893532, 0.45672077779], [0.68819000182, 0.72553051031], [-0.1507565999, 1.63449849011], [0.78728190559, 0.35183430154], [-0.60037595231, 1.53826100505], [0.42992038139, -0.1639316683], [-0.99751018851, 0.07052250582], [0.82563888818, 0.56419892442], [0.5163187015, 1.36025194056], [1, 0], [0.24393976801, 1.62906167308], [-0.3304348871, -0.20372404373], [1.1819782735, 0.3463974845], [0.55467568409, 1.57261656344], [0.03897933266, 1.61223972193], [0.0119744346, -0.34823367847]], "t": [[0, 1, 3], [0, 4, 5], [1, 2, 6], [1, 4, 6], [3, 4, 6], [3, 5, 6], [1, 2, 7], [2, 3, 7], [3, 4, 7], [1, 5, 7], [0, 6, 7], [2, 3, 8], [1, 4, 8], [1, 5, 8], [3, 5, 8], [0, 6, 8], [0, 7, 8], [6, 7, 8], [0, 3, 9], [2, 6, 9], [5, 6, 9], [4, 7, 9], [5, 7, 9], [2, 8, 9], [4, 8, 9]]};
 let centers=fig.x.slice(10), pts=fig.x.slice(0,10);
 let xs=centers.map(p=>p[0]),ys=centers.map(p=>p[1]),x=Math.min(...xs)-1.09,y=-Math.max(...ys)-1.09;
 const circle=(p,r,attr='')=>'<circle cx="'+p[0]+'" cy="'+(-p[1])+'" r="'+r+'" '+attr+'/>';
 let svg='<svg role="img" aria-label="Ten points on twenty-five unit circles, second incidence pattern" viewBox="'+[x,y,Math.max(...xs)+1.09-x,-Math.min(...ys)+1.09-y].join(' ')+'"><g stroke="#327565" stroke-width=".012" fill="none">'+centers.map((p,i)=>circle(p,1,i===7?'stroke="#bd481c" stroke-width=".035"':'')).join('')+'</g><g fill="#153c35" stroke="#faf9f4" stroke-width=".014">'+pts.map((p,i)=>circle(p,.052,fig.t[7].includes(i)?'fill="#c55126"':'')).join('')+'</g></svg>';
 let head=document.createElement('div');head.className='cover';
 let col=document.createElement('div');col.append(reading.querySelector('h1'),reading.querySelector('p'));head.append(col);
 head.insertAdjacentHTML('beforeend','<figure><a href="#104/examples/lower">'+svg+'</a><figcaption><a href="#104">10 points · 25 circles</a></figcaption></figure>');
 reading.prepend(head);
 head.insertAdjacentHTML('afterend','<div class="sourcesummary"><span>Research drafts · '+flattened.filter(i=>i.group!=='guide'&&!i.group.startsWith('ref')).length+' mathematical notes</span><a href="#guide/results">All results →</a><a href="#guide/audit">Checks &amp; corrections →</a></div>');
}
function pager(it){
 const j=flattened.indexOf(it);
 const before=flattened[j-1],after=j<0?index[it.group]||index['guide']:flattened[j+1];
 const item=(t,d)=>t?'<a href="#'+t.id+'"><span class="nextlabel">'+d+'</span>'+e(title(t))+'</a>':'<span></span>';
 $('pager').innerHTML=item(before,'← Previous')+item(after,j<0?'Back to chapter →':'Next →');
}
function progress(){
 let h=document.documentElement.scrollHeight-innerHeight;
 $('bar').style.width=(h<=0?100:Math.min(100,100*scrollY/h))+'%';
}
function typeset(){
 for(const f of reading.querySelectorAll('p>.katex,li>.katex,h1>.katex,h2>.katex,h3>.katex,strong>.katex')){
  if(f.scrollWidth>f.parentElement.clientWidth+1||f.getBoundingClientRect().width>f.parentElement.clientWidth+1) f.classList.add('wide-math');
 }
 for(const f of reading.querySelectorAll('pre,.table-outer,.math-block,.wide-math'))if(f.scrollWidth>f.clientWidth+1)f.tabIndex=0;
 progress();
}
async function load(){
 const token=++serial;let [id,anchor]=decodeURIComponent(location.hash.slice(1)).split('@');
 let it=index[id]||index.guide;
 document.title=title(it)+' · Erdős Frontier Atlas';
 current=it;input.value='';closeRail();showNav();
 let raw=await unpack(it.id); if(token!==serial)return;
 $('main').className=it.id==='guide'?'guide':'';
 $('crumb').textContent=it.group==='guide'?'Erdős Frontier Atlas  /  Research notebook':(short(it.group)?short(it.group)+'  /  ':'')+sections[it.group][1];
 $('meta').innerHTML=it.id==='guide'?'14 December 2026 &nbsp; · &nbsp; 13:12 – 23:12 EST':(it.group===it.id||!index[it.group]?'<a href="#guide">All topics</a>':'<a href="#'+it.group+'">'+e(sections[it.group][1])+'</a>')+'<span>/</span>'+(it.md?'Research note':'Source file');
 reading.className=it.md?'':'source';
 if(it.md)reading.innerHTML=raw;
 else{
  reading.innerHTML='<h1>'+e(it.name)+'</h1>';
  if(it.bin)reading.insertAdjacentHTML('beforeend','<p>This compressed evidence file is included intact in the companion replay ZIP.</p>');
  else {
   const b=document.createElement('button');b.className='minor';b.textContent='Copy source';
   b.onclick=async()=>{try{await navigator.clipboard.writeText(raw);b.textContent='Copied'}catch{const r=document.createRange();r.selectNodeContents(reading.querySelector('pre'));const sel=getSelection();sel.removeAllRanges();sel.addRange(r);b.textContent='Selected for copying'}};
   const src=document.createElement('pre');src.textContent=raw;reading.append(b,src);
  }
 }
 if(it.id==='guide')paintCover();
 $('fileline').textContent=it.group==='guide'?'Source revision  /  '+orig+' → '+rev:it.file;
 pager(it);
 const heads=[...reading.querySelectorAll('h2,h3,h4')];
 for(const el of heads){let t=el.cloneNode(true);t.querySelectorAll('.katex-html').forEach(n=>n.remove());el.id=slug(t.textContent)}
 reading.focus({preventScroll:true});
 let jump=heads.find(h=>h.id===anchor);
 if(jump)jump.scrollIntoView();else window.scrollTo(0,0);
 typeset();document.fonts.ready.then(typeset);
 document.body.dataset.chapter=it.id;
}
function start(){load().catch(err=>{reading.textContent='This reader needs a current browser with gzip support. All source notes are also in the replay archive. '+err.message;console.error(err)})}
$('revision').textContent=rev;
for(let i=0;i<licenses.length;i++){
 const d=document.createElement('details'),l=document.createElement('summary'),txt=document.createElement('pre');
 l.textContent=['Erdős Frontier Atlas','KaTeX','Math fonts','Marked'][i];txt.textContent=licenses[i];d.append(l,txt);$('texts').append(d);
}
$('lic').onclick=()=>$('licenses').showModal();$('closeLic').onclick=()=>$('licenses').close();
$('print').onclick=()=>window.print();
let weight=0;
$('size').onclick=()=>{weight=(weight+1)%3;document.documentElement.style.setProperty('--size',['','21px','16px'][weight]);typeset()};
window.addEventListener('scroll',progress,{passive:true});window.addEventListener('resize',typeset);
window.addEventListener('hashchange',start);
history.scrollRestoration='manual';start();
