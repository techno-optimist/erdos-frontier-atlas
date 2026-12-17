// Small literal placements for the merger and counts at order 18.
#include "join.hpp"
#include <set>
using namespace move1;
using EdgeSet = set<pair<int,int>>;

namespace {
struct Choice { int x, y, q, z, w; };

vector<vector<int>> pieces(const Graph& t, int center) {
    vector<vector<int>> result;
    for (Mask b = t.a[center]; b;) {
        vector<int> branch{take(b)};
        Mask seen = bit(center) | bit(branch[0]);
        for (size_t j = 0; j < branch.size(); ++j) {
            for (Mask m = t.a[branch[j]] & ~seen; m;) {
                int v = take(m);
                seen |= bit(v);
                branch.push_back(v);
            }
        }
        result.push_back(branch);
    }
    sort(result.begin(), result.end(), [](const auto& a, const auto& b) {
        return a.size() > b.size();
    });
    return result;
}

Choice choose(const Graph& a, const Graph& b) {
    Mask ta = leaves(a), tb = leaves(b);
    for (int x = 0; x < a.n; ++x) for (int y = 0; y < b.n; ++y) {
        if (a.degree(x) + b.degree(y) != a.n-1) continue;
        int count = pop(a.a[x] & ta);
        if (count < a.n-1-b.n) continue;
        for (Mask u = a.a[x] & ~ta; u;) {
            int q = take(u);
            if (b.n < a.n-2 || a.degree(q) >= 3) return {x,y,q,-1,-1};
            if (count < 2) continue;
            int v = first(a.a[q] ^ bit(x));
            if (a.degree(v) < 2) continue;
            for (Mask m = b.a[y]; m;) {
                int z = take(m);
                Mask cand = b.a[z] & tb & ~bit(y);
                if (cand) return {x,y,q,z,first(cand)};
            }
        }
    }
    return {-1,-1,-1,-1,-1};
}

void insert_edges(EdgeSet& edges, const Graph& t, const Arr& image, int n) {
    Mask taken = 0;
    for (int i = 0; i < t.n; ++i) {
        int u = image[i];
        need(u >= 0 && u <= n && !(taken & bit(u)), "bad injection");
        taken |= bit(u);
        for (Mask b = t.a[i] & below(i); b;) {
            int v = image[take(b)];
            need(edges.emplace(min(u,v), max(u,v)).second, "repeated edge");
        }
    }
}

int exercise(const Graph& a, const Graph& b, Choice choice) {
    auto [x,y,q,z,w] = choice;
    int n = a.n, m = b.n;
    auto components = pieces(a,x), branches = pieces(b,y);
    components.resize(components.size()-(n-1-m));  // Reserve the last singletons.
    auto front = [](auto& list,int root) {
        auto it = find_if(list.begin(), list.end(), [&](auto& r) { return r[0] == root; });
        need(it != list.end(), "missing component");
        rotate(list.begin(),it,it+1);
    };
    front(components,q);
    if (z >= 0) front(branches,z);
    Arr slot, partner, owner;
    slot.fill(-1); partner.fill(-1); owner.fill(-1);
    int total = 0;
    vector<int> available;
    auto reach = [&](const vector<int>& component) {
        for (int v : component) {
            slot[v] = total;
            owner[total++] = v;
            if (v != component[0]) available.push_back(v);
        }
    };
    reach(components[0]);
    components.erase(components.begin());
    for (auto& branch : branches) {
        need(!available.empty(), "no unmarked vertex");
        partner[branch[0]] = slot[available.front()];
        available.erase(available.begin());
        if (branch[0] == z) {
            auto it = find(branch.begin(), branch.end(), w);
            need(it != branch.end(), "missing twin");
            iter_swap(branch.begin()+1,it);
        }
        for (size_t i = 1; i < branch.size(); ++i) {
            need(!components.empty(), "out of components");
            auto it = branch[i] == w ? components.end()-1 : components.begin();
            partner[branch[i]] = total;
            reach(*it);
            components.erase(it);
        }
    }
    need(components.empty() && available.empty() && total == m, "unfinished placement");
    Graph s;
    auto add = [&](const Graph& g, const Arr& pos) {
        for (int u = 0; u < g.n; ++u) if (pos[u] >= 0)
            for (Mask e = g.a[u] & below(u); e;) {
                int v = take(e);
                if (pos[v] >= 0) s.add(pos[u],pos[v]);
            }
    };
    add(a,slot); add(b,partner);
    need(s.edges() == m-1 && shape(s,m), "invalid replacement");
    int count = 0;
    for (int special = -1; special < m; ++special) {
        if (m < n-2 && special != -1) continue;
        if (m == n-2 && (special == -1 || s.degree(special) != 1)) continue;
        Arr image{}, ar{}, br{};
        int next = 1;
        for (int i = 0; i < m; ++i) image[i] = special == i ? n : next++;
        EdgeSet expected;
        insert_edges(expected,s,image,n);
        for (int i = 1; i < n; ++i) expected.emplace(0,i);
        if (special == slot[q]) {
            need(w >= 0, "missing substitute leaf");
            swap(image[special],image[partner[w]]);
        }
        for (int u = 0; u < n; ++u) if (u != x) {
            if (slot[u] < 0) ar[u] = next++;
            else {
                ar[u] = image[slot[u]];
                if (ar[u] == n && a.degree(u) == 1 && (a.a[u] & bit(x))) ar[u] = next++;
            }
        }
        for (int v = 0; v < m; ++v) if (v != y) {
            br[v] = image[partner[v]];
            if (br[v] == n && b.degree(v) == 1 && (b.a[v] & bit(y))) br[v] = next++;
        }
        need(next == n, "unused spoke");
        EdgeSet actual;
        insert_edges(actual,a,ar,n); insert_edges(actual,b,br,n);
        need(expected == actual, "wrong star and replacement");
        ++count;
    }
    need(count > 0, "no tested positions");
    return count;
}
}

int main() try {
    Catalogue db(18);
    long long pairs = 0, tests = 0;
    for (int n = 7; n <= 14; ++n) for (int m = n-2; m >= 2; m -= 2) {
        for (const auto& a : db.tree[n]) {
            auto request = demand(a,m);
            for (const auto& b : db.tree[m]) {
                auto how = choose(a,b);
                need(request.accepts(supply(b)) == (how.x >= 0), "degree predicate mismatch");
                if (how.x < 0) continue;
                ++pairs;
                tests += exercise(a,b,how);
            }
        }
    }
    cout << "PASS " << pairs << " eligible pairs, " << tests << " placements\n";
    using Key = pair<Mask,Mask>;
    for (int m = 16; m >= 2; m -= 2) {
        map<Key,long long> aa, bb;
        for (const auto& a : db.tree[18]) {
            auto v = demand(a,m);
            ++aa[{v.ordinary,v.fork}];
        }
        for (const auto& b : db.tree[m]) {
            auto v = supply(b);
            ++bb[{v.ordinary,v.fork}];
        }
        long long total = 0;
        for (auto& [a,r] : aa) for (auto& [b,s] : bb)
            if ((a.first & b.first) || (a.second & b.second)) total += r*s;
        cout << "18 and " << m << " tree pairs: " << total << "\n";
    }
    return 0;
} catch (const exception& e) {
    cerr << "Rejected: " << e.what() << "\n";
    return 1;
}
