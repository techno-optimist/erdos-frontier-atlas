'use strict';
// Second enumeration of the descending online games of orders 9, 11 and 13.
// The only inputs before the final comparisons are the 15 seven-host keys
// and the list of 20 opening trees used as early tests at order 13.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const read = name => fs.readFileSync(path.join(__dirname, name), 'utf8');
const first = x => 31 - Math.clz32(x & -x);

function count(x) {
  let n = 0;
  for (; x; x &= x-1) n++;
  return n;
}

// A tree is rooted in turn at each vertex of largest degree. Use descending
// numeric child words, then take the largest resulting root word. Each word
// begins with bit 1 and ends with bit 0. At most 26 bits are needed here.
function treeCode(g, n, order) {
  let live = 0, roots = 0, maximum = 0, sum = 0;
  for (let v = 0; v < n; ++v) if (g[v]) {
    live |= 1 << v;
    const d = count(g[v]);
    sum += d;
    if (d > maximum) {
      maximum = d;
      roots = 0;
    }
    if (d === maximum) roots |= 1 << v;
  }
  if (count(live) !== order || sum !== 2*(order-1)) return 0;
  let reached = live & -live, todo = reached;
  while (todo) {
    const add = g[first(todo)] & ~reached;
    reached |= add;
    todo = (todo & (todo-1)) | add;
  }
  if (reached !== live) return 0;
  function root(v, parent) {
    const children = [];
    for (let p = g[v] & ~parent; p; p &= p-1)
      children.push(root(first(p), 1 << v));
    children.sort((a,b) => b-a);
    let w = 1;
    for (const child of children) w = (w << (32-Math.clz32(child))) | child;
    return 2*w;
  }
  let best = 0;
  for (let p = roots; p; p &= p-1) best = Math.max(best, root(first(p), 0));
  return best;
}

function catalogue(order) {
  let current = new Map([[0, [2, 1]]]);
  for (let v = 2; v < order; ++v) {
    const next = new Map();
    for (const prev of current.values()) for (let i = 0; i < v; ++i) {
      const g = prev.concat(1 << i);
      g[i] |= 1 << v;
      const code = treeCode(g, v+1, v+1);
      assert(code);
      next.set(code, g);
    }
    current = next;
  }
  return new Set(current.keys());
}

// Parse only data literals. No other solver is imported or executed.
function startKeys() {
  const data = process.argv[2] ? fs.readFileSync(process.argv[2], 'utf8') : read('tail7.py');
  const match = data.match(/^ONLINE\s*=\s*frozenset\(\{([\d,\s]+)\}\)/m);
  assert(match, 'expected ONLINE in tail7.py');
  const keys = new Set(match[1].match(/\d+/g));
  assert.equal(keys.size, 15);
  return keys;
}

function earlyTests(types) {
  const match = read('tail13.c').match(/\btests\[\]\s*=\s*\{([^}]+)\}/);
  assert(match, 'expected tests in tail13.c');
  const result = [];
  for (const [,word] of match[1].matchAll(/"([()]+)"/g)) {
    const g = Array(13).fill(0), stack = [];
    let i = 0;
    for (const token of word) {
      if (token === '(') {
        assert(i < 13 && (!i || stack.length));
        if (stack.length) {
          const p = stack[stack.length-1];
          g[p] |= 1 << i;
          g[i] |= 1 << p;
        }
        stack.push(i++);
      } else {
        assert(stack.length);
        stack.pop();
      }
    }
    assert(i === 13 && !stack.length);
    const code = treeCode(g, 13, 13);
    assert(types.has(code));
    const freq = new Int32Array(13);
    for (const row of g) freq[count(row)]++;
    result.push({code, freq});
  }
  assert.equal(result.length, 20);
  assert.equal(new Set(result.map(t => t.code)).size, 20);
  return result;
}

// A suffix has p ordered centres. Each low vertex is represented by
// the bit mask of its centre neighbours. The table formats differ by order.
function encode(inner, low) {
  const p = inner.length;
  let flags = 0, bit = 1;
  for (let i = 0; i < p; ++i) for (let j = i+1; j < p; ++j) {
    if (inner[i] & (1 << j)) flags |= bit;
    bit *= 2;
  }
  if (p <= 4) {
    let key = BigInt(flags);
    for (const m of low) key += 1n << BigInt(p === 3 ? 3*m : 6+4*(m-1));
    return key.toString();
  }
  const frequencies = Array((1 << p)-1).fill(0);
  for (const m of low) frequencies[m-1]++;
  return flags.toString(16).padStart(p-2, '0') + frequencies.map(x => x.toString(16)).join('');
}

