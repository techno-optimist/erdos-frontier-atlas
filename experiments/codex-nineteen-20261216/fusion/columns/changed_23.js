"use strict";
// Direct finite comparison, with no use of the interval inequalities
// during the placement search. No files or modules are needed.

function need(ok, msg) {
    if (!ok) throw Error(msg);
}

function size(x) {
    x -= (x >>> 1) & 0x55555555;
    x = (x & 0x33333333) + ((x >>> 2) & 0x33333333);
    return (((x + (x >>> 4)) & 0x0f0f0f0f) * 0x01010101) >>> 24;
}

const first = mask => 31 - Math.clz32(mask & -mask);

function search(n, changed, centerDegree) {
    need(n < 30 && n === centerDegree+15 && centerDegree >= 7, "unsupported shape");
    const adj = Array.from({length:n}, (_,i) =>
        ((1 << (n-i))-1) & ~(1 << i));
    function toggle(a,b) {
        adj[a] ^= 1 << b;
        adj[b] ^= 1 << a;
    }
    if (changed) {
        toggle(0, n-2);
        toggle(2, n-2);
    }
    let tested = 0, successes = 0, calls = 0;
    const a = new Int8Array(n), b = new Int8Array(n);
    // Check the surviving edges. The target uses all n-3 of them.
    function test(u, hubs) {
        if(size(adj[u]) !== centerDegree || (adj[u] & hubs) !== hubs) return;
        let seen = (1 << u) | adj[u];
        for (let i=hubs; i; i&=i-1) {
            const v = first(i);
            const leaves = adj[v] ^ (1 << u);
            if (size(leaves)!==3 || (seen & leaves)) return;
            seen |= leaves;
        }
        ++successes;
    }
    function cut(u, hubs) {
        ++tested;
        let edges = 0;
        for (let i = 0; i < n; ++i)
            for (let j = adj[i] & ((1 << i)-1); j; j &= j-1) {
                a[edges] = i;
                b[edges++] = first(j);
            }
        need(edges === n-1, "wrong residual edge count");
        for (let i=1; i<edges; ++i) {
            toggle(a[i], b[i]);
            for (let j=0; j<i; ++j) {
                toggle(a[j], b[j]);
                test(u, hubs);
                toggle(a[j], b[j]);
            }
            toggle(a[i], b[i]);
        }
    }

    // After u and v leave the pool their degrees in the difference
    // are final. Since two edges remain to delete, a final degree
    // at most 3 means leaf or omitted label, 4..6 means hub, and
    // centerDegree..centerDegree+2 means center. No other degrees fit.
    function finish(u, v, pool, k, center, hubs, cost, zeros) {
        ++calls;
        for (let i = u; i >= 0; i = i === u ? v : -1) {
            const d = size(adj[i]);
            if (d >= centerDegree) {
                if (center >= 0 || d>centerDegree+2 || (adj[i] & hubs)!==hubs) return;
                center = i;
                cost += d-centerDegree;
            } else if (d >= 4) {
                if (size(hubs)>=4 || d>6 || center >= 0 && !(adj[i] & (1 << center))) return;
                hubs |= 1 << i;
                cost += d-4;
            } else if (!d) {
                if (++zeros>2) return;
            } else {
                cost += d-1;
            }
        }
        // Each of two deleted edges can pay for only two incidences.
        // A positive outer degree spends at least d-1, possibly d.
        if (cost>4) return;
        if (k === 0) {
            if (center>=0 && size(hubs)===4) cut(center,hubs);
            return;
        }
        if (k === 1) {
            finish(first(pool), -1, 0, 0, center, hubs, cost, zeros);
            return;
        }

        // Remove the star at a universal label of H_k and set aside
        // its pendant neighbor. At k=2 the edge endpoints are twins.
        // At k=3 the last two labels can likewise be interchanged.
        for (let choices = pool; choices; choices &= choices-1) {
            const x = first(choices), bit = 1 << x, rest = pool ^ bit;
            if (rest & ~adj[x]) continue;
            adj[x] ^= rest;
            for (let q = rest; q; q &= q-1) adj[first(q)] ^= bit;
            for (let q = rest; q; q &= q-1) {
                const y = first(q);
                finish(x,y,rest^(1 << y),k-2,center,hubs,cost,zeros);
                if (k === 3) break;
            }
            for (let q = rest; q; q &= q-1) adj[first(q)] ^= bit;
            adj[x] ^= rest;
            if (k === 2) break;
        }
    }
    for (let i = 0; i < n; ++i)
        for (let j = 0; j < i; ++j)
            finish(i,j,((1 << n)-1) ^ (1 << i) ^ (1 << j),n-2,-1,0,0,0);
    return {tested,successes,calls};
}

for (const [n, ordinary, changed] of [[23,39,0], [24,196,56], [25,728,224]])
    for (const move of [false,true]) {
        const result = search(n, move, n-15);
        need(result.successes === (move ? changed : ordinary), "unexpected placement count");
        console.log(n, move ? "changed" : "ordinary", result);
    }
