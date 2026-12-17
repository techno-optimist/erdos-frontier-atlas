'use strict';
// Direct first-tree placements and minimum test sets. See TESTS13.md.
const assert = require('node:assert/strict');
const {first, pop, catalogue} = require('./tail9.js');
const {keys11, decode11} = require('./tail11.js');
const {keys13} = require('./tail13.js');

// Each row is [only failed tree, low mask list] on a six-center clique.
// The order doubles as a convenient sequence of filters.
const witnesses = [
  [1270, [63,43,31,20,15,7,3,1]],
  [1284, [63,35,31,24,15,7,6,1,1]],
  [1248, [63,35,31,16,14,9,7,6,1,1]],
  [765, [63,35,31,21,14,11,6,1,1]],
  [1259, [63,33,31,21,15,10,6,3,1]],
  [793, [63,47,30,19,11,5,4,2,1,1]],
  [1241, [63,39,31,22,11,9,5,2,1]],
  [709, [63,43,31,22,13,6,3,1,1]],
  [883, [63,39,31,22,12,11,3,1,1]],
  [1252, [63,33,31,19,14,13,6,2,1,1]],
  [1258, [63,45,31,18,10,7,5,3,1]],
  [686, [63,53,31,14,11,6,3,1,1]],
  [1063, [63,42,31,18,15,7,5,1,1]],
  [1199, [63,42,31,20,15,7,3,1,1]],
  [1215, [63,39,31,22,11,8,7,1,1]],
  [691, [63,34,31,19,15,10,5,4,1,1]],
  [595, [63,37,31,22,11,8,7,2,1,1]],
  [715, [63,43,31,21,14,6,2,1,1,1]],
  [123, [63,34,31,17,15,10,7,4,1,1]],
  [126, [63,33,31,22,13,11,6,2,1,1]],
  [859, [63,42,31,17,14,7,5,3,1]],
  [721, [63,41,31,18,15,6,4,3,1,1]],
  [712, [63,43,31,18,15,6,5,1,1]],
  [1255, [63,47,26,21,14,7,3,1,1]],
  [882, [63,39,31,19,12,10,5,3,1]],
  [767, [63,47,21,19,14,10,5,3,1]],
  [884, [63,33,31,26,13,7,6,2,1,1]],
  [210, [63,37,31,19,15,8,6,3,1]],
  [785, [63,42,31,18,13,7,5,2,1,1]],
  [1216, [63,38,31,17,15,12,3,2,1,1]],
  [876, [63,45,31,19,10,7,4,3,1]],
  [1238, [63,37,31,18,13,11,6,2,1,1]],
  [127, [63,33,31,19,15,10,6,5,1]],
  [707, [63,45,31,19,14,6,3,1,1]],
  [710, [63,47,23,16,14,11,5,3,1]],
  [202, [63,39,31,16,15,13,3,2,1]],
  [1251, [63,37,31,19,12,10,7,2,1,1]],
  [726, [63,35,31,20,15,11,6,1,1]],
  [693, [63,47,30,21,8,7,3,2,1,1]],
  [738, [63,43,31,17,14,6,5,2,1,1]],
  [849, [63,33,31,19,13,10,6,4,2,1,1]],
  [372, [63,35,31,16,15,11,6,5,1]],
  [909, [63,37,31,23,11,8,6,2,1,1]],
  [501, [63,47,28,17,15,7,2,2,1,1]],
  [678, [63,33,31,26,15,7,6,1,1]],
  [309, [63,42,31,21,11,6,5,2,1,1]],
  [681, [63,49,31,14,11,6,5,2,1,1]],
  [777, [63,47,21,19,14,12,3,2,1,1]],
  [668, [63,47,31,16,10,7,4,3,1,1]],
  [1300, [63,46,31,19,11,6,5,1,1]],
];
// Twelve more disjoint sets of failures, each attained by an actual host.
const blocks = [
  [979,1243],
  [717,943],
  [179,198],
  [690,1242],
  [404,1068],
  [934,1060],
  [679,1035],
  [223,1066],
  [39,80,645],
  [683,762,1245],
  [720,774,1236],
  [227,1151,1219,1272],
];

const ascending = (a,b) => a-b;
function graph(word) {
  const g = [], path = [];
  for (const c of word) {
    if (c === '(') {
      const v = g.length;
      g.push(0);
      if (path.length) {
        const parent = path[path.length-1];
        g[v] |= 1 << parent;
        g[parent] |= 1 << v;
      }
      path.push(v);
    } else path.pop();
  }
  assert.equal(g.length, 13);
  g.push(0); // index 13 is a reusable token for an idle host vertex
  return g;
}
const catalogueWords = catalogue(13);
const trees = catalogueWords.map(graph);
const star = 1300;
assert.equal(trees.length, 1301);
assert.equal(Math.max(...trees[star].map(pop)), 12);
const forced = witnesses.map(([id]) => id).filter(id => id !== star);
assert(forced.includes(1063) && Math.max(...trees[1063].map(pop)) === 3);
assert.equal(new Set([star, ...forced]).size, 50);

