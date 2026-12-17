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

function fits(n, d, loads, changed) {
    need(n <= 30 && n === d+loads.reduce((x,y)=>x+y,3), "bad order");
    const adj = Array.from({length:n}, (_,i) =>
        ((1 << (n-i))-1) & ~(1 << i));
    if (changed) {
        adj[0] ^= 1 << (n-2);
        adj[2] ^= 1 << (n-2);
        adj[n-2] ^= (1 << 0) | (1 << 2);
    }
    const mask = (1 << n)-1;
    const q = loads.length;
    const degree = [d, ...loads.map(b => b+1)];
    const leaves = [d-q, ...loads];
    const roles = new Int8Array(q+1).fill(-1);
    need(q >= 2 && q <= d && q < 10, "hub count");
    need(loads.every((b,i) => b >= 1 && (!i || b >= loads[i-1])), "load order");
    function assignLeaves(core) {
        // Hall's condition for disjoint choices of the required leaves.
        if (size(core) !== q+1) return false;
        for (let s = 1; s < 1 << (q+1); ++s) {
            let want = 0, candidates = 0;
            for (let t = s; t; t &= t-1) {
                const i = first(t);
                want += leaves[i];
                candidates |= adj[roles[i]];
            }
            if (size(candidates & ~core) < want) return false;
        }
        return true;
    }
    // After removing all smaller-copy edges at u,v, their residual
    // degrees are final. Each may be a leaf, omitted or a core label.
    // Every excess degree unit needs a discarded-edge incidence.
    function place(u, v, pool, k, core, cost, zeros) {
        if (cost > 4 || zeros > 2) return false;
        if (u >= 0) {
            const g = size(adj[u]);
            if (g <= 3 && place(v,-1,pool,k,core,cost+Math.max(g-1,0),zeros+Number(!g)))
                return true;
            if (g < 2) return false;
            // Assign equal-load roles in first-available order.
            // Whenever both ends are known, check the center edge.
            for (let i = 0; i <= q; ++i) {
                if (roles[i] >= 0 || g < degree[i] || g > degree[i]+2) continue;
                if (i >= 2 && loads[i-1] === loads[i-2] && roles[i-1] < 0) continue;
                if (!i && (adj[u] & core) !== core) continue;
                if (i && roles[0] >= 0 && !(adj[u] & (1 << roles[0]))) continue;
                roles[i] = u;
                if (place(v,-1,pool,k,core|(1 << u),cost+g-degree[i],zeros)) return true;
                roles[i] = -1;
            }
            return false;
        }
        if (!k) return assignLeaves(core);
        if (k === 1) return place(first(pool),-1,0,0,core,cost,zeros);

        // Universal vertex x and pendant y in H_k. Only one orientation
        // is needed for the last interchangeable pair at k=2 or k=3.
        for (let i = pool; i; i &= i-1) {
            const x = first(i), bit = 1 << x, rem = pool ^ bit;
            if (rem & ~adj[x]) continue;
            adj[x] ^= rem;
            for (let t = rem; t; t &= t-1) adj[first(t)] ^= bit;
            for (let t = rem; t; t &= t-1) {
                const y = first(t);
                if (place(x,y,rem^(1 << y),k-2,core,cost,zeros)) return true;
                if (k === 3) break;
            }
            for (let t = rem; t; t &= t-1) adj[first(t)] ^= bit;
            adj[x] ^= rem;
            if (k === 2) break;
        }
        return false;
    }
    // Start with the omitted pair in the smaller copy.
    for (let i = 1; i < n; ++i)
        for (let j = 0; j < i; ++j)
            if (place(i,j,mask^(1 << i)^(1 << j),n-2,0,0,0)) return true;
    return false;
}

function check(n) {
    let two = 0, many = 0, ordinary = 0, controls = 0;
    function test(d, b, fitsOrdinary) {
        const name = [n, d, ...b].join("/");
        need(!fits(n,d,b,true), "unexpected changed placement " + name);
        need(fits(n,d,b,false) === fitsOrdinary, "ordinary mismatch " + name);
        ordinary += Number(fitsOrdinary);
        // Positive control of the same order. With two hubs move
        // to the most balanced split. Otherwise decrease the smallest
        // load to two and send the freed leaves to the largest hub.
        const control = b.slice();
        if (b.length === 2) {
            ++two;
            control[0] = Math.floor((n-3-d)/2);
            control[1] = n-3-d-control[0];
        } else {
            ++many;
            control[0] = 2;
            control[b.length-1] += b[0]-2;
        }
        need(fits(n,d,control,true), "missing changed control " + name);
        ++controls;
    }
    for (let d = 3; d <= n-5; ++d) {
        for (let b = d+1; 2*b+d+5 <= n; ++b) {
            const c = n-3-d-b;
            test(d, [b,c], d === 3 || b === d+1 || c === b+2);
        }
        // For q>=3 test the entire lost boundary, P = d+1
        // with minimum load at least three. M is the largest load.
        const M = n-2*d-4;
        function extend(left, low, a) {
            if (!left && a.length >= 2) test(d, [...a,M], true);
            if (a.length >= d-1) return;
            for (let x = low; x <= M && x <= left; ++x)
                extend(left-x,x,[...a,x]);
        }
        extend(d+1,3,[]);
    }
    return [two, many, ordinary, controls];
}

const total = [0,0,0,0];
for (let n = 16; n <= 30; ++n) {
    const row = check(n);
    for (let i = 0; i < total.length; ++i) total[i] += row[i];
}
need(total.join() === "147,84,190,231", "unexpected totals");
console.log("Excluded with two hubs", total[0], "lost with more hubs", total[1]);
console.log("Fit ordinary", total[2], "positive control checks", total[3]);
