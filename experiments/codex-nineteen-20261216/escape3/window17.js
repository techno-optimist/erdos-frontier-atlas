// Test a list of pairs of orders (19,17). Feed the output of pairrows.cpp.
'use strict';
const assert = require('node:assert/strict');
const {placements} = require('../escape/windows.js');
const lines = require('node:fs').readFileSync(0, 'utf8').trim().split('\n');
const requests = lines.map(line => {
  const [i,j,word,...tree] = line.split(' ');
  assert.ok(/^[()]{38}$/.test(word));
  assert.equal(tree.length, 17);
  return {i:+i, j:+j, word, tree:tree.map(Number)};
});
const want = new Set(requests.map(q => q.word));
assert.equal(new Set(requests.map(q => q.i+' '+q.j)).size, requests.length);

const plain = [0,1,3,7,15];
function weight(m) {
  let n = 0;
  for (; m; m &= m-1) ++n;
  return n;
}

// The multiset of four columns determines a pattern up to column names.
// Use zero columns to pad a matrix with fewer than four neighbors.
function key(rows) {
  let used = rows.reduce((a,b) => a|b, 0);
  const columns = [];
  for (; used; used &= used-1) {
    const bit = used & -used;
    let mask = 0;
    for (let r=0; r<4; ++r) if (rows[r+1] & bit) mask |= 1<<r;
    columns.push(mask);
  }
  while (columns.length < 4) columns.push(0);
  return columns.sort((a,b) => a-b).join(',');
}

function possible(tree) {
  const out = new Set(), rows = [0];
  function visit(i, selected, adjacent) {
    if (i === 5) { out.add(key(rows)); return; }
    for (let v=0; v<17; ++v) {
      if ((selected|adjacent) & (1<<v)) continue;
      const neighbors = tree[v];
      if (weight(neighbors)>i || weight(adjacent|neighbors)>4) continue;
      rows[i] = neighbors;
      visit(i+1, selected|(1<<v), adjacent|neighbors);
    }
  }
  visit(1, 0, 0);
  return out;
}

// A row may join the components of its neighbors only if all are distinct.
function forest(rows) {
  const parent = [0,1,2,3];
  function root(j) { return parent[j] === j ? j : root(parent[j]); }
  for (const row of rows) {
    let first = -1;
    for (let j=0; j<4; ++j) if (row & (1<<j)) {
      const r = root(j);
      if (r === first) return false;
      if (first < 0) first = r;
      else parent[r] = first;
    }
  }
  return true;
}

function subrows(rows, visit) {
  const take = [];
  function rec(i) {
    if (i === 5) { visit(take, rows.map((m,j) => m ^ take[j])); return; }
    for (let m=rows[i]; ; m=(m-1)&rows[i]) {
      take[i] = m;
      rec(i+1);
      if (!m) break;
    }
  }
  rec(0);
}

// Permute one group's rows, retaining all disjoint placements.
function overlay(a, b, visit) {
  const rows = [];
  function rec(i, used) {
    if (i === 5) { visit(rows); return; }
    const seen = new Set();
    for (let j=0; j<5; ++j) if (!(used & (1<<j)) && !(a[i] & b[j])) {
      if (seen.has(b[j])) continue;
      seen.add(b[j]);
      rows[i] = a[i] | b[j];
      rec(i+1, used|(1<<j));
    }
  }
  rec(0, 0);
}

const cases = [], signatures = new Set();
function add(a, b, c) {
  const menu = new Set();
  overlay(a, b, ab => overlay(ab, c, rows => {
    const word = rows.slice().sort((x,y) => x-y).map(x => x.toString(16)).join('');
    menu.add(word);
    signatures.add(word);
  }));
  assert.ok(menu.has('0137f'));
  cases.push({pattern:key(a), menu:[...menu]});
}

subrows(plain, (a, other) => {
  if (a.filter(Boolean).length !== 4 || !forest(a)) return;
  if (forest(other)) add(a, other, [0,0,0,0,0]);
  else subrows(other, (b, c) => {
    if (b.filter(Boolean).length >= 2 && forest(b)) add(a, b, c);
  });
});
assert.equal(cases.length, 1036);
assert.equal(signatures.size, 34);

const hits = new Map();
for (const odd of signatures) {
  const reachable = new Set();
  for (const even of ['0137f','1127f','1235f'])
    for (const w of placements(even, odd)) if (want.has(w)) reachable.add(w);
  hits.set(odd, reachable);
}
const filter = process.argv.includes('--filter');
const candidates = new Set();
for (const reached of hits.values()) for (const word of reached) candidates.add(word);
const cache = new Map();
for (const {i,j,word,tree} of requests) {
  if (filter && (!candidates.has(word) || hits.get('0137f').has(word))) continue;
  if (!cache.has(j)) {
    const allowed = possible(tree);
    cache.set(j, cases.filter(q => allowed.has(q.pattern)));
  }
  const required = cache.get(j);
  assert.ok(required.length, 'no compatible window');
  const covered = required.every(q => q.menu.some(s => hits.get(s).has(word)));
  if (filter) {
    if (covered) console.log(i,j);
  } else {
    assert.ok(covered, 'uncovered pair '+i+' '+j);
    assert.ok(!hits.get('0137f').has(word), 'already in the fixed three lists');
  }
}
if (!filter) console.log('PASS', requests.length, 'pairs,', want.size, 'spanning shapes,',
            cache.size, 'order-17 shapes');
