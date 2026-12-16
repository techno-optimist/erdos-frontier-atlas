// Direct graph search for the four alternatives and their two-sided versions.
// This program uses masks of at most 19 bits. Every graph is on the same
// 19 labels, including any isolated labels.
'use strict';
const assert = require('node:assert/strict');

const N = 19;
const bit = i => 1 << i;
const index = b => 31 - Math.clz32(b);
const first = b => b & -b;

function weight(b) {
  let n = 0;
  for (; b; b &= b-1) ++n;
  return n;
}

// The letters of a signature are hexadecimal row masks, in numerical order.
function standard(k) {
  return Array.from({length: k+1}, (_, i) => bit(i)-1);
}

function signature(rows) {
  return rows.slice().sort((x, y) => x-y).map(v => v.toString(16)).join('');
}

function masks(word) {
  const k = word.length-1;
  const r = [...word].map(c => parseInt(c, 16));
  if (signature(r) !== word || r.some(v => !(v < bit(k)))) throw Error('bad signature');
  for (let j = 0; j < k; ++j) {
    if (r.filter(m => m & bit(j)).length !== k-j) throw Error('bad column total');
  }
  return r;
}

// Components on the column vertices. A row of a forest joins only
// previously disjoint components.
function forest(rows) {
  const comp = Array.from({length: rows.length-1}, (_, j) => bit(j));
  for (const m of rows) {
    let block = 0;
    for (let v = m; v; v &= v-1) {
      const c = comp[index(first(v))];
      if (c & block) return false;
      block |= c;
    }
    for (let v = block; v; v &= v-1) comp[index(first(v))] = block;
  }
  return true;
}

function permutations(n) {
  const out = [];
  function rec(seq, left) {
    if (!left) out.push(seq);
    for (let v = left; v; v &= v-1) {
      const b = first(v);
      rec([...seq, index(b)], left ^ b);
    }
  }
  rec([], bit(n)-1);
  return out;
}

// All assignments of a submask at each row, with an optional requirement
// to touch every row except the spare one.
function split(rows, spanning, visit) {
  const chosen = [];
  function rec(i) {
    if (i === rows.length) {
      visit(chosen, rows.map((v, j) => v ^ chosen[j]));
      return;
    }
    for (let m = rows[i]; ; m = (m-1) & rows[i]) {
      if (m || !spanning || i === 0) {
        chosen[i] = m;
        rec(i+1);
      }
      if (m === 0) break;
    }
  }
  rec(0);
}

function optionSets(k, useSecond) {
  const perms = permutations(k+1);
  const plain = standard(k);
  const found = new Map();
  let topPatterns = 0;
  function collect(a, b, c) {
    const results = new Set();
    const last = c.some(Boolean) ? perms : [perms[0]];
    for (const p of perms) {
      if (a.some((v, i) => v & b[p[i]])) continue;
      const ab = a.map((v, i) => v | b[p[i]]);
      for (const q of last) {
        if (ab.some((v, i) => v & c[q[i]])) continue;
        const h = ab.map((v, i) => v | c[q[i]]);
        results.add(signature(h));
      }
    }
    assert.ok(results.has(signature(plain)));
    found.set([...results].sort().join(','), results);
  }
  split(plain, true, (a, r) => {
    if (!forest(a)) return;
    ++topPatterns;
    // Keeping the smaller requests together always gives valid options.
    // If their union contains a cycle it cannot all come from one tree.
    if (!useSecond || forest(r)) {
      collect(a, r, r.map(() => 0));
      return;
    }
    split(r, false, (b, c) => {
      if (b.filter(Boolean).length >= k-2 && forest(b)) collect(a, b, c);
    });
  });
  const all = [...found.values()];
  const minimal = all.filter(u =>
    !all.some(v => v.size < u.size && [...v].every(x => u.has(x))));
  assert.ok(all.every(u => minimal.some(v => [...v].every(x => u.has(x)))));
  const words = [...new Set(minimal.flatMap(s => [...s]))].sort();
  const sets = minimal.map(s => [...s].map(x => words.indexOf(x)));
  assert.equal(words[0], signature(plain));
  console.log('Width', k, 'top patterns', topPatterns, 'option sets', all.length,
              'minimal', sets.length, 'host signatures', words.length);
  return {sets, words};
}

