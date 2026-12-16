'use strict';

// The order-19 tree is the horizontal coordinate throughout.
const $ = id => document.getElementById(id);
const sets = [atlas.rows, atlas.columns];
const [width, height] = sets.map(set => set.length);
const decisions = atlas.runs.map(runs => {
  const line = [];
  for (let i = 0; i < runs.length; i += 2)
    line.push(...Array(runs[i+1]).fill(runs[i]));
  if (line.length !== height) throw Error('Wrong column length');
  return line;
});
const fmt = n => n.toLocaleString('en-US');
const proofs = [
  ['Strict removal', '#28665a', 'README.md#checking-the-chain', r => {
    const sum = [...r.slice(1)].reduce((s, d) => s + parseInt(d, 16), 0);
    return 'The smaller branch loads add to ' + sum + '. The center permits up to ' +
      (r.length - 1) + '. Removing this 19-tree leaves a half graph for order 17 and below.';
  }],
  ['Three nonleaves', '#a8c8ad', '../../three/README.md', () =>
    'Exactly two branches of the 19-tree have leaves. Their hubs and the center are its three nonleaves. The leaf trades work for any smaller requests.'],
  ['High degree', '#89562c', '../../../codex-tree-lab-20261216/packing/branches19.md', (r, b) =>
    'The largest degree of this 17-tree is ' + Math.max(b.length, parseInt(b[0], 16)+1) +
    '. The high-degree argument works from 13 up, with no condition on the spanning tree.'],
  ['Two branches', '#ddab46', '../../arms/README.md', (r, b) =>
    'The positive loads on the 17-tree are ' + b[0] + ' and ' + b[1] +
    '. Borrowing edges to grow two arms of a star works for every 19-tree.'],
  ['No center leaves', '#624c73', '../README.md', () =>
    'Both trees belong to the smaller family of 4,698 pairs. Its proof combines fixed placements, changes to the even packing and choices that depend on smaller trees.'],
  ['Fixed placement', '#6d93b0', 'README.md#searching-the-remaining-pairs', () =>
    'The checker removes both trees from the odd half on shared labels. Their 34 edges leave one of 505 graphs that accept every smaller odd request.'],
  ['Adaptive choice', '#b24225', 'README.md#adaptive-placements', () =>
    'Several placements cooperate. Once the smaller trees are known, at least one of the remaining graphs accepts them all. The even orders use the other half.'],
  ['Undecided', '#221e1a', 'README.md', () =>
    'The arguments on this page leave this pair undecided. A gap in a search cannot rule out a packing.']
];
const pos = [sets[0].indexOf('33322'), sets[1].indexOf('33221')];
const targets = proofs.map(() => []);
const ctx = $('cells').getContext('2d');
const sw = ctx.canvas.width / width, sh = ctx.canvas.height / height;
decisions.forEach((line, x) => line.forEach((code, y) => {
  targets[code].push([x, y]);
  ctx.fillStyle = proofs[code][1];
  ctx.fillRect(x*sw, y*sh, sw, sh);
}));
if (targets.some((a, i) => a.length !== atlas.counts[i])) throw Error('Decision count');
$('total').textContent = fmt(width*height - targets[7].length) + ' of ' + fmt(width*height) + ' covered';

function tree(n, code) {
  const digits = Array.from(code, d => parseInt(d, 16));
  const units = digits.reduce((sum, d) => sum + (d || 1), 0);
  const dx = 382 / units;
  let edges = '', dots = '', left = 14, leaves = 0;
  function dot(x, y, radius, style) {
    dots += '<circle cx="'+ x +'" cy="'+ y +'" r="'+ radius +'" class="'+ style +'"/>';
  }
  function link(x, y, u, v) {
    edges += 'M'+x+' '+y+' L'+u+' '+v+' ';
  }
  dot(205, 13, 6.7, 'center');
  for (const load of digits) {
    const span = dx * (load || 1), x = left + span / 2;
    link(205, 13, x, 66);
    dot(x, 66, load ? 5.6 : 4.5, load ? 'hub' : 'leaf');
    for (let j = 0; j < load; j++) {
      const lx = left + dx * (j + .5);
      link(x, 66, lx, 116);
      dot(lx, 116, 4.5, 'leaf');
    }
    if (!load) leaves++;
    left += span;
  }
  const svg = $('tree' + n);
  svg.setAttribute('aria-label', 'Tree of order ' + n + '. Branch loads ' + digits.join(', '));
  svg.innerHTML = '<path d="' + edges + '"/>' + dots;
  $('detail'+n).textContent = (code.length - leaves) + ' hubs · ' + leaves +
    (leaves === 1 ? ' center leaf' : ' center leaves');
}

function show(x, y) {
  pos[0] = Math.min(width - 1, Math.max(0, x));
  pos[1] = Math.min(height - 1, Math.max(0, y));
  const pair = sets.map((set, axis) => {
    const n = axis ? 17 : 19, index = pos[axis];
    $('code'+n).selectedIndex = index;
    tree(n, set[index]);
    $('pos'+n).textContent = (index+1)+' / '+set.length;
    return set[index];
  });
  const code = decisions[pos[0]][pos[1]];
  const [title, mark, url, explain] = proofs[code];
  $('hair').style.setProperty('--x', (pos[0]+.5)*100/width + '%');
  $('hair').style.setProperty('--y', (pos[1]+.5)*100/height + '%');
  $('proof').style.setProperty('--mark', mark);
  $('heading').textContent = title;
  $('pair').textContent = pair.join(' × ');
  $('reason').textContent = explain(...pair);
  $('edges').hidden = code !== 6;
  if (code === 6) $('edges').href = 'edges.html#'+pair.join('/');
  $('more').href = url;
  $('more').textContent = code === 7 ? 'Read the search limits' : 'Read the argument';
  for (const button of $('key').children)
    button.setAttribute('aria-current', String(Number(button.dataset.code) === code));
}

function change(axis, v) {
  const size = sets[axis].length;
  pos[axis] = (v + size) % size;
  show(...pos);
}
sets.forEach((set, axis) => {
  const n = axis ? 17 : 19;
  for (const code of set) $('code'+n).add(new Option(code, code));
  $('code'+n).onchange = e => change(axis, e.target.selectedIndex);
  $('back'+n).onclick = () => change(axis, pos[axis]-1);
  $('next'+n).onclick = () => change(axis, pos[axis]+1);
});
targets.forEach((list, i) => {
  if (!list.length) return;
  const btn = document.createElement('button');
  btn.type = 'button';
  btn.dataset.code = String(i);
  btn.style.setProperty('--mark', proofs[i][1]);
  btn.innerHTML = '<b></b>' + proofs[i][0] + '<span>'+fmt(list.length)+'</span>';
  let cycle = 0;
  btn.onclick = () => {
    if (list.length > 1 && list[cycle].every((v, j) => pos[j] === v))
      cycle = (cycle + 1) % list.length;
    show(...list[cycle]);
    cycle = (cycle + 1) % list.length;
  };
  $('key').appendChild(btn);
});
$('cells').onclick = e => {
  const box = e.target.getBoundingClientRect();
  show(Math.floor((e.clientX - box.left)*width/box.width),
       Math.floor((e.clientY - box.top)*height/box.height));
};
$('cells').onkeydown = e => {
  const shift = {ArrowLeft:[-1,0], ArrowRight:[1,0], ArrowUp:[0,-1], ArrowDown:[0,1]}[e.key];
  if (!shift) return;
  e.preventDefault();
  show(pos[0] + shift[0], pos[1] + shift[1]);
};
show(...pos);
