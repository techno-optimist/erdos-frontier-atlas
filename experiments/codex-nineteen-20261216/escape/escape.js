// Four single-edge moves between parity hosts. No nonstandard packages or files.
'use strict';
const assert = require('node:assert/strict');

function join(g, x, y) {
  if (x === y || g[x].includes(y)) throw Error('duplicate edge or loop');
  g[x].push(y);
  g[y].push(x);
}

// Return a free-tree code or null. Internal graphs are simple and symmetric
// by construction. Each vertex contributes exactly one pair of parentheses.
function treeCode(g) {
  const n = g.length;
  if (g.reduce((s, row) => s + row.length, 0) !== 2 * (n-1)) return null;
  const degree = g.map(row => row.length);
  let layer = [];
  for (let i = 0; i < n; ++i) if (degree[i] === 1) layer.push(i);
  let left = n;
  while (left > 2) {
    if (layer.length === 0) return null;
    const next = [];
    left -= layer.length;
    for (const x of layer) {
      degree[x] = 0;
      for (const y of g[x]) if (--degree[y] === 1) next.push(y);
    }
    layer = next;
  }
  if (left !== layer.length) return null;
  function branch(x, parent) {
    const words = [];
    for (const y of g[x]) if (y !== parent) words.push(branch(y, x));
    return '(' + words.sort().join('') + ')';
  }
  return layer.map(v => branch(v, -1)).sort()[0];
}

// Each composition of n-2 gives a shifted copy of H_(n-2). For the proof
// of completeness of the composition list see the linked weighted-core note.
function strictTree(parts) {
  const w = parts.reduce((a, b) => a + b, 0);
  const n = w+2;
  const image = Array.from({length: n}, (_, i) => i);
  let s = 0, i = 0;
  for (const part of parts) {
    if (!Number.isInteger(part) || part < 1) throw Error('bad composition');
    s += part;
    const j = s + Number(2*s > w);
    image[i] = j;
    i = j;
  }
  // Labels 1,...,n-2 induce the smaller host after shifting down by one.
  // The two copies of label n-1 are isolated.
  const sorted = image.slice().sort((a, b) => a-b);
  for (let x = 0; x < n; ++x) {
    if (image[x] < x || sorted[x] !== Math.min(x+1, n-1)) throw Error('bad injection');
  }
  const g = Array.from({length: n}, () => []);
  for (let x = 0; 2*x+1 < n; ++x) {
    for (let y = x+1; x+y < n; ++y) {
      if (image[x]+image[y] >= n) join(g, x, y);
    }
  }
  return g;
}

function moves(n) {
  return [[2, n-2], [3, n-1], [3, n-2], [3, n-3]];
}

// The lower odd host is unchanged. The new spanning tree must use yz in
// place of 0z. The code check rejects a disconnected difference.
function shift(g, y, z) {
  if (!g[0].includes(z)) return null;
  if (y+z < g.length || y === z) throw Error('move outside the even host');
  const h = g.map(row => row.slice());
  h[0].splice(h[0].indexOf(z), 1);
  h[z].splice(h[z].indexOf(0), 1);
  join(h, y, z);
  return treeCode(h);
}

function catalogue() {
  const parts = [];
  const strict = new Set();
  const alternatives = moves(19).map(() => new Map());
  function visit(remaining) {
    if (remaining > 0) {
      for (let x = 1; x <= remaining; ++x) {
        parts.push(x);
        visit(remaining-x);
        parts.pop();
      }
      return;
    }
    const g = strictTree(parts);
    const code = treeCode(g);
    if (!code) throw Error('bad strict tree');
    strict.add(code);
    for (const [i, [y, z]] of moves(19).entries()) {
      const target = shift(g, y, z);
      if (target && !alternatives[i].has(target)) {
        alternatives[i].set(target, parts.slice());
      }
    }
  }
  visit(17);
  for (const code of strict) {
    for (const choices of alternatives) choices.delete(code);
  }
  const extra = [...alternatives[0].keys()]
    .filter(key => alternatives.every(m => m.has(key))).sort();
  return {strict, alternatives, extra};
}

