"use strict";
const get = id => document.getElementById(id);
const tabs = [...document.querySelectorAll('nav button')];
const buttons = [...document.querySelectorAll('#options button')];
const title = {S:'Star', U:'Seven arms', D:'Twin hubs'};
const identity = edge => edge.slice().sort().join(':');
const vertices = edges => [...new Set(edges.flat())];
const adjacent = (edges,x) => edges.flatMap(([a,b]) => a===x?[b]:b===x?[a]:[]);
let current=0;
function draw(svg,tag,attributes,word) {
  const el=document.createElementNS('http://www.w3.org/2000/svg',tag);
  for(const [k,v] of Object.entries(attributes)) el.setAttribute(k,v);
  if(word!==undefined)el.textContent=word;
  svg.append(el);
  return el;
}
function layout(name,edges) {
  const vs=vertices(edges), near=x=>adjacent(edges,x);
  const hubs=vs.filter(x=>near(x).length>=7);
  const points=new Map();
  const ray=(x,y,r,a)=>[x+r*Math.cos(a),y+r*Math.sin(a)];
  if(name==='D') {
    const middle=near(hubs[0]).find(x=>near(hubs[1]).includes(x));
    points.set(middle,[225,165]);
    hubs.forEach((h,i)=>{
      const x=i?316:134;
      points.set(h,[x,165]);
      near(h).filter(v=>v!==middle).forEach((v,j)=>{
        points.set(v,ray(x,165,112,(i?0:Math.PI)+(j-2.5)*0.714));
      });
    });
  } else {
    const h=hubs[0];
    points.set(h,[225,165]);
    near(h).forEach((v,i)=>{
      const a=2*Math.PI*i/near(h).length-Math.PI/2;
      points.set(v,ray(225,165,name==='S'?141:74,a));
      for(const leaf of near(v))if(leaf!==h)points.set(leaf,ray(225,165,143,a));
    });
  }
  return points;
}
function showTree(name,edges) {
  const svg=get('opening'), points=layout(name,edges);
  svg.replaceChildren();
  for(const [a,b] of edges) {
    const [x1,y1]=points.get(a),[x2,y2]=points.get(b);
    draw(svg,'line',{x1,y1,x2,y2});
  }
  for(const [v,[x,y]] of points) {
    const group=draw(svg,'g',{'data-vertex':v});
    draw(group,'circle',{cx:x,cy:y,r:18});
    draw(group,'text',{x,y},v);
  }
  get('caption').textContent={
    S:'One center meets all fourteen leaves.',
    U:'Seven arms share a center. Each arm passes through one middle vertex to reach its leaf.',
    D:'A path of two edges joins the hubs. Each hub also has six leaves.'
  }[name];
}
function showHost(host,move) {
  const svg=get('board');
  svg.replaceChildren();
  const labels=vertices(host).sort((a,b)=>a.localeCompare(b,'en',{numeric:true}));
  const used=new Set(move.map(identity));
  const all=new Set(host.map(identity));
  get('host').textContent=labels.length+' vertices';
  const step=334/labels.length;
  const pos=i=>44+(i+.5)*step;
  for(let i=0;i<labels.length;i++) {
    draw(svg,'text',{x:pos(i),y:20},labels[i]);
    draw(svg,'text',{x:20,y:pos(i)-12},labels[i]);
  }
  const squares=[];
  for(let i=0;i<labels.length;i++)for(let j=0;j<i;j++) {
    const id=identity([labels[i],labels[j]]);
    const filled=all.has(id);
    const css=filled?(used.has(id)?'gone':'stay'):'spot';
    const side=step-2;
    const e=draw(svg,'rect',{x:pos(j)-side/2,y:pos(i)-12-side/2,width:side,height:side,rx:2,class:css});
    if(filled){
      e.dataset.edge=id;
      const label=labels[j]+' – '+labels[i]+(used.has(id)?' · Opening tree':' · Available at order 13');
      draw(e,'title',{},label);
      squares.push(e);
      e.addEventListener('click',()=>pick(e));
    }
  }
  function pick(e) {
    for(const cell of squares)cell.classList.toggle('picked',cell===e);
    const ends=e.dataset.edge.split(':');
    for(const v of get('opening').querySelectorAll('g'))
      v.classList.toggle('picked',ends.includes(v.dataset.vertex));
    get('inspect').textContent=e.firstElementChild.textContent;
    svg.setAttribute('aria-label','56 edges. '+get('inspect').textContent);
  }
  svg.onkeydown=event=>{
    if(!['ArrowLeft','ArrowRight','ArrowDown','ArrowUp'].includes(event.key))return;
    event.preventDefault();
    const d=['ArrowLeft','ArrowUp'].includes(event.key)?-1:1;
    const at=squares.findIndex(x=>x.classList.contains('picked'));
    pick(squares[(at+d+squares.length)%squares.length]);
  };
  svg.setAttribute('tabindex','0');
  svg.setAttribute('aria-describedby','hint');
  pick(squares.find(e=>e.classList.contains('gone')));
  return host.filter(e=>!used.has(identity(e)));
}
function describe(edges){
  const verticesByDegree=vertices(edges).map(v=>[v,adjacent(edges,v)]);
  verticesByDegree.sort((a,b)=>b[1].length-a[1].length);
  const centers=verticesByDegree.slice(0,6).map(p=>p[0]);
  const low=verticesByDegree.slice(6);
  const count=Array(64).fill(0);
  for(const [v,ns] of low) {
    const code=centers.reduce((m,x,i)=>m+(ns.includes(x)?1<<i:0),0);
    if(!code||ns.some(x=>!centers.includes(x)))throw Error('bad low');
    count[code]++;
  }
  if(centers.some(v=>centers.some(x=>x!==v&&!adjacent(edges,x).includes(v))))throw Error('missing edge');
  const id=1+keys.indexOf('7fff'+count.slice(1).map(n=>n.toString(16)).join(''));
  if(!id)throw Error('unknown position');
  get('type').textContent='Winning position '+id+' of 44';
  get('explain').textContent=centers.join(', ')+' form a clique. The other '+low.length+
    ' active vertices meet only these six. This leaves a checked response to every tree at orders 13, 11, 9, 7, 5 and 3, one request at a time.';
}
function display(hostId,choice){
  current=hostId;
  const {host,moves}=examples[hostId], names=Object.keys(moves), name=names[choice];
  tabs.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===hostId)));
  buttons.forEach((b,i)=>{
    b.textContent=title[names[i]];
    b.setAttribute('aria-pressed',String(i===choice));
  });
  showTree(name,moves[name]);
  describe(showHost(host,moves[name]));
}
tabs.forEach((b,i)=>b.addEventListener('click',()=>display(i,0)));
buttons.forEach((b,i)=>b.addEventListener('click',()=>display(current,i)));
display(0,0);
