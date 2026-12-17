'use strict';

const $ = id => document.getElementById(id);
const colors = ['red', 'blue', 'rest'];
const roles = ['19-tree', '17-tree', 'Remainder'];
const label = (a, b) => Math.min(a, b) + '–' + Math.max(a, b);
const edges = new Map();
const state = {pair:'', picks:[], at:0, edge:''};

function parse(word, n, shape, owner, role) {
  const tree = new Map();
  const vertices = [];
  for (const [i,c] of [...word].entries()) {
    if (c === '-') continue;
    vertices.push(i);
    tree.set(i, []);
  }
  let roots = 0;
  for (const i of vertices) {
    const j = parseInt(word[i], 19);
    if (i === j) { roots++; continue; }
    const key = label(i, j);
    if (!tree.has(j) || !edges.has(key) || owner.get(key) !== 2) throw Error('Bad edge ' + key);
    tree.get(i).push(j);
    tree.get(j).push(i);
    owner.set(key, role);
  }
  if (tree.size !== n || roots !== 1) throw Error('Bad tree size');
  // Recover the unique center directly from the labeled edges.
  for (const center of vertices) {
    const used = new Set([center]);
    const branches = tree.get(center).map(hub => {
      used.add(hub);
      const leaves = tree.get(hub).filter(v => v !== center).sort((a,b) => a-b);
      for (const leaf of leaves) used.add(leaf);
      return {hub, leaves};
    }).sort((a,b) => b.leaves.length - a.leaves.length || a.hub - b.hub);
    if (used.size !== n) continue;
    const code = branches.map(b => b.leaves.length.toString(16)).join('').toUpperCase();
    if (code === shape && branches[1].leaves.length) return {center, branches};
  }
  throw Error('Wrong branch loads');
}

function decode(pair, [words, ...lines]) {
  if (words.length !== 38) throw Error('Bad placement');
  const [r,b] = pair.split('/');
  const owner = new Map([...edges.keys()].map(key => [key,2]));
  const red = parse(words.slice(0,19), 19, r, owner, 0);
  const blue = parse(words.slice(19), 17, b, owner, 1);
  return {owner, red, blue, lines};
}

function draw(id, tree) {
  const path = [], dots = [];
  const step = 498/tree.branches.reduce((s,b) => s + Math.max(1, b.leaves.length), 0);
  function node(i, x, y, from) {
    let focus = '';
    if (from) {
      if (label(i, from.i) === state.edge) focus = 'focus';
      path.push('<line x1="'+from.x+'" y1="'+from.y+'" x2="'+x+'" y2="'+y+'" class="'+focus+'"/>');
    }
    const selected = state.edge.split('–').includes(String(i));
    dots.push('<g class="'+(selected ? 'focus' : '')+'"><circle cx="'+x+'" cy="'+y+'" r="12.7"/>'+
      '<text x="'+x+'" y="'+y+'">'+i+'</text></g>');
    return {i,x,y};
  }
  const center = node(tree.center,250,17);
  let start = 0;
  for (const {hub, leaves} of tree.branches) {
    const count = Math.max(1,leaves.length);
    const parent = node(hub, 1+step*(start+count/2), 91, center);
    leaves.forEach((i, j) => node(i,1+step*(start+j+.5), 167, parent));
    start += count;
  }
  $(id).innerHTML = path.join('') + dots.join('');
}