// The columns are the high vertices n-1, n-2, n-3 in that order.
// Name the spanning donor 0. All other names are in first-occurrence order.
// We can enumerate all set partitions here, retaining even those that
// ignore constraints on the smaller donors.
function offered(rows) {
  const isolated = (i, j) => rows[i].filter(c => c === rows[i][j]).length === 1;
  return [isolated(1, 1), isolated(2, 0), isolated(2, 1), isolated(2, 2)];
}

function testChoice() {
  let cases = 0;
  const colors = [0];
  function visit(used) {
    if (colors.length < 6) {
      for (let i = 0; i <= used; ++i) {
        colors.push(i);
        visit(Math.max(used, i+1));
        colors.pop();
      }
      return;
    }
    const rows = [colors.slice(0, 1), colors.slice(1, 3), colors.slice(3)];
    if (!rows.every(row => row.includes(0))) return;
    // Only the two longest rows can meet on a cycle of the spanning tree.
    if (rows[1].every(c => c === 0) && rows[2][0] === 0 && rows[2][1] === 0) return;
    assert.ok(offered(rows).some(Boolean));
    ++cases;
  }
  visit(1);
  // Dropping the forest constraint would invalidate the choice rule.
  assert.ok(!offered([[0], [0,0], [0,0,0]]).some(Boolean));
  return cases;
}

// Generate the desired tree independently from its weighted arms, filling
// in leaves to give each core vertex degree weight+1.
function target(k, t, rest) {
  const g = [[]], weight = [k+2];
  for (const arm of [[1,1,1], [t,1], [1], ...rest.map(a => [a])]) {
    let v = 0;
    for (const w of arm) {
      const u = g.length;
      g.push([]);
      weight.push(w);
      join(g, v, u);
      v = u;
    }
  }
  for (let i = 0; i < weight.length; ++i) {
    while (g[i].length <= weight[i]) {
      g.push([]);
      join(g, i, g.length-1);
    }
    assert.equal(g[i].length, weight[i]+1);
  }
  assert.equal(g.length, 2*k+9);
  return treeCode(g);
}

function family(extra) {
  let total = 0;
  for (let k = 1; k <= 19; ++k) {
    const seen = new Set();
    for (let t = 1; t <= k; ++t) {
      const r = [];
      function check(left, min) {
        if (left) {
          for (let a = min; a <= left; ++a) {
            r.push(a);
            check(left-a, a);
            r.pop();
          }
          return;
        }
        const want = target(k, t, r);
        assert.ok(want && !seen.has(want));
        seen.add(want);
        if (k === 5) assert.ok(extra.includes(want));
        const first = strictTree([k+3, 1, t, ...r, 1, 1, 1]);
        const second = strictTree([1, 1, k+2, ...r, 1, t, 1, 1]);
        assert.ok(treeCode(first) && treeCode(second));
        for (const [y, z] of moves(2*k+9)) {
          assert.equal(shift(z === 2*k+8 ? second : first, y, z), want);
        }
        ++total;
      }
      check(k-t, 1);
    }
    if (k === 5) assert.equal(seen.size, 12);
  }
  return total;
}

if (require.main === module) {
  const flags = process.argv.slice(2);
  assert.ok(flags.every(f => f === '--list'), 'usage: node escape.js [--list]');
  const cases = testChoice();
  const {strict, alternatives, extra} = catalogue();
  const counts = alternatives.map(a => a.size);
  assert.equal(strict.size, 38329);
  assert.deepEqual(counts, [6149, 10252, 11090, 5201]);
  assert.equal(extra.length, 17);
  const tests = family(extra);
  assert.equal(tests, 6179);
  // Controls for a corrupted composition and for disconnected differences.
  assert.throws(() => strictTree([1, 0, 4]), /bad composition/);
  assert.equal(treeCode([[1,2], [0,2], [0,1], []]), null);
  if (flags.includes('--list')) {
    for (const code of extra) {
      console.log(code, JSON.stringify(alternatives.map(m => m.get(code))));
    }
  }
  console.log('PASS', cases, 'row patterns and negative controls');
  console.log('PASS', strict.size, 'strict shapes, alternative counts', counts.join(', '));
  console.log('PASS', extra.length, 'extra shapes in all four lists');
  console.log('PASS', tests, 'family members,', tests*4, 'placements through n=47');
}
module.exports = {catalogue};
