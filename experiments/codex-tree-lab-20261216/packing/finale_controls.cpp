// Direct and conditional partitions. See also crossing_controls.cpp.
#define FINALE_LIBRARY
#include "finale.cpp"

using namespace paired;

template<class F> void must_reject(F fn) {
    try { fn(); }
    catch (const runtime_error&) { return; }
    catch (const out_of_range&) { return; }
    throw runtime_error("invalid partition accepted");
}

string two_stars() {
    string word;
    int k=0,d=0;
    for (int i=1;i<18;++i) for (int j=0;j<i && i+j<18;++j) {
        d=3*d+(j==0?1:j==1?2:0);
        if (++k%3==0) {
            word+=d==26?'_':char('a'+d);
            d=0;
        }
    }
    return word;
}

int main() try {
    Catalogue trees(18);
    string word=two_stars();
    auto stars=Partition(word).cell(trees);
    string grouped=word.substr(0,9)+"+"+word.substr(9,9)+"+"+word.substr(18);
    need(Partition(grouped).cell(trees)==stars,"grouped encoding");
    grouped[19]='-';
    must_reject([&]{ Partition broken(grouped); });
    need(stars==Cell(0,0),"star pair");
    vector<Graph> old{half(14)},small{half(12)};
    Further test(trees,old,small);
    need(!test.handles(0,0),"pre-filled pair");
    must_reject([&]{ test.direct(word.substr(1)); });
    must_reject([&]{ test.direct("{"+word.substr(1)); });
    must_reject([&]{ test.direct(string(27,'.')); });
    vector<Graph> absent;
    Further empty(trees,absent,small);
    must_reject([&]{ empty.direct(word); });
    test.direct(word);
    need(test.handles(0,0) && !test.handles(1,0) && !test.handles(0,1),
         "wrong direct address");
    Further partial(trees,old,small);
    istringstream none, bad("1"), one("0");
    must_reject([&]{ partial.third(word,none); });
    must_reject([&]{ partial.third(word,bad); });
    partial.third(word,one);
    // Removing only H12 from H14 does not produce every 14-tree.
    must_reject([&]{ partial.finish(cerr); });
    need(!partial.handles(0,0),"incomplete union used as a witness");
    cout<<"PASS direct and conditional partition controls\n";
    return 0;
} catch (const exception& e) {
    cerr<<e.what()<<"\n";
    return 1;
}
