'use strict';
const sizes = [19,17,15,13,11,9,7,5,3];
const counts = [1,1,2,2,2,47,11,3,1];
const edgeId = ([a,b]) => a*19+b;
const same = ([a,b]) => a+'–'+b;
const all = [];
for (let i=0;i<19;i++) for (let j=i+1;j<19;j++) if(i+j<19) all.push([i,j]);
const occupied = new Set(book.top.flat().map(edgeId));
const initial = all.filter(e=>!occupied.has(edgeId(e)));

function nextEdges(left, mask) {
  const bits = BigInt(mask);
  const take = [], rest = [];
  left.forEach((e,i)=>((bits >> BigInt(i)) & 1n ? take : rest).push(e));
  return [take, rest];
}

function strategy(picks) {
  const trees = [...book.top];
  let left = initial, index=0;
  for(let d=0;d<6;d++) {
    index = index*counts[d+2]+picks[d+2];
    const [block, rest] = nextEdges(left,book.turns[d][index]);
    trees.push(block);
    left = rest;
  }
  return [...trees,left];
}

function graph(edges) {
  const adj = new Map();
  for(const e of edges) for(const x of e) {
    if (!adj.has(x)) adj.set(x, []);
    adj.get(x).push(e[0]+e[1]-x);
  }
  return adj;
}

function layout(edges) {
  const adj=graph(edges), ids=[...adj.keys()], m=ids.length;
  const coords=new Map();
  const degree=x=>adj.get(x).length;
  const maxDegree=Math.max(...ids.map(degree));
  if(maxDegree===2 && m>=5) {
    // A continuous path across alternating rows.
    const path=[ids.find(x=>degree(x)===1)];
    while(path.length<m) path.push(adj.get(path[path.length-1]).find(x=>!path.includes(x)));
    const n=m<=7?1:m<13?2:3;
    for(let line=0, start=0;line<n;line++) {
      const length=Math.ceil((m-start)/(n-line));
      for(let j=0;j<length;j++) {
        const f=j/(length-1), t=line%2?1-f:f;
        coords.set(path[start+j],[42+396*t,150+(line-(n-1)/2)*101 + (j%2 ? 12 : -12)]);
      }
      start+=length;
    }
  } else if(maxDegree===m-1) {
    const hub=ids.find(x=>degree(x)===maxDegree);
    coords.set(hub,[240,150]);
    adj.get(hub).forEach((x,k)=>{
      const t=2*Math.PI*k/(m-1);
      coords.set(x,[240+182*Math.cos(t),150+125*Math.sin(t)]);
    });
  } else {
    const height=(x,p)=>1+Math.max(0,...adj.get(x).filter(y=>y!==p).map(y=>height(y,x)));
    const root=ids.sort((a,b)=>height(a)-height(b)||degree(b)-degree(a)||a-b)[0];
    const layers=[], children=new Map(), leaves=new Map();
    function prepare(x,p,d) {
      if(!layers[d]) layers[d]=[];
      layers[d].push(x);
      children.set(x,adj.get(x).filter(y=>y!==p));
      let weight=0;
      for(const y of children.get(x)) weight+=prepare(y,x,d+1);
      leaves.set(x,Math.max(1,weight));
      return leaves.get(x);
    }
    prepare(root,null,0);
    function draw(x,d,lo,hi) {
      const kids=children.get(x);
      let at=lo;
      const xs=kids.map(y=>{
        const end=at+(hi-lo)*leaves.get(y)/leaves.get(x);
        const center=draw(y,d+1,at,end);
        at=end;
        return center;
      });
      const u=xs.length ? (xs[0]+xs[xs.length-1])/2 : (lo+hi)/2;
      coords.set(x,[u,25+250*d/(layers.length-1)]);
      return u;
    }
    draw(root,0,2,478);
  }
  return coords;
}

function shapeName(n,k) {
  if(n===3)return 'The last path';
  if(!k)return 'Path';
  if(k===1)return 'Star';
  if(n===5)return 'Fork';
  return 'Tree '+(k+1)+' of '+counts[sizes.indexOf(n)];
}

const el=id=>document.getElementById(id);
const text=(id,s)=>{el(id).textContent=s};
const svg=(tag,attrs,body='')=>'<'+tag+' '+Object.entries(attrs)
  .map(([k,v])=>k+'="'+v+'"').join(' ')+'>'+body+'</'+tag+'>';

let cursor=2, picks=sizes.map(()=>0), trees;
function showTree(d) {
  const edges=trees[d], p=layout(edges);
  const lines=edges.map(e=>{
    const [x1,y1]=p.get(e[0]), [x2,y2]=p.get(e[1]);
    return svg('line',{x1,y1,x2,y2,'data-e':edgeId(e)},svg('title',{},same(e)));
  });
  for(const [v,[x,y]] of p) {
    lines.push(svg('circle',{cx:x,cy:y,r:15.8,'data-v':v}));
    lines.push(svg('text',{x,y},v));
  }
  el('tree').innerHTML=svg('g',{class:d===cursor?'actual':'preview'},lines.join(''));
  const deg=[...graph(edges).values()].map(a=>a.length);
  const leaves=deg.filter(k=>k===1).length;
  text('size',edges.length+' edges');
  text('title',d!==cursor?'Order '+sizes[d]+' · preview':d<2?'Tree '+book.pair[d].toLocaleString('en-US'):shapeName(sizes[d],picks[d]));
  text('description',sizes[d]+' vertices · '+leaves+' leaves · max degree '+Math.max(...deg));
}

