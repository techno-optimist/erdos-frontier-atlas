// Each positive part is a leg length. Use consecutive vertex labels
// within legs, preserving individual labels when we change the edges.
'use strict';

function partitions(sum, limit = sum, prefix = [], answer = []) {
  if (sum === 0) answer.push(prefix);
  for (let i = Math.min(sum, limit); i; --i)
    partitions(sum - i, i, [...prefix, i], answer);
  return answer;
}

function build(parts) {
  const m = parts.reduce((a, b) => a + b, 0);
  const path = parts.length === 1;
  const lengths = path ? [Math.ceil(m / 2), Math.floor(m / 2)] : parts;
  let next = 1;
  const legs = lengths.map(size => Array.from({length: size}, () => next++));
  const bundle = !path && lengths[1] === 1 && lengths[0] - 1 > lengths.length - 1;
  const branches = bundle ? [legs[0], legs.slice(1).flat()] : legs;
  const walk = [], spread = [];
  for (const leg of legs)
    leg.forEach((v, i) => walk.push([i ? leg[i - 1] : 0, v]));
  for (const branch of branches)
    branch.forEach((v, i) => spread.push([i ? branch[0] : 0, v]));
  const old = new Set(walk.map(e => e.join()));
  const changes = spread.filter(e => !old.has(e.join())).length;
  const loads = branches.map(b => b.length - 1);
  const positive = loads.filter(Boolean).length;
  const kind = positive > 1 ? 'Diameter four' : positive ? 'Double star' : 'Star';
  const rule = path ? 'path' : bundle ? 'bundle' : changes ? 'spread' : 'same';
  return {n:m + 1, key:parts.join('-'), lengths, legs, branches, walk, spread,
          loads, kind, changes, rule};
}

function family(n) {
  if (!Number.isInteger(n) || n < 5 || n > 24) throw Error('Unsupported order');
  return partitions(n - 1).filter(parts => parts.length !== 2).map(build);
}

if (typeof module !== 'undefined') module.exports = {family, partitions};