function refresh() {
  const {at, picks, edge} = state;
  const item = picks[at];
  for (const [key, cell] of edges) {
    const owner = item.owner.get(key);
    cell.className = colors[owner];
    cell.tabIndex = key === edge ? 0 : -1;
    cell.setAttribute('aria-pressed', String(key === edge));
    cell.title = 'Edge ' + key + ', ' + roles[owner];
    cell.setAttribute('aria-label', cell.title);
  }
  $('counter').textContent = 'Placement ' + (at+1) + ' of ' + picks.length;
  $('selected').textContent = 'Edge ' + edge;
  $('owner').textContent = roles[item.owner.get(edge)];
  const counts = [0,0,0];
  picks.forEach((entry,i) => {
    const role = entry.owner.get(edge);
    const bar = $('ribbon').children[i];
    counts[role]++;
    bar.className = colors[role];
    bar.setAttribute('aria-pressed',String(i === at));
    bar.title = 'Placement ' + (i+1) + ', ' + roles[role];
    bar.setAttribute('aria-label',bar.title);
    bar.tabIndex = i === at ? 0 : -1;
  });
  $('counts').textContent = roles.map((text,i) => text + ' in ' + counts[i]).join(' · ');
  $('line').textContent = (item.lines.length > 1 ? 'Lines ' : 'Line ') +
    item.lines.join(' and ') + ' of extra.txt';
  $('repeatnote').textContent = item.lines.length === 1 ?
    'One record for this labeling.' :
    'Two records share these 34 edges and give different continuations.';
  draw('red',item.red);
  draw('blue',item.blue);
}

function step(delta) {
  state.at = (state.at + delta + state.picks.length) % state.picks.length;
  refresh();
}

function selectPair(pair, at=0) {
  state.pair = pair;
  $('pair').value = pair;
  const [r,b] = pair.split('/');
  $('redcode').textContent = r;
  $('bluecode').textContent = b;
  state.picks = layouts[pair].map(record => decode(pair,record));
  state.at = at;
  // Start with an edge whose owner changes often in these records.
  let best = -1;
  for (const key of edges.keys()) {
    const counts = [0,0,0];
    for (const pick of state.picks) counts[pick.owner.get(key)]++;
    const change = state.picks.length - Math.max(...counts);
    if (change > best) { state.edge = key; best = change; }
  }
  $('ribbon').replaceChildren();
  state.picks.forEach((_,i) => {
    const button = document.createElement('button');
    button.type = 'button';
    button.onclick = () => { state.at = i; refresh(); };
    button.onkeydown = event => {
      if (!['ArrowLeft','ArrowRight'].includes(event.key)) return;
      event.preventDefault();
      step(event.key === 'ArrowLeft' ? -1 : 1);
      $('ribbon').children[state.at].focus();
    };
    $('ribbon').append(button);
  });
  refresh();
}

function position(node,i,j) {
  node.style.gridArea = (i+2)+' / '+(j+1);
  $('chart').append(node);
}

for (let i=0; i<19; i++) {
  const title = document.createElement('span');
  title.textContent = i;
  if (i) position(title,-1,i);
  if (i <= 8) position(title.cloneNode(true),i,0);
}
for (let i=0; i<=8; ++i) for (let j=i+1; j<19-i; ++j) {
  const button = document.createElement('button'), key = label(i,j);
  button.type = 'button';
  button.onclick = () => { state.edge = key; refresh(); };
  button.onkeydown = event => {
    const next = {ArrowLeft:[i,j-1], ArrowRight:[i,j+1],
      ArrowUp:[i-1,j], ArrowDown:[i+1,j]}[event.key];
    if (!next) return;
    event.preventDefault();
    if (next[0] >= next[1]) return;
    const target = edges.get(label(...next));
    if (target) { target.click(); target.focus(); }
  };
  position(button,i,j);
  edges.set(key,button);
}

for (const pair of Object.keys(layouts))
  $('pair').add(new Option(pair.replace('/',' × '),pair));
$('pair').onchange = () => selectPair($('pair').value);
$('prev').onclick = () => step(-1);
$('next').onclick = () => step(1);
const repeats = [];
for (const [pair, records] of Object.entries(layouts)) {
  records.forEach((record,i) => { if (record.length > 2) repeats.push([pair,i]); });
}
let repeat = 0;
$('repeat').onclick = () => {
  selectPair(...repeats[repeat]);
  repeat = (repeat+1) % repeats.length;
};
const requested = location.hash.slice(1);
selectPair(Object.prototype.hasOwnProperty.call(layouts, requested) ? requested : '33331/2221110');
