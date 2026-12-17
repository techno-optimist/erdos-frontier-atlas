'use strict';
// Solve the descending 11,9,7,5,3 game. See TAIL11.md.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {pairs, first, pop, shape, catalogue, keys9} = require('./tail9.js');

function decode9(key) {
  const K = BigInt(key), core = Number(K & 63n), low = [];
  for (let m = 1; m <= 15; ++m) {
    const count = Number((K >> BigInt(6 + 4*(m-1))) & 15n);
    for (let j = 0; j < count; ++j) low.push(m);
  }
  const edges = pairs.filter(([u,v], j) => (core >> j) & 1);
  const sequence = low.map((m,i) => [m,4+i]);
  sequence.sort(([a],[b]) => pop(b)-pop(a) || b-a);
  return {key, core, low, edges, sequence};
}

function inner(g, r) {
  let flags = 0, bit = 1;
  for (let i = 0; i < r; ++i) for (let j = i+1; j < r; ++j) {
    if ((g[i] >> j) & 1) flags |= bit;
    bit *= 2;
  }
  return flags;
}

function key11(g) {
  const counts = new Array(32).fill(0);
  for (let v = 5; v < g.length; ++v) counts[g[v]]++;
  return inner(g, 5).toString(16).padStart(3,'0')
    + counts.slice(1).map(x => x.toString(16)).join('');
}

// Add a degree-10 center to every online nine-host. Within each class of
// equal low masks, only the number of new center neighbors matters.
function expand(bank, visit) {
  for (const {low, edges} of bank) {
    const count = new Array(16).fill(0), pick = new Array(16).fill(0);
    for (const m of low) count[m]++;
    for (let a = 0; a < 16; ++a) {
      function add(m, remain) {
        if (m === 16) {
          const g = [a << 1, 0, 0, 0, 0];
          for (let p = a; p; p &= p - 1) g[1+first(p)] = 1;
          for (const [x,y] of edges) {
            g[x+1] |= 2 << y;
            g[y+1] |= 2 << x;
          }
          for (let j = 0; j < remain; ++j) g.push(1);
          for (let b = 1; b <= 15; ++b) {
            for (let j = 0; j < count[b]; ++j) g.push((b << 1) + Number(j < pick[b]));
          }
          for (let i = 5; i < g.length; ++i) {
            for (let p = g[i]; p; p &= p - 1) g[first(p)] |= 1 << i;
          }
          visit(g);
          return;
        }
        for (let j = 0; j <= Math.min(count[m], remain); ++j) {
          pick[m] = j;
          add(m+1, remain-j);
        }
      }
      add(1, 10-pop(a));
    }
  }
}

// All six trees on six vertices, listing the parent of vertices 1..5.
// Their once-subdivided trees force each subdivision vertex onto a center.
const six = [
  [0,1,2,3,4], [0,0,0,0,0], [0,0,0,0,1],
  [0,0,0,1,1], [0,0,0,1,4], [0,0,0,1,2],
];
function checkSix() {
  const types = six.map(tree => {
    const g = Array(6).fill(0);
    tree.forEach((p, i) => {g[p] |= 2 << i; g[i+1] |= 1 << p;});
    return shape(g, 6);
  });
  assert.deepEqual(types.sort(), catalogue(6));
}

function subdivisionTest(bank) {
  const lookup = Array.from({length:64}, () => new Set());
  for (const {core, low} of bank) lookup[core].add(String.fromCharCode(...low));
  return function supports(g, tree) {
    const target = lookup[inner(g, 4)];
    if (!target.size) return false;
    // Center 4 becomes a low in the suffix. Keep only bits 0..3 at the end.
    const low = g.slice(4), images = [];
    low[0] &= 15;
    function choose(used, left) {
      const idx = images.length;
      if (idx === 6) {
        const sorted = low.map(x => x & 15).filter(Boolean).sort((a,b) => a-b);
        return target.has(String.fromCharCode(...sorted));
      }
      const parent = images[tree[idx-1]];
      for (let p = g[parent] & left; p; p &= p - 1) {
        const bit = p & -p;
        low[parent-4] ^= bit;
        for (let q = g[first(p)] & ~(31 | used); q; q &= q - 1) {
          const v = first(q);
          // Consecutive equal masks are interchangeable. Take the first unused.
          if (v > 5 && g[v] === g[v-1] && !((used >> (v-1)) & 1)) continue;
          images.push(v);
          low[v-4] ^= bit;
          if (choose(used | (1 << v), left ^ bit)) return true;
          low[v-4] ^= bit;
          images.pop();
        }
        low[parent-4] ^= bit;
      }
      return false;
    }
    const degree = tree.filter(x => x === 0).length;
    for (let u = 5; u < g.length; ++u) {
      if (u > 5 && g[u] === g[u-1]) continue;
      if (pop(g[u]) < degree) continue;
      images.push(u);
      if (choose(1 << u, 31)) return true;
      images.pop();
    }
    return false;
  };
}

