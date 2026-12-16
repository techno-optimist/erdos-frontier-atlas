// Direct partitions and unions one level deeper than a two-tree rectangle.
#pragma once
#include "paired18.hpp"
#include <unordered_set>

namespace paired {

using Cell=pair<int,int>;

// A row of 27 base-27 digits represents the colors of the 81 edges.
// In each group of three edges the first trit is the most significant.
struct Partition {
    Graph piece[3];
    explicit Partition(string word) {
        if (word.size()==29 && word[9]=='+' && word[19]=='+') {
            word.erase(19,1);
            word.erase(9,1);
        }
        need(word.size()==27,"partition length");
        int k=0, digit=0;
        for (int i=1;i<18;++i) for (int j=0;j<i && i+j<18;++j) {
            if (k%3==0) {
                char c=word[k/3];
                if (c=='_') c='.';
                digit=c=='.'?26:c-'a';
                need(0<=digit && digit<=26 && (digit!=26 || c=='.'),
                     "partition alphabet");
            }
            int color=digit/9;
            digit=(digit%9)*3;
            piece[color].add(i,j);
            ++k;
        }
        need(k==81 && piece[0].edges()==49 && piece[1].edges()==17
                   && piece[2].edges()==15,"wrong color counts");
    }
    Cell cell(const Catalogue& db) const {
        Code red=shape(piece[1],18),blue=shape(piece[2],16);
        need(red && blue,"wrong tree in partition");
        return {db.id[18].at(red),db.id[16].at(blue)};
    }
};

// With the clique named 0,...,6, the sorted multiset of low neighborhoods
// determines every remaining edge. No completeness of this test is needed.
vector<Mask> split_key(const Graph& graph) {
    Arr order{};
    Graph g=graph.sorted(order);
    need(g.n>=14 && g.n<=18 && g.edges()==49,"wrong residual size");
    for (int i=0;i<7;++i)
        need((g.a[i]&127)==(127^bit(i)) && g.degree(i)==13-i,
             "unexpected high vertex");
    vector<Mask> low;
    for (int i=7;i<g.n;++i) {
        need(g.a[i] && g.a[i]<128,"unexpected low vertex");
        low.push_back(g.a[i]);
    }
    sort(low.begin(),low.end());
    return low;
}

class Further {
    const Catalogue& trees;
    const vector<Graph>& end12;
    Events proof;
    set<vector<Mask>> destinations;
    map<Cell,vector<bool>> options;
    unordered_set<uint64_t> complete;
    size_t singles=0,thirds=0,moves=0;
    uint64_t id(Cell c) const {
        return uint64_t(c.first)*trees.tree[16].size()+c.second;
    }

public:
    Further(const Catalogue& tree_db,const vector<Graph>& end14,
            const vector<Graph>& smaller, Events trace={}):
            trees(tree_db),end12(smaller),proof(trace) {
        for (const Graph& g:end14) destinations.insert(split_key(g));
        for (const auto& g:end12)
            need(g.n>=12 && g.n<=18 && g.edges()==36,"bad 12-child");
        need(trees.tree[14].size()==3159,"wrong third inventory");
    }

    void direct(const string& word) {
        Partition p(word);
        Cell key=p.cell(trees);
        need(destinations.count(split_key(p.piece[0])),"unknown destination");
        complete.insert(id(key));
        proof.marker('D');
        proof.graph(p.piece[1]);
        proof.graph(p.piece[2]);
        ++singles;
    }

    // Group the partitions by the actual two tree shapes. For each group
    // take the union over all certified ways to place the third tree.
    void third(const string& word,istream& row) {
        Partition p(word);
        Cell key=p.cell(trees);
        proof.marker('C');
        proof.graph(p.piece[1]);
        proof.graph(p.piece[2]);
        auto& reached=options[key];
        reached.resize(trees.tree[14].size());
        const Graph& host=p.piece[0];
        int count=0;
        string token;
        while (row>>token) {
            ++count;
            int child_id=number(token);
            const Graph& child=end12.at(child_id);
            auto accept=[&](int i,const Arr& image) {
                if (reached.at(i)) return;
                Code code=shape(subtract(host,child,image),14);
                need(code && trees.id[14].at(code)==i,"wrong third shape");
                proof.image('T',child,image,child_id);
                reached[i]=true;
                ++moves;
            };
            Embeddings(host,child,14,trees,accept).run();
        }
        need(count>0,"missing third choices");
        proof.marker('E');
        ++thirds;
    }

    void finish(ostream& out) {
        for (const auto& entry:options) {
            const auto& reached=entry.second;
            need(find(reached.begin(),reached.end(),false)==reached.end(),
                 "incomplete union for pair "+to_string(entry.first.first)+
                 " "+to_string(entry.first.second));
            complete.insert(id(entry.first));
        }
        out<<singles<<" direct partitions, "<<thirds<<" for "
           <<options.size()<<" unions, "<<moves<<" third placements\n";
    }

    bool handles(int i,int j) const { return complete.count(id({i,j}))!=0; }
};

} // namespace paired
