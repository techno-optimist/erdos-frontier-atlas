// Negative and boundary controls for the order-18 rectangle replay.
#define PAIRED_LIBRARY
#include "crossing.cpp"

using namespace paired;

template<class F> void reject(F fn) {
    try { fn(); }
    catch (const runtime_error&) { return; }
    throw runtime_error("negative control accepted");
}

void matrix_test() {
    for (int n:{1,63,64,65,127,128,129}) {
        Matrix a(n,67);
        Words columns{0,4},wanted;
        a.cover({0,0},columns);
        a.orient(16);
        a.requests({66},wanted);
        need(!(wanted.at(0)&1),"lost transposed edge");
        fill(wanted.begin(),wanted.end(),~uint64_t(0));
        if (n%64) wanted.back()=~uint64_t(0)>>(64-n%64);
        a.cover({2,66},wanted);
        a.orient(18);
        int count=0;
        a.gaps([&](int i,int j){
            need(i>=0 && i<n && j>=0 && j<67 && j!=2 && j!=66,"bad cell");
            ++count;
        });
        need(count==65*n && a.missing()==uint64_t(count),"bad gap inventory");
    }
}

int main() try {
    matrix_test();
    reject([]{ middle_graph(18,"za"); });
    reject([]{ middle_graph(16,"arq"); });
    const auto a=half(18),b=half(16),c=half(14);
    Arr first{},second{};
    iota(first.begin(),first.end(),1);
    second=first;
    Arr bad=first;
    bad[1]=bad[0];
    reject([&]{ subtract(a,b,bad); });
    bad[1]=18;
    reject([&]{ subtract(a,b,bad); });
    bad[1]=17;
    reject([&]{ subtract(a,b,bad); });
    // A disconnected graph with exactly k-1 edges.
    Graph broken;
    broken.add(0,1); broken.add(1,2); broken.add(0,2); broken.add(3,4);
    need(shape(broken,5)==0,"accepted a triangle with a disjoint edge");
    Catalogue db(18);
    vector<Graph> lower{c};
    Reviewer check(db,lower);
    reject([&]{check.finish();});
    reject([&]{check.start(c,18);});
    check.start(b,18);
    check.place_first(first);
    reject([&]{check.place_second(0,second);});
    check.prepare();
    reject([&]{check.place_first(first);});
    check.place_second(0,second);
    check.finish();
    uint64_t total=uint64_t(123867)*19320;
    need(check.result().missing()==total-1,"one cell");
    Graph other=b;
    other.erase(0,1); other.add(14,15);
    check.start(other,18);
    check.prepare();
    reject([&]{check.shortcut();});
    check.finish();
    check.start(b,18);
    check.place_first(first);
    check.prepare();
    check.shortcut();
    check.finish();
    need(check.result().missing()==total-19320,"the order-18 star row");
    cout<<"PASS transposition, parser, injection, tree and shortcut controls\n";
    return 0;
} catch (const exception& e) {
    cerr<<e.what()<<"\n";
    return 1;
}