const bank = keys11().map(k => {
  assert(k.startsWith('3ff'));
  return decode11(k).slice(5);
});
const lookup = new Set(bank.map(row => String.fromCharCode(...row)));
assert.equal(lookup.size, 488);

// A is the center of a possible first star. The other five centers form
// a clique. The mask 'a' records A's adjacencies to those five. If the
// star center was a singleton in the suffix, y=1..5 identifies its old
// neighbor. Otherwise y=0. The degrees of all six are determined.
function degrees(a, y) {
  const d = [y ? 13 : 12];
  for (let i = 1; i < 6; ++i) {
    d[i] = 11-i + ((a >> (i-1)) & 1) - Number(i === y);
  }
  return d;
}

// Map the six host centers to distinct tree vertices or idle tokens.
// Each resulting template describes all that remains to place on lows.
function templates(id, a, y) {
  const g = trees[id], deg = g.map(pop), d = degrees(a, y);
  const image = [], role = [], results = new Map();
  function adjacent(i,j) { // distinct i,j
    return i && j || ((a >> (i+j-1)) & 1);
  }
  function emit(free, high) {
    // Degrees 10..7 must come from host centers. Degree 6 may instead
    // come from a completely unused common low.
    if ((high & 15) !== 15) return;
    const request = [];
    for (let p = free; p; p &= p-1) {
      const neighbors = g[first(p)];
      if (neighbors & free) return; // unplaced tree vertices must be independent
      let q = 0;
      for (let j = 0; j < 6; ++j) if ((neighbors >> image[j]) & 1) q |= 1 << j;
      request.push(q);
    }
    request.sort((x,z) => pop(z)-pop(x) || z-x);
    const fixed = [];
    let outside = 0;
    for (let j = 0; j < 6; ++j) if (!role[j]) {
      outside |= 1 << j;
      let m = 31 ^ high; // include the promoted low if present
      for (let k = 0; k < 6; ++k) {
        if (role[k] && adjacent(j,k) && !((g[image[j]] >> image[k]) & 1)) m |= role[k];
      }
      if (m) fixed.push(m);
    }
    fixed.sort(ascending);
    const key = role.join(',') + '|' + fixed.join(',') + '|' + request.join(',');
    if (results.has(key)) return;
    const remap = Array(64).fill(0);
    for (let m = 1; m < 64; ++m) remap[m] = remap[m & (m-1)] | role[first(m)];
    const frequency = [0,0,0];
    for (const q of request) ++frequency[pop(q & outside)];
    results.set(key, {request, fixed, outside, remap, frequency, promote: high !== 31});
  }
  function place(i, free, high) {
    if (i === 6) return emit(free, high);
    for (let x = free | (1 << 13); x; x &= x-1) {
      const v = first(x), left = d[i] - deg[v];
      if (left < 0 || left > 10) continue;
      const bit = left >= 6 ? 1 << (10-left) : 0;
      if (bit & high) continue;
      let ok = true;
      for (let j = 0; j < i; ++j) {
        const hostEdge = adjacent(j,i), treeEdge = (g[v] >> image[j]) & 1;
        if (treeEdge && !hostEdge) ok = false;
        if (bit && role[j] && (!hostEdge || treeEdge)) ok = false;
        if (!bit && !role[j] && hostEdge && !treeEdge) ok = false;
      }
      if (!ok) continue;
      image[i] = v;
      role[i] = bit;
      place(i+1, free & ~(1 << v), high | bit);
    }
  }
  place(0, (1 << 13)-1, 0);
  return [...results.values()];
}

function incidence(low) {
  const rows = Array(6).fill(0);
  for (let i = 0; i < low.length; ++i) {
    for (let p = low[i]; p; p &= p-1) rows[first(p)] |= 1 << i;
  }
  return rows;
}

function realizes(t, low, rows) {
  const {request, fixed, outside, promote, frequency, remap} = t;
  if (promote && low[0] !== 63) return false;
  const free = ((1 << low.length)-1) ^ Number(promote);
  if (request.length > pop(free)) return false;
  // Edges from ordinary lows to the one or two demoted centers must
  // all be consumed. Deal separately with the unused promoted low.
  const one = rows[first(outside)] & free;
  const rest = outside & (outside-1);
  const two = rest ? rows[first(rest)] & free : 0;
  if (pop(one ^ two) !== frequency[1] || pop(one & two) !== frequency[2]) return false;
  const choices = [];
  for (const q of request) {
    let mask = free;
    for (let p = q; p; p &= p-1) mask &= rows[first(p)];
    for (let p = outside & ~q; p; p &= p-1) mask &= ~rows[first(p)];
    if (!mask) return false;
    choices.push(mask);
  }
  const result = fixed.slice();
  function place(i, available, prev) {
    if (i === request.length) {
      const len = result.length, count = len + pop(available);
      if (count < 7 || count > 10) return false;
      for (let p = available; p; p &= p-1) result.push(remap[low[first(p)]]);
      const ok = lookup.has(String.fromCharCode(...result.slice().sort(ascending)));
      result.length = len;
      return ok;
    }
    const q = request[i];
    let possible = available & choices[i];
    if (i && q === request[i-1]) possible &= ~((2 << prev)-1);
    for (let p = possible; p; p &= p-1) {
      const v = first(p), left = remap[low[v] ^ q];
      if (left) result.push(left);
      if (place(i+1, available ^ (1 << v), v)) return true;
      if (left) result.pop();
    }
    return false;
  }
  return place(0, free, -1);
}

