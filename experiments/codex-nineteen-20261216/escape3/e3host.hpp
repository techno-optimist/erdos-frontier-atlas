#pragma once
// Reuse the previous gap reader and move verifier. At this stage
// keep the star column as an ordinary request.
#define root earlierRoot
#include "gap.hpp"
#undef root
namespace move1 {
Graph root(){
    Graph h=half(18);h.erase(1,15);h.add(1,18);return h;
}
struct EveryGap : Gaps {
    explicit EveryGap(const string& file):Gaps(file,false){}
};
}
#define Gaps EveryGap
#include "marks.hpp"
#undef Gaps
