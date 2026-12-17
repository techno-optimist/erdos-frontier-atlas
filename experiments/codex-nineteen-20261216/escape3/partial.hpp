#pragma once
#include "marks.hpp"
#include <bitset>
namespace move1 {

using Bits = bitset<3159>;
struct Route {
    Graph graph;
    vector<int> children;
};

// A list of adjacency masks and (after :) suggested lower graph indices.
// The lower graph itself still has to be embedded in the current graph.
Route read_route(const string& line, int size) {
    Route row;
    Graph g;
    string token;
    istringstream in(line);
    while (in >> token && token != ":") {
        need(g.n < 16, "long graph");
        g.a[g.n++] = number(token);
    }
    need(token == ":" && g.n >= size && g.edges() == size*size/4, "bad graph");
    Arr order;
    row.graph = g.sorted(order);
    while (in >> token) row.children.push_back(number(token));
    return row;
}

struct Bank {
    vector<Graph> universal{half(14)};
    vector<Graph> lower;
    vector<Route> partial;
    size_t initial;

    Bank(const string& cert, const string& packing, const string& supplement) {
        string line;
        ifstream src(packing + "destinations.txt");
        while (getline(src, line)) if (line.substr(0, 5) == "14 U ")
            universal.push_back(read_route(line.substr(5), 14).graph);
        need(src.eof() && universal.size() == 920, "order-14 inventory");

        // Keep the original indices, ignoring all non-universal candidates.
        ifstream base(cert + "hosts15.txt");
        while (getline(base, line)) if (line.substr(0, 3) == "12 ")
            lower.emplace_back();
        need(base.eof() && lower.size() == 93, "base index offset");
        ifstream extra(cert + "extra16.txt");
        while (getline(extra, line)) {
            if (line.substr(0, 5) == "12 U ")
                lower.push_back(read_route(line.substr(5), 12).graph);
            else if (line.substr(0, 5) == "12 P ") lower.emplace_back();
            else if (line.substr(0, 5) == "14 P ")
                partial.push_back(read_route(line.substr(5), 14));
        }
        need(extra.eof() && lower.size() == 4527 &&
             count_if(lower.begin(), lower.end(), [](const Graph& g) { return g.n; }) == 4432,
             "order-12 inventory");
        ifstream leaves(packing + "leaves18.txt");
        while (getline(leaves, line)) partial.push_back(read_route(line, 14));
        need(leaves.eof() && partial.size() == 3054, "order-14 partial graphs");
        initial = partial.size();
        ifstream added(supplement);
        while (getline(added, line)) partial.push_back(read_route(line, 14));
        need(added.eof(), "missing supplement");
    }
};


Bits supported(const Catalogue& db, const Route& route, const vector<Graph>& lower, bool all=false){
    Bits have;
    for(int j=0;j<int(lower.size());j++)if(lower[j].n&&(all||find(route.children.begin(),route.children.end(),j)!=route.children.end())){
        auto receive=[&](int i,const Arr& p){
            if(have[i])return;
            need(db.id[14].at(shape(paired::subtract(route.graph,lower.at(j),p),14))==i,"wrong T14");
            have.set(i);
        };
        Embeddings(route.graph,lower[j],14,db,receive).run();
    }
    return have;
}
bool ordinary(const Graph& g){
    for(int i=0;i<7;i++)if(g.degree(i)!=13-i||(g.a[i]&127)!=(127^bit(i)))return false;
    for(int i=7;i<g.n;i++)if(g.a[i]>=128)return false;
    return true;
}
}