// Attach a twelve-star to an eleven-host. For an overlap, first remove
// the old singleton y from the list of lows. Its old edge already joins
// the star center to y and cannot be one of the twelve new spokes.
function extensions(a, y, visit) {
  for (const row of bank) {
    const source = row.slice().reverse();
    if (y) {
      const index = source.indexOf(1 << (y-1));
      if (index < 0) continue;
      source.splice(index,1);
    }
    const low = [];
    function step(i, left) {
      const start = low.length;
      if (i === source.length) {
        for (let j = 0; j < left; ++j) low.push(1);
        visit(low);
        low.length = start;
        return;
      }
      let end = i+1;
      while (end < source.length && source[end] === source[i]) ++end;
      for (let count = 0; count <= left && count <= end-i; ++count) {
        for (let j = i; j < end; ++j) low.push(2*source[i] + Number(j-i < count));
        step(end, left-count);
        low.length = start;
      }
    }
    step(0, 12-pop(a)+Number(y !== 0));
  }
}

function survivors() {
  const count = [0,0], overlapping = [], out = [];
  for (let y = 0; y <= 5; ++y) for (let a = 0; a < 32; ++a) {
    if (y && !(a & (1 << (y-1)))) continue;
    const tests = [];
    for (const id of forced) {
      const options = templates(id,a,y);
      if (!options.length) break;
      tests.push(options);
    }
    if (y && tests.length < forced.length) continue;
    if (y) overlapping.push([y,a]);
    extensions(a, y, low => {
      ++count[Number(y !== 0)];
      if (tests.length < forced.length) return;
      const rows = incidence(low);
      for (const options of tests) {
        if (!options.some(t => realizes(t,low,rows))) return;
      }
      assert(y === 0 && a === 31); // all survivors use the ordinary clique
      out.push(low.slice());
    });
  }
  assert.deepEqual(overlapping, [[1,15],[1,31],[5,31]]);
  assert.deepEqual(count, [3764419,139967]);
  assert.equal(out.length, 67);
  console.log('ordinary and remaining overlap extensions', count, 'survivors', out.length);
  return out;
}

function key(low) {
  const counts = Array(64).fill(0);
  for (const m of low) ++counts[m];
  return '7fff' + counts.slice(1).map(c => c.toString(16)).join('');
}

function fullTests(out) {
  const inputs = witnesses.map(([,low]) => low).concat(out).map(low => {
    assert(low.every(x => x >= 1 && x <= 63));
    assert.deepEqual(low, low.slice().sort((a,b) => b-a));
    const rows = incidence(low);
    assert.deepEqual(rows.map(pop), [7,6,5,4,3,2]);
    return {low, rows, bad:[]};
  });
  // Recheck every opening, including the star, on all 50 witnesses and
  // all 67 remaining hosts. This directly recovers the winning key set.
  for (let id = 0; id < trees.length; ++id) {
    const options = templates(id,31,0);
    for (const {low,rows,bad} of inputs) {
      if (!options.some(t => realizes(t,low,rows))) bad.push(id);
    }
  }
  witnesses.forEach(([id],i) => assert.deepEqual(inputs[i].bad, [id]));
  const wins = [], extra = [];
  for (const {low,bad} of inputs.slice(witnesses.length)) {
    if (!bad.length) wins.push(key(low));
    else extra.push(bad);
  }
  assert.equal(wins.length, 44);
  assert.deepEqual(wins.sort(), keys13());
  assert.equal(extra.length, 23);
  assert(extra.every(row => row.length >= 2));
  return extra;
}

function minimum(extra) {
  const occupied = new Set([star, ...forced]);
  for (const b of blocks) {
    assert(extra.some(row => row.join(',') === b.join(',')));
    for (const id of b) {
      assert(!occupied.has(id));
      occupied.add(id);
    }
  }
  const solutions = [];
  function choose(i, chosen) {
    if (i === blocks.length) {
      if (extra.every(row => row.some(id => chosen.includes(id)))) {
        solutions.push(chosen.slice().sort(ascending));
      }
      return;
    }
    for (const id of blocks[i]) choose(i+1, [...chosen,id]);
  }
  choose(0, []);
  assert.equal(solutions.length, 72);
  console.log('forced', [star, ...forced].sort(ascending).join(' '));
  console.log('one further choice', solutions[0].join(' '));
  console.log('PASS 44 winners, 50 singleton witnesses, 72 minimum sets of size 62');
  if (process.argv.includes('--list')) {
    trees.forEach((_,i) => console.log(i, catalogueWords[i]));
    for (const solution of solutions) console.log('choice', solution.join(' '));
  }
}

minimum(fullTests(survivors()));