function decode(key, p) {
  const value = p <= 4 ? BigInt(key) : BigInt('0x'+key.slice(0, p-2));
  const inner = Array(p).fill(0), low = [];
  let bit = 1n;
  for (let i = 0; i < p; ++i) for (let j = i+1; j < p; ++j) {
    if (value & bit) {
      inner[i] |= 1 << j;
      inner[j] |= 1 << i;
    }
    bit <<= 1n;
  }
  for (let m = 1; m < 1 << p; ++m) {
    let n;
    if (p === 3) n = Number((value >> BigInt(3*m)) & 7n);
    if (p === 4) n = Number((value >> BigInt(6+4*(m-1))) & 15n);
    if (p >= 5) n = parseInt(key[p-3+m], 16);
    assert(Number.isInteger(n));
    for (let i = 0; i < n; ++i) low.push(m);
  }
  assert.equal(encode(inner, low), key);
  assert.equal(low[low.length-1], (1 << p)-1, 'common low');
  const degrees = inner.map((neighbors,i) => {
    const outside = low.filter(m => m & (1 << i)).length;
    assert.equal(outside + count(neighbors >> (i+1)), 2*(p-i));
    return outside + count(neighbors);
  });
  return {inner, low, degrees};
}

// Share the initial segments of the low lists for each centre graph.
// At each node, an outgoing triple gives a mask, its size and a child.
// A terminal node can itself have children.
function makeTries(bank) {
  const groups = new Map();
  for (const {inner, low, degrees} of bank) {
    const name = inner.join(',');
    if (!groups.has(name)) groups.set(name, {inner, degrees, nodes: [[]]});
    const group = groups.get(name);
    assert.deepEqual(degrees, group.degrees);
    let node = group.nodes[0];
    for (const m of low.slice().sort((a,b) => count(b)-count(a) || a-b)) {
      if (!node[m]) {
        node[m] = group.nodes.length;
        group.nodes.push([]);
      }
      node = group.nodes[node[m]];
    }
    assert(!node[0]);
    node[0] = true;
  }
  for (const group of groups.values()) {
    group.trie = group.nodes.map(node => {
      const edges = [];
      for (let m = 1; m < node.length; ++m)
        if (node[m]) edges.push(m, count(m), node[m]);
      return {end: Boolean(node[0]), edges};
    });
  }
  return [...groups.values()];
}

