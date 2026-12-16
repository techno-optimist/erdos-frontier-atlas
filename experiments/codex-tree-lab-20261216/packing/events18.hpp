// Optional proof stream. Each image occupies one byte per vertex.
// The consumer does not need tree numbers or the search catalogue.
#pragma once
#include "trees.hpp"

namespace paired {
class Events {
    ostream* out;
public:
    Events(ostream* file=nullptr):out(file) {}

    void marker(char tag) const { if (out) out->put(tag); }

    void graph(const Graph& g) const {
        if (!out) return;
        out->put(char(g.n));
        for (int i=0;i<g.n;++i) for (int k=0;k<3;++k)
            out->put(char((g.a[i]>>(8*k))&255));
    }

    void image(char tag,const Graph& g,const Arr& map,int id=-1) const {
        if (!out) return;
        char data[limit+3];
        int count=0;
        data[count++]=tag;
        if (id>=0) {
            need(id<65536,"proof index");
            data[count++]=char(id&255);
            data[count++]=char(id>>8);
        }
        for (int i=0;i<g.n;++i) data[count++]=char(map[i]);
        out->write(data,count);
    }
};
}
