// An independent numbering of 14-, 16- and 18-vertex tree shapes.
// No input catalogue or codes from the witness generator.
#pragma once
#include <algorithm>
#include <array>
#include <stdexcept>
#include <vector>

namespace centroid {
using std::array;
using std::vector;
using Graph=array<int,18>;
inline void check(bool ok,const char* reason) {
    if (!ok) throw std::runtime_error(reason);
}

// Rooted tree types have consecutive numbers, grouped by size. Given
// types [i,end), count multisets of total mass m by skipping i, or
// taking i once and allowing another copy. Rank in lexicographic order.
struct Forests {
    vector<array<int,18>> ways;

    Forests()=default;
    explicit Forests(const vector<int>& mass) {
        ways.resize(mass.size()+1);
        ways.back()[0]=1;
        for (int i=int(mass.size())-1;i>=0;--i) {
            ways[i]=ways[i+1];
            for (int m=mass[i];m<=17;++m)
                ways[i][m]+=ways[i][m-mass[i]];
        }
    }

    int rank(int* parts, int count, int m, const vector<int>& mass) const {
        std::sort(parts,parts+count);
        int skip=0,lo=0;
        for (int j=0;j<count;++j) {
            int i=parts[j];
            check(i>=lo && i+1<int(ways.size()) && m>=mass[i],"bad multiset");
            skip+=ways[lo][m]-ways[i][m];
            m-=mass[i];
            lo=i;
        }
        check(m==0,"unfinished multiset");
        return skip;
    }
};

struct Inventory {
    vector<int> mass;
    int start[10]{},count[10]{};
    Forests below[10]; // below[s] permits branches of orders 1 through s-1

    Inventory() {
        for (int s=1;s<=9;++s) {
            below[s]=Forests(mass);
            start[s]=int(mass.size());
            count[s]=below[s].ways[0][s-1];
            mass.insert(mass.end(),count[s],s);
        }
    }

    int total(int k) const {
        int s=k/2;
        return below[s].ways[0][k-1]+count[s]*(count[s]+1)/2;
    }

    // Called only on an actual tree, rooted at a centroid or within
    // a branch. The root of an entire tree ranks in the single-centroid
    // class. Every other call returns a rooted type of order at most 9.
    int code(const Graph& a,int u,int parent,int whole=0) const {
        int parts[18],p=0,n=1;
        for (int b=a[u];b;b&=b-1) {
            int v=__builtin_ctz(unsigned(b));
            if (v==parent) continue;
            int id=code(a,v,u);
            parts[p++]=id;
            n+=mass[id];
        }
        if (whole) {
            check(n==whole,"wrong order at centroid");
            return below[n/2].rank(parts,p,n-1,mass);
        }
        check(n<=9,"branch too large");
        if (n==1) return 0;
        return start[n]+below[n].rank(parts,p,n-1,mass);
    }

    // Assumes simple symmetric adjacency with labels 0..17.
    int identify(const Graph& g,int k) const {
        check(k==14 || k==16 || k==18,"unsupported order");
        int support=0,twice=0;
        for (int mask:g) {
            support|=mask;
            twice+=__builtin_popcount(unsigned(mask));
        }
        check(twice==2*(k-1) && __builtin_popcount(unsigned(support))==k,
              "wrong tree size or edge count");
        int queue[18],parent[18],weight[18];
        int root=__builtin_ctz(unsigned(support));
        queue[0]=root;
        int q=1, unseen=support^(1<<root);
        for (int i=0;i<q;++i) {
            int u=queue[i];
            weight[u]=1;
            for (int b=g[u]&unseen;b;b&=b-1) {
                int v=__builtin_ctz(unsigned(b));
                parent[v]=u;
                queue[q++]=v;
                unseen^=1<<v;
            }
        }
        check(!unseen,"disconnected edges");
        // The first subtree with at least half the mass has all
        // child branches smaller than half. Equality singles out
        // the central edge between two equally large rooted trees.
        int s=k/2;
        for (int i=q-1;i>=0;--i) {
            int u=queue[i];
            if (weight[u]>s) return code(g,u,-1,k);
            check(i>0,"incomplete traversal");
            int v=parent[u];
            if (weight[u]==s) {
                int a=code(g,u,v)-start[s],b=code(g,v,u)-start[s];
                if (a>b) std::swap(a,b);
                check(a>=0 && b<count[s],"wrong centroid split");
                return below[s].ways[0][k-1]+b*(b+1)/2+a;
            }
            weight[v]+=weight[u];
        }
        throw std::runtime_error("no centroid");
    }
};
}
