// Compare actual free trees, independently of part labels and center choices.
'use strict';
const assert = require('node:assert/strict');
const {family, partitions} = require('./pairing.js');

function inspect(n, edges) {
  assert.equal(edges.length, n - 1);
  const adj = Array.from({length:n}, () => []);
  for (const [i,j] of edges) {
    assert.ok(i !== j && !adj[i].includes(j));
    adj[i].push(j);
    adj[j].push(i);
  }
  const seen = new Set([0]);
  for (const v of seen) for (const u of adj[v]) seen.add(u);
  assert.equal(seen.size, n);
  function rooted(v, parent) {
    const kids = adj[v].filter(w => w !== parent).map(w => rooted(w,v));
    return '(' + kids.sort().join('') + ')';
  }
  const key = adj.map((_,i) => rooted(i,-1)).sort()[0];
  let diameter = 0;
  for (let root = 0; root < n; ++root) {
    const dist = new Map([[root,0]]);
    for (const [v,d] of dist) for (const u of adj[v]) if (!dist.has(u)) {
      dist.set(u, d+1);
      diameter = Math.max(diameter, d+1);
    }
  }
  return {key, diameter, hubs:adj.filter(a => a.length >= 3).length};
}

for (let n=5; n<=20; ++n) {
  const spiders = new Set(), short = new Set();
  const counts = {};
  for (const t of family(n)) {
    const s = inspect(n,t.walk), h = inspect(n,t.spread);
    assert.ok(s.hubs<=1 && h.diameter<=4);
    assert.equal(h.diameter, {'Diameter four':4, 'Double star':3, 'Star':2}[t.kind]);
    assert.ok(!spiders.has(s.key) && !short.has(h.key));
    spiders.add(s.key);
    short.add(h.key);
    counts[t.rule]=(counts[t.rule]||0)+1;
  }
  // Count diameter-four trees via center partitions, plus all double stars and one star.
  const four = partitions(n-1).filter(row => row.filter(v=>v>1).length >= 2).length;
  assert.equal(short.size, four + Math.floor((n-2)/2) + 1);
  const intersection = [...spiders].filter(key => short.has(key)).length;
  assert.equal(intersection, n === 5 ? 3 : Math.floor((n-1)/2)+2);
  console.log('PASS', n, spiders.size, intersection, counts);
}
