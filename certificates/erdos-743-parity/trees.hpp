// Tree catalogues and small graph operations. C++17, GCC or Clang.
#pragma once
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;

constexpr int limit = 20;
using Mask = unsigned;
using Code = uint64_t;
using Arr = array<int, limit>;
inline int pop(Mask x) { return __builtin_popcount(x); }
inline int first(Mask x) { return __builtin_ctz(x); }
inline Mask bit(int v) { return 1u << v; }
inline Mask below(int v) { return bit(v)-1; }
inline int take(Mask& x) {
    int i = first(x);
    x &= x-1;
    return i;
}
inline void need(bool ok, const string& msg) {
    if (!ok) throw runtime_error(msg);
}

struct Graph {
    array<Mask,limit> a{};
    int n = 0;
    void add(int i, int j) {
        a[i] |= bit(j);
        a[j] |= bit(i);
        n = max(n, max(i,j)+1);
    }
    void erase(int i, int j) {
        a[i] &= ~bit(j);
        a[j] &= ~bit(i);
    }
    int degree(int i) const { return pop(a[i]); }
    Mask live() const {
        Mask m = 0;
        for (int i = 0; i < n; ++i) m |= a[i];
        return m;
    }
    int edges() const {
        int s = 0;
        for (int i = 0; i < n; ++i) {
            need(!(a[i] & (bit(i) | ~below(n))), "invalid neighbor");
            for (Mask p = a[i]; p; )
                need(a[take(p)] & bit(i), "asymmetric adjacency");
            s += degree(i);
        }
        return s/2;
    }
    // Give live vertices consecutive names. Retain the injection into the
    // old labeling. We need consistency, not canonical graph isomorphism.
    Graph sorted(Arr& order) const {
        iota(order.begin(),order.end(),0);
        sort(order.begin(),order.begin()+n,[&](int i,int j) {
            if (degree(i)!=degree(j)) return degree(i)>degree(j);
            return i<j;
        });
        Graph g;
        for (int i=0;i<n;++i) for (int j=0;j<i;++j)
            if (a[order[i]] & bit(order[j])) g.add(i,j);
        return g;
    }
};

Graph half(int k) {
    Graph h;
    for (int i=0;i<k;++i) for (int j=0;j<i;++j)
        if (i+j<k) h.add(i,j);
    return h;
}

// A rooted tree is the word 1, sorted child words, 0. Every word starts
// with a one, so a nonzero integer stores it without losing leading bits.
Code rooted(const Graph& t, int i, Mask parent) {
    array<Code,limit> parts;
    int count=0;
    for (Mask b=t.a[i] & ~parent;b;)
        parts[count++]=rooted(t,take(b),bit(i));
    sort(parts.begin(),parts.begin()+count);
    Code s=1;
    for (int j=0;j<count;++j)
        s=(s<<(64-__builtin_clzll(parts[j]))) | parts[j];
    return s<<1;
}

// Input has k-1 edges. Zero denotes failure to be a k-vertex tree.
Code shape(const Graph& t, int k) {
    Mask m=t.live();
    if (pop(m)!=k) return 0;
    Mask front=bit(first(m)), seen=front;
    while (front) {
        int i=take(front);
        front |= t.a[i] & ~seen;
        seen |= front;
    }
    if (seen!=m) return 0;
    while (pop(m)>2) {
        Mask leaves=0;
        for (Mask b=m;b;) {
            int i=take(b);
            if (pop(t.a[i]&m)==1) leaves |= bit(i);
        }
        if (!leaves) return 0;
        m ^= leaves;
    }
    Code result=~Code(0);
    while (m) result=min(result,rooted(t,take(m),0));
    return result;
}

struct Catalogue {
    vector<Graph> tree[limit+1];
    unordered_map<Code,int> id[limit+1];
    explicit Catalogue(int top) {
        tree[1].push_back(Graph{});
        for (int k=2;k<=top;++k) {
            for (const Graph& prev:tree[k-1]) for (int v=0;v<k-1;++v) {
                Graph t=prev;
                t.add(v,k-1);
                auto c=shape(t,k);
                need(c!=0,"tree construction");
                if (id[k].emplace(c,int(tree[k].size())).second) tree[k].push_back(t);
            }
        }
    }
};