function run(p, keys, expected, expectedTests, filename) {
  const r = p+1, order = 2*r+1;
  const types = catalogue(order);
  assert.equal(types.size, expected.types);
  const tests = p === 5 ? earlyTests(types) : [];
  const bank = [...keys].map(k => decode(k,p));
  const groups = makeTries(bank);
  if (p === 5) assert(bank.every(h => h.inner.every(m => count(m) === 4)));
  const winners = new Set(), totals = Array(tests.length).fill(0);
  const g = new Int32Array(30), original = new Int32Array(30), degree = new Int32Array(30);
  const image = new Int32Array(p), eligible = new Int32Array(1 << p);
  const remove = new Int32Array(1 << p), left = new Int32Array(order);
  let n, full, group, target, seen;
  let stars = 0, common = 0, candidates = 0;

  // For a specified opening, left[d] is the remaining budget of vertices
  // of degree d in the complement. Images already assigned have been
  // charged their host degree minus their full suffix degree.
  function unusedFit(free) {
    let rest = free, ok = true;
    while (rest) {
      const d = degree[first(rest)];
      rest &= rest-1;
      if (--left[d] < 0) {
        ok = false;
        break;
      }
    }
    for (let q = free ^ rest; q; q &= q-1) ++left[degree[first(q)]];
    return ok;
  }

  function lows(index, free, prevMask, earliest) {
    const node = group.trie[index];
    if (node.end && (!target || unusedFit(free))) {
      const w = treeCode(g, n, order);
      if (target && w === target) return true;
      if (!target && w) {
        assert(types.has(w));
        seen.add(w);
        if (seen.size === types.size) return true;
      }
    }
    const choices = node.edges;
    for (let i = 0; i < choices.length; i += 3) {
      const m = choices[i], loss = choices[i+1];
      let vertices = free & eligible[m];
      // Only equal masks in the suffix have ordered images. No pruning
      // by twins of the host graph is used when embedding the suffix.
      if (prevMask === m) vertices &= -(1 << earliest);
      for (let q = vertices; q; q &= q-1) {
        const v = first(q), bit = 1 << v, d = degree[v]-loss;
        if (target && !left[d]) continue;
        if (target) --left[d];
        g[v] ^= remove[m];
        for (let z = m; z; z &= z-1) g[image[first(z)]] ^= bit;
        const done = lows(choices[i+2], free-bit, m, v+1);
        for (let z = m; z; z &= z-1) g[image[first(z)]] ^= bit;
        g[v] ^= remove[m];
        if (target) ++left[d];
        if (done) return true;
      }
    }
    return false;
  }

  function centres(index, used) {
    if (index === p) {
      eligible[0] = full ^ used;
      for (let m = 1; m < 1 << p; ++m) {
        const v = image[first(m)], rest = m & (m-1);
        eligible[m] = eligible[rest] & g[v];
        remove[m] = remove[rest] | (1 << v);
      }
      for (let j = 0; j < p; ++j) g[image[j]] ^= remove[group.inner[j]];
      const done = lows(0, full ^ used, 0, 0);
      for (let j = 0; j < p; ++j) g[image[j]] ^= remove[group.inner[j]];
      return done;
    }
    let vertices = full ^ used;
    const earlier = group.inner[index] & ((1 << index)-1);
    for (let z = earlier; z; z &= z-1) vertices &= g[image[first(z)]];
    for (let q = vertices; q; q &= q-1) {
      const v = first(q), d = degree[v]-group.degrees[index];
      if (d < 0 || (target && !left[d])) continue;
      image[index] = v;
      if (target) --left[d];
      const done = centres(index+1, used | (1 << v));
      if (target) ++left[d];
      if (done) return true;
    }
    return false;
  }

  function search(request) {
    target = request ? request.code : 0;
    if (request) {
      left.set(request.freq);
      left[0] = n-order;
    } else seen = new Set();
    for (group of groups) {
      const success = centres(0,0);
      for (let j = 0; j < n; ++j) assert.equal(g[j], original[j]);
      if (success) return true;
    }
    return false;
  }

  // Keep the new star centre last among the r centres during search,
  // and move it to the front only when emitting a key.
  function examine(old, pattern, arm, privateLeaves) {
    const low = old.low.map((m,i) => m + (((pattern >> i) & 1) << p));
    for (let j = 0; j < privateLeaves; ++j) low.push(1 << p);
    n = r+low.length;
    assert(n >= order && n < 30);
    full = (1 << n)-1;
    for (let i = 0; i < p; ++i) g[i] = old.inner[i] + (((arm >> i) & 1) << p);
    g[p] = arm;
    for (let v = r; v < n; ++v) {
      g[v] = low[v-r];
      for (let x = g[v]; x; x &= x-1) g[first(x)] |= 1 << v;
    }
    for (let v = 0; v < n; ++v) degree[v] = count(g[v]);
    original.set(g);
    for (let i = 0; i < tests.length; ++i) {
      if (!search(tests[i])) return;
      ++totals[i];
    }
    if (!search(null)) return;
    const shift = m => 2*(m & ((1 << p)-1)) + ((m >> p) & 1);
    const inner = [shift(g[p]), ...old.inner.map((_,i) => shift(g[i]))];
    const name = encode(inner, low.map(shift));
    assert(!winners.has(name), 'duplicate extension');
    winners.add(name);
  }

  for (const old of bank) {
    // Enumerate all subsets of low neighbours of the new star centre.
    // In each block of identical masks, use zero bits then one bits.
    const width = old.low.length;
    assert(width > 0 && width < 30);
    for (let pattern = 0; pattern < 1 << width; ++pattern) {
      let duplicate = false;
      for (let i = 1; i < width; ++i)
        if (old.low[i] === old.low[i-1] && ((pattern >> (i-1)) & 3) === 1)
          duplicate = true;
      if (duplicate) continue;
      for (let arm = 0; arm < 1 << p; ++arm) {
        const privateLeaves = 2*r - count(arm) - count(pattern);
        if (privateLeaves < 0) continue;
        ++stars;
        // A fully subdivided star forces a common low. The all-ones
        // old mask is last. If any such low is chosen, the last is.
        if (!(pattern & (1 << (width-1)))) continue;
        ++common;
        // At order 13 the first five centres must be a clique, since
        // every winning 11-host has a clique and the subdivision
        // preserves all edges between these five centres.
        if (p === 5 && (arm & 15) !== 15) continue;
        ++candidates;
        examine(old, pattern, arm, privateLeaves);
      }
    }
  }

  const result = {stars, common, candidates, winners: winners.size};
  console.log('Order', order, result);
  if (tests.length) console.log('Early tests', totals.join(' '));
  assert.deepEqual(totals, expectedTests);
  assert.deepEqual([stars,candidates,winners.size], [expected.stars,expected.candidates,expected.winners]);
  const listed = read(filename).trim().split(/\s+/);
  assert.equal(listed.length, winners.size);
  assert.deepEqual(winners, new Set(listed));
  return winners;
}

const nine = run(3, startKeys(), {types:47, stars:3028, candidates:1644, winners:78}, [], 'keys.txt');
const eleven = run(4, nine, {types:235, stars:100452, candidates:51087, winners:488}, [], 'keys11.txt');
const thirteen = run(5, eleven, {types:1301, stars:3764419, candidates:116252, winners:44},
  [26436,8309,3160,2014,1593,1339,1268,1162,1152,1152,1136,1051,982,928,923,908,908,908,702,546],
  'keys13.txt');
console.log('PASS regenerated', nine.size, eleven.size, thirteen.size, 'online host keys');
