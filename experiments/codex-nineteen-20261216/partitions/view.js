'use strict';
const el = id => document.getElementById(id);
const say = (id, value) => { el(id).textContent = value; };
const examples = {19:'3-3-3-3-3-3',17:'4-4-4-4'};
let bank, index, order, selected;

function draw(id, t) {
  const root = el(id);
  root.replaceChildren();
  function add(tag, attrs) {
    const item = document.createElementNS('http://www.w3.org/2000/svg',tag);
    for (const [k,v] of Object.entries(attrs)) item.setAttribute(k,v);
    root.append(item);
    return item;
  }
  const flat = id === 'spread';
  const title = flat ? 'Leaves per branch ' + t.loads.join(', ') : 'Spider with legs ' + t.lengths.join(', ');
  add('title', {id:id+'-title'}).textContent = title + '. Leg ' + (selected+1) + ' is filled.';
  for (const r of [65,146]) add('circle',{cx:0,cy:0,r,class:'guide'});
  const points = [[0,0]];
  function polar(v,a,r) { points[v] = [r*Math.sin(a), -r*Math.cos(a)]; }
  if (!flat) {
    t.legs.forEach((leg,i) => {
      const angle = i * Math.PI * 2 / t.legs.length;
      const start = leg.length === 1 ? 103 : Math.max(21, 65 - 4*Math.max(0,leg.length-4));
      leg.forEach((v,j) => polar(v,angle,start+(146-start)*j/Math.max(1,leg.length-1)));
    });
  } else {
    const weights = t.branches.map(branch => Math.pow(branch.length,0.75));
    const total = weights.reduce((a,b) => a+b,0);
    let pos = -Math.PI*weights[0]/total;
    t.branches.forEach((branch,i) => {
      const sector = 2*Math.PI*weights[i]/total;
      const a = pos + sector/2, width = Math.min(2.6,0.8*sector);
      polar(branch[0],a,branch.length===1 ? 103 : 65);
      const leaves = branch.length-1;
      branch.slice(1).forEach((v,j) => {
        polar(v,a+(leaves===1 ? 0 : width*(j/(leaves-1)-0.5)),146);
      });
      pos += sector;
    });
  }
  const chosen = new Set(t.legs[selected]);
  const mark = v => chosen.has(v) ? ' selected' : '';
  for (const [u,v] of t[id]) {
    const [x1,y1] = points[u], [x2,y2] = points[v];
    add('line',{x1,y1,x2,y2,class:'edge'+mark(v)});
  }
  points.forEach(([cx,cy],v) => {
    const small = !flat && t.lengths[0]>=11 && t.legs[0].includes(v);
    add('circle',{cx,cy,r:v ? (small ? 2.55 : 4.3) : 6.5,class:v ? 'node'+mark(v) : 'origin'});
  });
}

function trace(id) {
  selected = id;
  const t = bank[index];
  Array.from(el('buttons').children).forEach((button,i) => button.setAttribute('aria-pressed',i===id));
  const n = t.lengths[id];
  say('highlight', 'Leg ' + (id+1) + ' · ' + n + (n===1 ? ' vertex' : ' vertices') + ' in orange on both sides.');
  draw('walk',t);
  draw('spread',t);
  history.replaceState(null,'','#'+[order,t.key,selected+1].join('/'));
}

function choose(i, leg = 0) {
  index = (i + bank.length) % bank.length;
  const t = bank[index];
  el('shape').selectedIndex = index;
  say('count', (index+1) + ' / ' + bank.length);
  say('legs', t.lengths.join(' '));
  say('loads', t.loads.join(' '));
  say('dia','Diameter ' + (t.lengths[0]+t.lengths[1]));
  say('right', t.kind);
  say('arms', t.branches.length + ' branches');
  const explanation = {
    path:['Split the path', 'Cut the path into two legs at a middle vertex. Keep their first neighbors and move the other vertices on each leg out to those neighbors. This gives the most even two-branch split.'],
    bundle:['Bundle the short legs', 'Spreading the long leg alone would count a double star twice. Keep that branch, then gather the ' + (t.lengths.length-1) + ' short legs into a second branch. The first short vertex becomes its hub.'],
    same:['Keep every edge', 'Each leg already has length one or two. Its first vertex carries at most one leaf, so this spider already has the required form.'],
    spread:['Open the legs', 'Keep the first vertex of each leg in place. Attach every later vertex on that leg directly to the first. A leg of length ' + t.lengths[0] + ' becomes a branch carrying ' + (t.lengths[0]-1) + ' leaves.']
  }[t.rule];
  say('rule',explanation[0]+' · '+t.changes+(t.changes===1 ? ' edge moves' : ' edges move'));
  say('detail',explanation[1]);
  el('buttons').replaceChildren();
  t.legs.forEach((vertices,j) => {
    const button = document.createElement('button');
    button.textContent = j+1;
    button.setAttribute('aria-label','Leg '+(j+1)+', length '+vertices.length);
    button.onclick = () => trace(j);
    el('buttons').append(button);
  });
  trace(leg>=0 && leg<t.legs.length ? leg : 0);
}

function partLabel(t) {
  if (t.rule==='path') return 'Path';
  const counts = new Map();
  for (const n of t.lengths) counts.set(n,1+(counts.get(n)||0));
  return [...counts].map(([n,k]) => k===1 ? n : k+'×'+n).join(' + ');
}

function setOrder(n, key = examples[n], leg = 0) {
  order = n;
  bank = family(n);
  el('shape').replaceChildren(...bank.map(t => new Option(partLabel(t),t.key)));
  for (const k of [19,17]) el('n'+k).setAttribute('aria-pressed',k===n);
  say('facts','At order ' + n + ' each family has ' + bank.length + ' shapes. Only ' + ((n-1)/2+2) + ' belong to both.');
  const i = bank.findIndex(t => t.key === key);
  choose(i<0 ? bank.findIndex(t => t.key===examples[n]) : i,leg);
}

function restore() {
  const [n,key,leg] = location.hash.slice(1).split('/');
  setOrder(n==='17' ? 17 : 19,key,Number(leg)-1);
}
el('shape').onchange = e => choose(e.target.selectedIndex);
el('prev').onclick = () => choose(index-1);
el('next').onclick = () => choose(index+1);
for (const k of [19,17]) el('n'+k).onclick = () => setOrder(k);
for (const rule of ['path','bundle','same']) el(rule).onclick = () => choose(bank.findIndex(t => t.rule===rule));
el('sample').onclick = () => setOrder(order);
window.addEventListener('hashchange',restore);
restore();