function ledger() {
  const who=new Map();
  trees.slice(0,cursor+1).forEach((block,d)=>block.forEach(e=>who.set(edgeId(e),d)));
  const marks=['<defs><pattern id="stripes" width="5" height="5" patternUnits="userSpaceOnUse"><path d="M0 5L5 0" stroke="var(--rule)" stroke-width="1"/></pattern></defs>'];
  const x=a=>39+22*a, y=b=>33+21*(b-1);
  for(let j=0;j<18;j++){
    marks.push(svg('text',{x:x(j),y:11,class:'axis','data-a':j},j));
    marks.push(svg('text',{x:14,y:y(j+1),class:'axis','data-b':j+1},j+1));
  }
  for(let b=1;b<=18;b++)for(let a=0;a<b;a++) {
    const id=edgeId([a,b]), d=who.get(id);
    const cls=a+b>=19?'even':d===undefined?'free':d===cursor?'current':'placed';
    const desc=a+'–'+b+' · '+(d===undefined?(cls==='even'?'even orders':'available'):'order '+sizes[d]);
    marks.push(svg('rect',{x:x(a)-10,y:y(b)-9.5,width:20,height:19,rx:1.5,class:cls,'data-e':id,'data-d':d??-1},svg('title',{},desc)));
    if(d!==undefined)marks.push(svg('text',{x:x(a),y:y(b)},sizes[d]));
  }
  el('matrix').innerHTML=marks.join('');
  text('tally',(90-who.size)+' odd left');
}

function highlight(id, d) {
  for(const x of document.querySelectorAll('.selected,.pointed')) x.classList.remove('selected','pointed');
  if(d<0||d>cursor){showTree(cursor);return}
  if(!el('tree').querySelector('[data-e="'+id+'"]')) showTree(d);
  const a=Math.floor(id/19), b=id%19;
  for(const x of document.querySelectorAll('[data-e="'+id+'"],[data-a="'+a+'"],[data-b="'+b+'"]')) x.classList.add('selected');
  for(const x of document.querySelectorAll('[data-v="'+a+'"],[data-v="'+b+'"]')) x.classList.add('pointed');
}

function choose(k) {
  picks[cursor]=k;
  render(false);
}

function render(rebuild=true) {
  trees=strategy(picks);
  const n=sizes[cursor], k=picks[cursor];
  if(rebuild) {
    const buttons=sizes.map((v,d)=>{
      const button=document.createElement('button');
      button.textContent=v;
      button.setAttribute('aria-label','Order '+v);
      if(d===cursor)button.setAttribute('aria-current','step');
      if(d<cursor)button.className='past';
      button.onclick=()=>{cursor=d;render();el('steps').children[d].focus({preventScroll:true})};
      return button;
    });
    el('steps').replaceChildren(...buttons);
    const options=el('options');
    options.replaceChildren();
    if(n>15)options.textContent='Fixed placement · order '+n;
    else if(n===3)options.textContent='All 90 odd edges used exactly once';
    else if(counts[cursor]===2) {
      for(let i=0;i<2;i++){
        const button=document.createElement('button');
        button.textContent=shapeName(n,i);
        button.onclick=()=>choose(i);
        options.append(button);
      }
    } else {
      const label=document.createElement('label');
      label.textContent='Choose shape';
      const list=document.createElement('select');
      for(let j=0;j<counts[cursor];j++)list.add(new Option(shapeName(n,j),j));
      list.onchange=()=>choose(Number(list.value));
      label.append(list);
      options.append(label);
    }
    el('prev').disabled=cursor===0;
    text('next',cursor===8?'Start over':'Next tree →');
  }
  const select=el('options').querySelector('select');
  if(select) select.value=String(k);
  [...el('options').querySelectorAll('button')].forEach((b,i)=>b.setAttribute('aria-pressed',String(k===i)));
  showTree(cursor);
  ledger();
  const url='#'+n+'/'+picks.slice(2,8).join('.');
  if(location.hash!==url)history.replaceState(null,'',url);
}

function loadChoice(){
  const m=/^#(\d{1,2})\/(\d{1,2}(?:\.\d{1,2}){5})$/.exec(location.hash);
  if(m && sizes.includes(Number(m[1]))) {
    const choices=m[2].split('.').map(Number);
    if(choices.every((n,i)=>n<counts[i+2])) {
      picks.splice(2,6,...choices);
      cursor=sizes.indexOf(Number(m[1]));
    }
  }
  render();
}

el('prev').onclick=()=>{cursor=Math.max(0,cursor-1);render()};
el('next').onclick=()=>{
  if(cursor===8) {cursor=2;picks.fill(0)}
  else cursor++;
  render();
};
for(const id of ['matrix','tree']) {
  el(id).addEventListener('pointerover',e=>{
    const part=e.target.dataset;
    if(part.e!==undefined)highlight(Number(part.e),Number(part.d??cursor));
    else if(e.target===el(id)) highlight(null,-1);
  });
  el(id).addEventListener('pointerleave',()=>highlight(null,-1));
}
window.addEventListener('hashchange',loadChoice);
loadChoice();