// even=true builds K_19 minus the given EVEN host. Otherwise build the
// ODD lower host. Its labels 17 and 18 start out as the two spare labels.
// The row at 17 may become active. The row at 18 stays isolated.
function host(word, even) {
  const k = word.length-1;
  const r = masks(word);
  const g = Array(N).fill(0);
  for (let i = 0; i < N; ++i) {
    for (let j = i+1; j < N; ++j) {
      let present;
      if (even) {
        present = i <= k && j >= N-k ? !(r[i] & bit(N-1-j)) : i+j < N;
      } else {
        const row = N-2-j;
        present = i < k && row >= 0 && row <= k ? r[row] & bit(i) : i+j < N-2;
      }
      if (present) {
        g[i] |= bit(j);
        g[j] |= bit(i);
      }
    }
  }
  assert.equal(g.reduce((sum, v) => sum + weight(v), 0), even ? 180 : 144);
  return g;
}

// The edge count is already N-1. Reachability therefore certifies a tree.
// Encode by its center(s), taking the smaller word if there are two.
function identify(g) {
  let reached = 1, queue = 1;
  while (queue) {
    const b = first(queue);
    const fresh = g[index(b)] & ~reached;
    queue = (queue ^ b) | fresh;
    reached |= fresh;
  }
  if (reached !== bit(N)-1) return null;
  function rooted(v, parent) {
    const s = [];
    for (let m = g[index(v)] & ~parent; m; m &= m-1) s.push(rooted(first(m), v));
    return '(' + s.sort().join('') + ')';
  }
  let center = reached;
  while (weight(center) > 2) {
    let keep = 0;
    for (let q = center; q; q &= q-1) {
      const v = first(q), neighbors = g[index(v)] & center;
      if (neighbors & (neighbors-1)) keep |= v;
    }
    center = keep;
  }
  const a = rooted(first(center), 0);
  if (!(center & (center-1))) return a;
  const b = rooted(bit(index(center)), 0);
  return a < b ? a : b;
}

function placements(even, odd) {
  const g = host(even, true);
  const d = host(odd, false);
  const order = d.map((_, i) => i).filter(i => d[i])
    .sort((a,b) => weight(d[b])-weight(d[a]) || d[a]-d[b]);
  const options = order.map(v => {
    let allowed = 0;
    for (let i = 0; i < N; ++i) if (weight(g[i]) > weight(d[v])) allowed |= bit(i);
    return allowed;
  });
  const twins = order.map((v, i) => {
    if (!i) return false;
    const u = order[i-1];
    return !((d[u] ^ d[v]) & ~(bit(u) | bit(v)));
  });
  const image = [], rest = g.slice();
  const trees = new Set();
  function visit(i, used) {
    if (i === order.length) {
      const code = identify(rest);
      if (code) trees.add(code);
      return;
    }
    let choices = options[i] & ~used, neighbors = 0;
    // Transposing these two lower vertices is an automorphism.
    if (twins[i]) choices &= ~((2 << image[i-1])-1);
    for (let j = 0; j < i; ++j) {
      if (d[order[i]] & bit(order[j])) {
        choices &= g[image[j]];
        neighbors |= bit(image[j]);
      }
    }
    for (let m = choices; m; m &= m-1) {
      const b = first(m), v = index(b);
      image[i] = v;
      // Every required edge to an earlier vertex exists and has not yet
      // been removed. The reverse operation restores the graph exactly.
      rest[v] ^= neighbors;
      for (let w = neighbors; w; w &= w-1) rest[index(first(w))] ^= b;
      visit(i+1, used | b);
      rest[v] ^= neighbors;
      for (let w = neighbors; w; w &= w-1) rest[index(first(w))] ^= b;
    }
  }
  visit(0, 0);
  assert.deepEqual(rest, g);
  return trees;
}

