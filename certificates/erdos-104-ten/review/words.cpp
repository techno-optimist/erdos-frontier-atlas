// An alternative to order.cpp. Test the signed subsequence of each row
// directly against its full allowed six-letter words, in prefix order.
#include <array>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <vector>

using Mask = unsigned;
constexpr int MaxN = 25;
// Bit 0 first, with 1 denoting '+'.  ++--++ / +--++- and their negatives.
constexpr std::array<Mask,4> words = {51,25,12,38};

struct Clause {
    Mask members=0, negative=0, repeated=0, positive=0, prefix=0;
    int numPositive=0, used=0;

    bool read(int n) {
        bool triple = false;
        for (int k=0;k<6;k++) {
            int t;
            if (!(std::cin>>t) || t==0 || t>n || t < -n)
                throw std::runtime_error("bad label");
            Mask b = 1u << (std::abs(t)-1);
            if ((members&b) && bool(negative&b)!=(t<0))
                throw std::runtime_error("formal cancellation");
            if (repeated&b) triple=true;
            if (members&b) repeated|=b;
            members|=b;
            if (t<0) negative|=b;
        }
        return triple;
    }

    bool start(Mask assignment) {
        positive=(assignment^negative)&members;
        numPositive=__builtin_popcount(positive)+__builtin_popcount(positive&repeated);
        prefix=0;
        used=0;
        return numPositive>=2 && numPositive<=4;
    }

    Mask allowed() const {
        Mask ok=0;
        for (Mask w:words) {
            if (__builtin_popcount(w)!=numPositive) continue;
            if ((w&((1u<<used)-1))!=prefix) continue;
            Mask suffix=w>>used;
            Mask match=(suffix&1) ? positive : (members^positive);
            ok |= match & ~repeated;
            if ((suffix&3)==3 || (suffix&3)==0) ok |= match & repeated;
        }
        return ok;
    }

    void append(Mask b) {
        int length=(repeated&b)?2:1;
        if (positive&b) prefix |= ((1u<<length)-1)<<used;
        used+=length;
    }

    void pop(Mask b) {
        used-=(repeated&b)?2:1;
        prefix&=(1u<<used)-1;
    }
};

struct Search {
    int n,first;
    std::vector<Clause> rows;
    std::vector<int> incident[MaxN];
    Mask assignment;
    int path[MaxN];
    long long count=0;

    void recurse(int depth, Mask available) {
        if (!available) {
            ++count;
            std::cout<<"O";
            for (int j=0;j<n;++j) std::cout<<" "<<path[j];
            std::cout<<"\n";
            return;
        }
        Mask next=depth ? available : (1u<<first);
        for (auto &r:rows) {
            if (!(r.members&next)) continue;
            next &= ~r.members | r.allowed();
            if (!next) return;
        }
        while (next) {
            Mask b=next&-next;
            next-=b;
            int i=__builtin_ctz(b);
            path[depth]=(i+1)*((assignment&b)?1:-1);
            for (int j:incident[i]) rows[j].append(b);
            recurse(depth+1,available^b);
            for (int j:incident[i]) rows[j].pop(b);
        }
    }

    void run(int m) {
        rows.resize(m);
        bool triple=false;
        for (int j=0;j<m;++j) {
            triple |= rows[j].read(n);
            for (int i=0;i<n;++i) if (rows[j].members&(1u<<i)) incident[i].push_back(j);
        }
        if (triple) {
            std::cout<<"repeat\n";
            return;
        }
        Mask full=(1u<<n)-1;
        for (assignment=1u<<first;assignment<=full;++assignment) {
            if (!(assignment&(1u<<first))) continue;
            bool ok=true;
            for (auto &r:rows) if (!r.start(assignment)) {ok=false;break;}
            if (ok) recurse(0,full);
        }
        std::cout<<"total "<<count<<"\n";
    }
};

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    Search q;
    int m,f;
    if (!(std::cin>>q.n>>m>>f) || q.n<1 || q.n>MaxN || m<1 || f<1 || f>q.n) return 2;
    q.first=f-1;
    q.run(m);
}