// Reverse search. Embed every possible online nine-host as a subgraph.
// The ten edges left in g form the first move if they are a tree.
function classify(g, bank) {
  const mask = (1 << g.length)-1;
  const hits = new Map(), centers = [];
  function flip(a, b) {
    g[a] ^= 1 << b;
    g[b] ^= 1 << a;
  }
  function roots(used) {
    if (centers.length < 4) {
      for (let p = mask ^ used; p; p &= p - 1) {
        const v = first(p);
        if (pop(g[v] & ~used) < 8 - 2*centers.length) continue;
        centers.push(v);
        roots(used | (1 << v));
        centers.pop();
      }
      return;
    }
    for (const {key, edges, sequence} of bank) {
      if (sequence.length + 4 > g.length) continue;
      if (edges.some(([i,j]) => !(g[centers[i]] & (1 << centers[j])))) continue;
      for (const [i,j] of edges) flip(centers[i], centers[j]);
      const image = centers.slice();
      function place(idx, taken, last) {
        if (idx === sequence.length) {
          const code = shape(g, 11);
          if (code && !hits.has(code)) hits.set(code, [key, image.slice()]);
          return;
        }
        const [m, slot] = sequence[idx];
        let choices = mask ^ taken;
        if (idx && sequence[idx-1][0] === m) choices &= ~((2 << last)-1);
        for (let q = m; q; q &= q - 1) choices &= g[centers[first(q)]];
        for (let x = choices; x; x &= x - 1) {
          const v = first(x);
          image[slot] = v;
          for (let q = m; q; q &= q - 1) flip(v, centers[first(q)]);
          place(idx+1, taken | (1 << v), v);
          for (let q = m; q; q &= q - 1) flip(v, centers[first(q)]);
        }
      }
      place(0, used, -1);
      for (const [i,j] of edges) flip(centers[i], centers[j]);
    }
  }
  roots(0);
  return hits;
}

function examples(bank, keys, types) {
  const h = Array.from({length:11}, (_,v) => ((1 << (11-v))-1) & ~(1 << v));
  const hits = classify(h.slice(), bank);
  assert.deepEqual(types.filter(t => !hits.has(t)), ['((((()()()))())((())))']);
  assert.equal(hits.size, 234);
  const changes = [];
  for (let i = 0; i <= 4; ++i) for (let j = 5; j <= 10-i; ++j) {
    const g = [...h, 0];
    g[i] ^= (1 << j) | (1 << 11);
    g[j] ^= 1 << i;
    g[11] = 1 << i;
    const ok = keys.has(key11(g));
    assert.equal(ok, j <= 6 || (j === 7 && i < 2));
    if (ok) changes.push(key11(g));
  }
  assert.equal(changes.length, 12);
  assert.equal(new Set(changes).size, 7);
}

function keys11() {
  return fs.readFileSync(path.join(__dirname, 'keys11.txt'), 'utf8').trim().split(/\s+/);
}

function run(mode) {
  assert([undefined, '--proof', '--list'].includes(mode));
  const types = catalogue(11), bank = keys9().map(decode9);
  assert.equal(types.length, 235);
  checkSix();
  const passes = Array(7).fill(0), sizes = {}, wins = [];
  const supports = subdivisionTest(bank);
  expand(bank, g => {
    ++passes[0];
    for (let i = 0; i < six.length; ++i) {
      if (!supports(g, six[i])) return;
      ++passes[i+1];
    }
    // Use canonical label order for the proof.
    const k = key11(g);
    const host = decode11(k);
    const hits = classify(host, bank);
    assert.equal(key11(host), k);
    if (hits.size !== 235) return;
    assert(types.every(t => hits.has(t)));
    if (mode === '--proof') console.log(JSON.stringify([k, types.map(t => hits.get(t))]));
    wins.push(k);
    sizes[host.length] = (sizes[host.length] || 0) + 1;
  });
  assert.deepEqual(passes, [100452,7249,3003,3002,2759,2748,2746]);
  assert.deepEqual(sizes, {12:93,13:231,14:156,15:8});
  assert(wins.every(k => k.startsWith('3ff')));
  assert.equal(new Set(wins).size, 488);
  wins.sort();
  examples(bank, new Set(wins), types);
  if (mode === '--list') return console.log(wins.join('\n'));
  assert.deepEqual(wins, keys11());
  if (mode !== '--proof') {
    console.log('star then subdivision filters', passes);
    console.log('online by support size', sizes);
    console.log('PASS 488 online types, H11 234/235, 12 successful edge moves');
  }
}

function decode11(k) {
  const core = parseInt(k.slice(0,3), 16);
  const g = [0,0,0,0,0];
  let bit = 1;
  for (let i = 0; i < 5; i++) for (let j = i+1; j < 5; j++) {
    if (core & bit) {
      g[i] |= 1 << j;
      g[j] |= 1 << i;
    }
    bit *= 2;
  }
  for (let m = 1; m <= 31; m++) for (let t = parseInt(k[m+2],16); t; --t) {
    for (let p = m; p; p &= p - 1) g[first(p)] |= 1 << g.length;
    g.push(m);
  }
  return g;
}

if (require.main === module) run(process.argv[2]);
module.exports = {keys11, key11, decode11};