// Each pair of lower requests may offer a different menu of hosts. Take
// unions within one such menu pair and intersect across all menu pairs.
// Once a spanning shape is eliminated it cannot reappear. Only cache
// shapes that still matter, and stop each union as soon as it suffices.
function intersect(words, evenOptions, oddOptions, ordinary) {
  const width = words.length;
  const pairs = evenOptions.flatMap(a => oddOptions.map(b =>
    a.flatMap(i => b.map(j => i*width+j))));
  pairs.sort((a,b) => a.length-b.length);
  const cache = new Map([[0, new Set()]]);
  let live = null;
  function compute(id) {
    if (!cache.has(id)) {
      const trees = placements(words[Math.floor(id/width)], words[id%width]);
      if (live === null) {
        for (const key of ordinary) trees.delete(key);
        cache.set(id, trees);
      } else {
        cache.set(id, new Set([...live].filter(key => trees.has(key))));
      }
    }
    return cache.get(id);
  }
  for (const ids of pairs) {
    if (live === null) {
      const initial = new Set();
      for (const id of ids) for (const key of compute(id)) initial.add(key);
      live = initial;
      continue;
    }
    let missing = [...live];
    for (const id of ids) {
      if (cache.has(id)) missing = missing.filter(key => !cache.get(id).has(key));
    }
    for (const id of ids) {
      if (missing.length === 0) break;
      if (!cache.has(id)) {
        const hit = compute(id);
        missing = missing.filter(key => !hit.has(key));
      }
    }
    for (const key of missing) live.delete(key);
  }
  return [...live].sort();
}

function compare(values, expected) {
  assert.equal(values.size, expected.size);
  for (const key of values) if (!expected.has(key)) throw Error('tree inventories differ');
}

function run() {
  const flags = process.argv.slice(2);
  assert.ok(flags.every(x => ['--wide', '--list', '--detail'].includes(x)),
            'usage: node windows.js [--wide] [--list] [--detail]');
  assert.throws(() => host('0136', true), /column total/);
  assert.ok(!forest([0,1,3,3]));
  assert.ok(forest([0,1,3,4]));
  assert.equal(identify(Array(N).fill(0)), null);

  // Cross-check every code obtained from compositions and single moves
  // against direct lower-host injections in the corresponding graphs.
  const reference = require('./escape.js').catalogue();
  const plain = '0137';
  const ordinary = placements(plain, plain);
  compare(ordinary, reference.strict);
  for (const [i, word] of ['1127', '1136', '1235', '1334'].entries()) {
    const found = placements(word, plain);
    for (const code of ordinary) found.delete(code);
    compare(found, reference.alternatives[i]);
  }
  console.log('PASS direct search agrees on the ordinary and four extra lists');

  const {sets, words} = optionSets(3, false);
  const side = intersect(words, sets, [[0]], ordinary);
  assert.deepEqual(side, reference.extra);
  const other = intersect(words, [[0]], sets, ordinary);
  const both = intersect(words, sets, sets, ordinary);
  assert.deepEqual([side.length, other.length, both.length], [17, 76, 104]);
  console.log('PASS width 3 extra shapes, even', side.length, 'odd', other.length, 'both', both.length);

  let output = both;
  if (flags.includes('--wide')) {
    const w = optionSets(4, true);
    if (flags.includes('--detail')) {
      const e = intersect(w.words, w.sets, [[0]], ordinary);
      const o = intersect(w.words, [[0]], w.sets, ordinary);
      assert.deepEqual([e.length, o.length], [75, 162]);
      console.log('PASS width 4 extra shapes, even', e.length, 'odd', o.length);
    }
    output = intersect(w.words, w.sets, w.sets, ordinary);
    assert.equal(output.length, 379);
    const covered = new Set(output);
    assert.ok(both.every(key => covered.has(key)));
    console.log('PASS width 4 extra shapes, both', output.length);
  }
  if (flags.includes('--list')) for (const key of output) console.log(key);
}

if (require.main === module) run();
module.exports = {optionSets, placements, intersect};
