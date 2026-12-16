#include "hosts.hpp"
using namespace odd;
int main() try {
    auto trees = catalogue();
    Bank good = {{"",Graph{}}};
    for (int k=3;k<=9;k+=2) {
        auto candidates = extend(good,k,N-(11-k)/2);
        good.clear();
        for (const auto& e : candidates) if (all_tuples(e.second,k,trees)) good.insert(e);
        std::cerr<<"order "<<k<<" accepted "<<good.size()<<'\n';
        if (k==7||k==9) {
            std::ofstream out("univ"+std::to_string(k)+".txt");
            for (const auto& e : good) {
                for (int i=0;i<12;i++) out << (i?" ":"") << e.second.nb[i];
                out << '\n';
            }
            need(out.good(),"output failure");
        }
    }
    need(good.size()==572,"lower census mismatch");
    return 0;
} catch(const std::exception& e) {
    std::cerr<<"Error: "<<e.what()<<'\n';
    return 1;
}
