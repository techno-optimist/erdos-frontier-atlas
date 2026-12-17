'use strict';
const el = id => document.getElementById(id);
const say = (id,s) => { el(id).textContent = s; };
const format = new Intl.NumberFormat('en-US');
const num = n => format.format(n);
const pct = n => Number((100*n).toPrecision(3)).toLocaleString('en-US', {maximumFractionDigits:10})+'%';
const names = ['Maximum degree','Leaves','Diameter'];
const descriptions = ['The largest number of neighbors at any vertex.', 'The number of vertices with just one neighbor.', 'The number of edges in a longest path.'];
const total = 317955 * 48629;
let metric, rate, current, nodes;
const population = ([x,y]) => frontier.axes[0][metric][x] * frontier.axes[1][metric][y];
const value = p => rate ? p[2]/population(p) : p[2];

function draw(svg, code) {
  const stack = [], positions = [], edges = [];
  let leaves = 0, depth = 0;
  for (const c of code) {
    if (c==='(') {
      const v = {x:0,y:stack.length,kids:[]};
      if (v.y) {
        const p = stack[stack.length-1];
        p.kids.push(v);
        edges.push([p,v]);
      }
      stack.push(v);
      positions.push(v);
      depth = Math.max(depth, v.y);
    } else {
      const v = stack.pop();
      v.x = v.kids.length ? (v.kids[0].x + v.kids[v.kids.length-1].x)/2 : leaves++;
    }
  }
  const width = Math.min(335, 115*Math.sqrt(leaves));
  for (const p of positions) {
    p.x = 180 - width/2 + p.x*width/(leaves-1);
    p.y = 11 + p.y*127/depth;
  }
  function add(tag, attrs) {
    const elem = document.createElementNS('http://www.w3.org/2000/svg',tag);
    for (const [k,v] of Object.entries(attrs)) elem.setAttribute(k,v);
    svg.append(elem);
  }
  svg.replaceChildren();
  for (const [a,b] of edges) add('line',{x1:a.x,y1:a.y,x2:b.x,y2:b.y});
  positions.forEach((p,i)=>add('circle',{cx:p.x, cy:p.y, r:i ? 4.1 : 5, class:i ? '' : 'root'}));
}

function select(key, focus=false, save=true) {
  const {button,p} = nodes.get(key);
  if (current) {
    current.classList.remove('active');
    current.tabIndex=-1;
    current.setAttribute('aria-pressed','false');
  }
  current = button;
  current.classList.add('active');
  current.tabIndex=0;
  current.setAttribute('aria-pressed','true');
  if (focus) current.focus();
  const [x,y,count,r,b] = p, all = population(p);
  for (const label of el('grid').querySelectorAll('[data-axis]')) {
    label.classList.toggle('axis',[x,y][Number(label.dataset.axis)]===Number(label.textContent));
  }
  say('bin',names[metric]+' · '+x+' and '+y);
  say('explain', num(count)+' of '+num(all)+' pairs in this group remain open ('+pct(count/all)+').');
  const [red,nr] = frontier.codes[0][r], [blue,nb] = frontier.codes[1][b];
  say('caption19','19 vertices · Tree '+num(r));
  say('caption17','17 vertices · Tree '+num(b));
  draw(el('tree19'),red);
  draw(el('tree17'),blue);
  say('repeat','Across the map, the first tree appears in '+num(nr)+(nr===1?' unresolved pair':' unresolved pairs')+
      ' and the second in '+num(nb)+'. Orange marks a center of each tree.');
  if (save) history.replaceState(null,'','#'+[metric,Number(rate),x,y].join('/'));
}

function render(m, share, choice) {
  metric=m;
  rate=share;
  nodes=new Map();
  current=null;
  el('attr').value=String(m);
  for (const k of ['rate','count']) el(k).setAttribute('aria-pressed',rate===(k==='rate'));
  say('definition',descriptions[m]);
  const panel=frontier.panels[m];
  const best=panel.reduce((a,b)=>value(a)>=value(b) ? a : b);
  const max=value(best), min=Math.min(...panel.map(value));
  say('max','Peak '+(rate?pct(max):num(max)));
  say('method', (rate ? 'Color tracks the unresolved share within each group.' : 'Color tracks the number of unresolved pairs within each group.')+
    ' The scale is logarithmic. Each example favors trees that recur in many gaps. Tree numbers use the Atlas catalogue.');
  const grid=el('grid');
  grid.replaceChildren();
  const axis = k=>[...new Set(panel.map(p=>p[k]))].sort((a,b)=>a-b);
  const rows=axis(0),cols=axis(1);
  grid.style.setProperty('--cols',cols.length);
  function label(n,k) {
    const span=document.createElement('span');
    span.textContent=n;
    if (n!=='') span.dataset.axis=k;
    grid.append(span);
  }
  label('');
  cols.forEach(y=>label(y,1));
  const data=new Map(panel.map(p=>[p[0]+','+p[1],p]));
  for (const x of rows) {
    label(x,0);
    for (const y of cols) {
      const key=x+','+y;
      if (!data.has(key)) {
        grid.append(document.createElement('i'));
        continue;
      }
      const p=data.get(key), f=Math.log(value(p)/min)/Math.log(max/min);
      const button=document.createElement('button');
      button.style.background='color-mix(in srgb, var(--deep) '+(100*f)+'%, var(--light))';
      button.title=names[m]+' '+x+' and '+y+' · '+num(p[2])+' of '+num(population(p))+' unresolved';
      button.setAttribute('aria-label',button.title);
      button.setAttribute('aria-pressed','false');
      button.tabIndex=-1;
      button.dataset.key=key;
      button.onclick=()=>select(key);
      button.onkeydown=e=>{
        const dirs={ArrowRight:[0,1],ArrowLeft:[0,-1],ArrowUp:[-1,0],ArrowDown:[1,0]};
        if (!(e.key in dirs)) return;
        e.preventDefault();
        const [dx,dy]=dirs[e.key];
        let i=rows.indexOf(x),j=cols.indexOf(y);
        do {
          i=(i+dx+rows.length)%rows.length;
          j=(j+dy+cols.length)%cols.length;
        } while (!nodes.has(rows[i]+','+cols[j]));
        select(rows[i]+','+cols[j],true);
      };
      grid.append(button);
      nodes.set(key,{p,button});
    }
  }
  select(nodes.has(choice) ? choice : best[0]+','+best[1]);
}

function restore() {
  const [m,share,x,y]=location.hash.slice(1).split('/');
  render(['1','2'].includes(m) ? +m : 0,share==='1',x+','+y);
}
say('remaining',num(frontier.size));
say('summary',num(total-frontier.size)+' of '+num(total)+' pairs have a proof here. The gaps involve '+
    num(frontier.distinct[0])+' distinct trees on 19 vertices and '+num(frontier.distinct[1])+' on 17.');
el('attr').onchange=e=>render(Number(e.target.value),rate);
el('count').onclick=()=>render(metric,false);
el('rate').onclick=()=>render(metric,true);
window.addEventListener('hashchange',restore);
restore();
