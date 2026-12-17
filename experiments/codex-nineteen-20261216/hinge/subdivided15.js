'use strict';
// Supplementary order-15 census. See SUBDIVIDED15.md.
const assert = require('node:assert/strict');
const {first, pop, shape, catalogue} = require('./tail9.js');
const {keys13, decode13} = require('./tail13.js');
const decreasing = (a,b) => pop(b)-pop(a) || b-a;
const bank = keys13().map(k => {
  assert(k.startsWith('7fff'));
  const low = decode13(k).slice(6).sort(decreasing);
  assert(low[0] === 63 && low[1] !== 63 && !low.includes(62));
  return low;
});
assert.equal(bank.length, 44);

// Add a degree-14 center A to the six old centers, the old common low,
// a subset of the remaining lows up to twins, and enough private leaves.
function expand(visit) {
  for (const row of bank) {
    const out = [127];
    function step(i,left) {
      if (i === row.length) {
        visit([...out, ...Array(left).fill(1)]);
        return;
      }
      let end = i+1;
      while (end < row.length && row[end] === row[i]) ++end;
      for (let count = 0; count <= left && count <= end-i; ++count) {
        for (let j = i; j < end; ++j) out.push(2*row[i] + Number(j-i < count));
        step(end, left-count);
        out.length -= end-i;
      }
    }
    step(1,7);
  }
}

// For any once-subdivided 8-tree, the suffix centers are A through F.
// G plays the unique common low. Embed the other suffix lows and
// contract each remaining two-edge arm through its original center.
function subdivisions(input) {
  const n = input.length, rows = new Int32Array(7);
  for (let i = 0; i < n; ++i) {
    for (let p = input[i]; p; p &= p-1) rows[first(p)] |= 1 << i;
  }
  for (let i = 0; i < 7; ++i) assert.equal(pop(rows[i]), 8-i);
  const hits = new Set(), contracted = new Int32Array(n);
  const possible = new Int32Array(64);
  possible[0] = (1 << n)-1;
  for (let m = 1; m < 64; ++m) possible[m] = possible[m & (m-1)] & rows[first(m)];
  function record() {
    contracted.fill(0);
    for (const endpoints of rows) {
      assert.equal(pop(endpoints), 2);
      const a = endpoints & -endpoints, b = endpoints ^ a;
      if (contracted[first(a)] & b) return;
      contracted[first(a)] |= b;
      contracted[first(b)] |= a;
    }
    const t = shape(contracted,8);
    if (t) hits.add(t);
  }
  for (const low of bank) {
    function place(i,free,prev) {
      if (i === low.length) return record();
      const m = low[i];
      let choices = free & possible[m];
      if (m === low[i-1]) choices &= ~((2 << prev)-1);
      for (let p = choices; p; p &= p-1) {
        const v = first(p);
        for (let x = m; x; x &= x-1) rows[first(x)] ^= 1 << v;
        place(i+1, free ^ (1 << v), v);
        for (let x = m; x; x &= x-1) rows[first(x)] ^= 1 << v;
      }
    }
    place(1,possible[0],-1);
  }
  return hits;
}

// Full first-move search on the hosts passing all subdivision tests.
function openings(input) {
  const g = Array.from({length:7}, (_,i) => 127 ^ (1 << i));
  for (const m of input) {
    for (let p = m; p; p &= p-1) g[first(p)] |= 1 << g.length;
    g.push(m);
  }
  const full = (1 << g.length)-1, centers = [], hits = new Set();
  function flip(a,b) {
    g[a] ^= 1 << b;
    g[b] ^= 1 << a;
  }
  function clique() {
    for (let i = 0; i < 6; ++i) for (let j = 0; j < i; ++j) flip(centers[i],centers[j]);
  }
  function roots(used) {
    if (centers.length < 6) {
      for (let p = full ^ used; p; p &= p-1) {
        const v = first(p);
        if ((g[v] & used) !== used || pop(g[v]) < 12-centers.length) continue;
        centers.push(v);
        roots(used | (1 << v));
        centers.pop();
      }
      return;
    }
    clique();
    for (const low of bank) {
      if (low.length + 6 > g.length) continue;
      function place(i, free, prev) {
        if (i === low.length) {
          const code = shape(g,15);
          if (code) hits.add(code);
          return;
        }
        const m = low[i];
        let choices = free;
        if (i && low[i-1] === m) choices &= ~((2 << prev)-1);
        for (let q = m; q; q &= q-1) choices &= g[centers[first(q)]];
        for (let p = choices; p; p &= p-1) {
          const v = first(p);
          for (let q = m; q; q &= q-1) flip(v,centers[first(q)]);
          place(i+1, free ^ (1 << v), v);
          for (let q = m; q; q &= q-1) flip(v,centers[first(q)]);
        }
      }
      place(0,full ^ used,-1);
    }
    clique();
  }
  roots(0);
  return hits;
}

function main(mode) {
  const small = catalogue(8), all = catalogue(15);
  assert.equal(small.length, 23);
  assert.equal(all.length, 7741);
  const path = shape(Array.from({length:8}, (_,i) =>
    (i > 0 ? 1 << (i-1) : 0) | (i < 7 ? 1 << (i+1) : 0)), 8);
  const star = '(' + '()'.repeat(7) + ')';
  const required = new Set([0,1,4,10,12,14,15,16,17,18,20,22]);
  const forced = new Set(), survivors = [], sizes = {};
  let total = 0, u = 0, p = 0, both = 0, near = 0;
  expand(low => {
    ++total;
    const hits = subdivisions(low);
    if (hits.has(path)) ++p;
    if (hits.has(star)) ++u;
    if (hits.has(path) && hits.has(star)) ++both;
    const bad = small.flatMap((t,i) => hits.has(t) ? [] : [i]);
    if (bad.length === 1) {
      ++near;
      forced.add(bad[0]);
    }
    if (!bad.length) survivors.push(low);
    else assert(bad.some(id => required.has(id)));
  });
  assert.deepEqual([total,u,p,both,near,survivors.length], [12181,341,3564,265,97,34]);
  assert.deepEqual(forced, required);
  const seen = new Set(), counts = [];
  for (const low of survivors) {
    const n = 7 + low.length;
    sizes[n] = (sizes[n] || 0) + 1;
    const hits = openings(low);
    for (const code of hits) seen.add(code);
    counts.push(hits.size);
  }
  assert.deepEqual(sizes, {16:6,17:22,18:6});
  assert.deepEqual([Math.min(...counts),Math.max(...counts)], [1954,4541]);
  const missing = all.filter(t => !seen.has(t));
  const branch = '(' + '()'.repeat(6) + ')';
  assert(missing.includes('(' + branch.repeat(2) + ')'));
  assert.equal(seen.size, 7653);
  assert.equal(missing.length, 88);
  if (mode === '--data') {
    console.log(JSON.stringify({small,required:[...required],survivors,counts,missing}));
    return;
  }
  console.log('candidates, U, path, both, all subdivisions', total,u,p,both,survivors.length);
  console.log('support sizes', sizes, 'minimum subdivision tests', required.size);
  console.log('PASS 7653 openings across 34 hosts, 88 common misses');
}

if (require.main === module) main(process.argv[2]);
module.exports = {expand, subdivisions, openings};
