'use strict';
// Classify every star-peeling host for descending orders 9,7,5,3.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const online7 = new Set([
  4194838, 2130517, 2130957, 4194837, 4194891, 4195331, 2101847, 2102287,
  2359391, 2359831, 2130071, 2130511, 2130951, 4194391, 4194831,
]);
const pairs = [[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
const first = m => 31 - Math.clz32(m & -m);
function pop(m) {
  let n = 0;
  for (; m; m &= m - 1) n++;
  return n;
}

function key7(a, b, c, A, B, C) {
  let key = ((a >> B) & 1) + 2*((a >> C) & 1) + 4*((b >> C) & 1);
  const low = (a | b | c) & ~((1 << A) | (1 << B) | (1 << C));
  for (let p = low; p; p &= p - 1) {
    const bit = p & -p;
    const m = Number(!!(a & bit)) + 2*Number(!!(b & bit)) + 4*Number(!!(c & bit));
    key += 1 << (3*m);
  }
  return key;
}

// Pick the six core edges, then the multiplicities of nonsingleton masks.
// Singleton multiplicities are forced. Labels 4 onward have increasing masks.
function families(visit) {
  const multi = [15,14,13,12,11,10,9,7,6,5,3];
  for (let inner = 0; inner < 64; ++inner) {
    const g = new Int32Array(24), left = [8,6,4,2], count = new Int32Array(16);
    pairs.forEach(([x,y], j) => {
      if ((inner >> j) & 1) {
        g[x] |= 1 << y;
        g[y] |= 1 << x;
        --left[x];
      }
    });
    function step(index) {
      if (index === multi.length) {
        for (let i = 0; i < 4; ++i) count[1 << i] = left[i];
        let n = 4;
        for (let m = 1; m <= 15; ++m) {
          for (let j = 0; j < count[m]; ++j) {
            for (let p = m; p; p &= p - 1) g[first(p)] |= 1 << n;
            g[n++] = m;
          }
        }
        visit(inner, g, n);
        for (let i = 0; i < 4; ++i) g[i] &= 15;
        return;
      }
      const m = multi[index];
      let max = 8;
      for (let p = m; p; p &= p - 1) max = Math.min(max, left[first(p)]);
      for (let k = 0; k <= max; ++k) {
        count[m] = k;
        for (let p = m; p; p &= p - 1) left[first(p)] -= k;
        step(index + 1);
        for (let p = m; p; p &= p - 1) left[first(p)] += k;
      }
    }
    step(0);
  }
}

function key9(inner, g, n) {
  let key = BigInt(inner);
  for (let i = 4; i < n; ++i) key += 1n << BigInt(6 + 4*(g[i] - 1));
  return key;
}

// Input is a simple undirected graph with exactly order-1 edges.
// Reject unless the live support is a connected order-vertex tree.
// Canonical name = least rooted word over the one or two centers.
function shape(g, order) {
  let live = 0;
  for (let i = 0; i < g.length; ++i) if (g[i]) live |= 1 << i;
  if (pop(live) !== order) return null;
  let reached = live & -live, queue = reached;
  while (queue) {
    const v = first(queue);
    queue &= queue - 1;
    const fresh = g[v] & ~reached;
    reached |= fresh;
    queue |= fresh;
  }
  if (reached !== live) return null;
  function rooted(v, parent) {
    const children = [];
    for (let m = g[v] & ~parent; m; m &= m - 1) children.push(rooted(first(m), 1 << v));
    return '(' + children.sort().join('') + ')';
  }
  while (pop(live) > 2) {
    let next = 0;
    for (let m = live; m; m &= m - 1) {
      const p = g[first(m)] & live;
      if (p & (p - 1)) next |= m & -m;
    }
    live = next;
  }
  const a = rooted(first(live), 0);
  if (!(live & (live - 1))) return a;
  const b = rooted(first(live & (live - 1)), 0);
  return a < b ? a : b;
}

function catalogue(n) {
  let prev = [new Int32Array(n)];
  for (let k = 2; k <= n; ++k) {
    const next = new Map();
    for (const g of prev) for (let i = 0; i < k - 1; ++i) {
      const h = g.slice();
      h[i] |= 1 << (k - 1);
      h[k - 1] |= 1 << i;
      const key = shape(h, k);
      assert(key);
      if (!next.has(key)) next.set(key, h);
    }
    if (k === n) return [...next.keys()].sort();
    prev = [...next.values()];
  }
}

// Choose each possible online suffix as an ordered 6,4,2-star decomposition.
// Row masks omit earlier centers. Only the 8 edges left over need a tree test.
function classify(g) {
  const hits = new Map(), n = g.length;
  if (n > 18) return hits; // at most 9 new and 9 suffix vertices
  function flip(i, mask) {
    g[i] ^= mask;
    for (let m = mask; m; m &= m - 1) g[first(m)] ^= 1 << i;
  }
  for (let A = 0; A < 4; ++A) {
    const ca = g[A];
    if (pop(ca) < 6) continue;
    for (let B = 0; B < n; ++B) {
      const cb = g[B] & ~(1 << A);
      if (B === A || pop(cb) < 4) continue;
      for (let C = 0; C < n; ++C) {
        const cc = g[C] & ~((1 << A) | (1 << B));
        if (C === A || C === B || pop(cc) < 2) continue;
        if (!(g[A] & g[B] & g[C])) continue;
        const inner = ((ca >> B) & 1) + ((ca >> C) & 1) + ((cb >> C) & 1);
        if (inner < 2) continue;
        for (let a = ca; a; a = (a - 1) & ca) {
          if (pop(a) !== 6) continue;
          for (let b = cb; b; b = (b - 1) & cb) {
            if (pop(b) !== 4) continue;
            if (((a >> B) & 1) + ((a >> C) & 1) + ((b >> C) & 1) < 2) continue;
            for (let c = cc; c; c = (c - 1) & cc) {
              if (pop(c) !== 2 || !online7.has(key7(a, b, c, A, B, C))) continue;
              flip(A, a); flip(B, b); flip(C, c);
              const code = shape(g, 9);
              flip(A, a); flip(B, b); flip(C, c);
              if (code && !hits.has(code)) hits.set(code, [A,B,C,a,b,c]);
            }
          }
        }
      }
    }
  }
  return hits;
}

function keys9() {
  return fs.readFileSync(path.join(__dirname, 'keys.txt'), 'utf8').trim().split(/\s+/);
}

function run(mode) {
  assert([undefined, '--proof', '--list'].includes(mode));
  for (const key of online7) {
    let low = 0;
    for (let m = 1; m <= 7; ++m) low += (key >> (3*m)) & 7;
    assert(low <= 6 && (key >> 21) && pop(key & 7) >= 2);
  }
  const types = catalogue(9);
  assert.equal(types.length, 47);
  const must = [5,6,7,14,17,25,27,34,35,43,46];
  const singles = new Map(), extra = [], hosts = [], sizes = [0,0,0,0];
  const innerCounts = {};
  let total = 0, stars = 0, paths = 0;
  families((inner, graph, n) => {
    ++total;
    const g = graph.subarray(0, n);
    const hits = classify(g);
    if (hits.has(types[46])) {
      ++stars;
      if (hits.has(types[3])) ++paths;
    }
    if (hits.size === 47) {
      const K = key9(inner, g, n);
      hosts.push([K.toString(), types.map(t => hits.get(t))]);
      ++sizes[n - 9];
      innerCounts[inner] = (innerCounts[inner] || 0) + 1;
    } else if (hits.size === 46 || must.every(i => hits.has(types[i]))) {
      const missing = types.flatMap((t,i) => hits.has(t) ? [] : [i]);
      const K = key9(inner, g, n).toString();
      if (missing.length === 1) singles.set(missing[0], K);
      if (must.every(i => hits.has(types[i]))) extra.push([missing, K]);
    }
  });
  assert.deepEqual([...singles.keys()].sort((a,b) => a-b), must);
  assert.deepEqual(extra.map(([gap]) => gap.join(',')).sort(), ['2,16,28','36,39','36,39']);
  assert.deepEqual([total, stars, paths, hosts.length], [120108,3028,582,78]);
  assert.deepEqual(sizes, [6,27,34,11]);
  assert.deepEqual(innerCounts, {31:1,47:6,59:3,63:68});
  hosts.sort(([a],[b]) => BigInt(a) < BigInt(b) ? -1 : 1);
  const keys = hosts.map(([k]) => k);
  assert.equal(new Set(keys).size, 78);
  if (mode === '--list') return console.log(keys.join('\n'));
  assert.deepEqual(keys, keys9());
  if (mode === '--proof') return console.log(JSON.stringify({online7: [...online7], hosts}));
  console.log('peeling, star, star and path, online', total, stars, paths, hosts.length);
  console.log('by order 9..12', sizes, 'by core mask', innerCounts);
  for (const i of must) console.log('misses only', i, types[i], singles.get(i));
  for (const [gap, k] of extra) console.log('misses only', gap, k);
  types.forEach((t, i) => console.log(i, t));
  console.log('PASS 78 online keys, six minimum test sets of size 13');
}

if (require.main === module) run(process.argv[2]);
module.exports = {pairs, first, pop, shape, catalogue, keys9};
