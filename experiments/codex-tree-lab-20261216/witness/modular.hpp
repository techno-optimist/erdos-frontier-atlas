// Optional exact convolution of the stored integer rows. Each modulus has
// a certified root of order 2^30. Primality is not required.
namespace modular {
static_assert(bits == 108);
constexpr Rank p = 9223371984241426433ULL;
constexpr Rank q = 9223371941291753473ULL;
constexpr Rank r = 9223371919816916993ULL;
constexpr Rank s = 9223371877940985857ULL;
constexpr Rank inv_pqr_s = 6550566255587053206ULL;
constexpr Rank inv_p_q = 7148113254286360579ULL;
constexpr Rank inv_pq_r = 5649315300107609276ULL;

template<Rank mod, Rank root>
struct Ring {
    static_assert(mod > (Rank(1)<<62) && mod < (Rank(1)<<63));
    static_assert(mod % (Rank(1)<<30) == 1 && root < mod);
    static constexpr Rank R = (Word(1)<<64) % mod;
    static constexpr Rank R2 = Word(R)*R % mod;
    static constexpr Rank negative_inverse() {
        Rank x = 1;
        for (int i = 0; i < 6; ++i) x *= Rank(2)-mod*x;
        return -x;
    }

    // Montgomery multiplication with radix 2^64.
    static Rank times(Rank a, Rank b) {
        Word t = Word(a)*b;
        Rank k = Rank(t)*negative_inverse();
        Rank u = Rank((t+Word(k)*mod)>>64);
        return u >= mod ? u-mod : u;
    }
    static Rank encode(Rank x) { return times(x, R2); }
    static Rank add(Rank x, Rank y) { return x+y >= mod ? x+y-mod : x+y; }
    static Rank sub(Rank x, Rank y) { return x >= y ? x-y : x+(mod-y); }

    static Rank power(Rank x, Rank n) {
        Rank a = 1;
        while (n) {
            if (n&1) a = Word(a)*x % mod;
            x = Word(x)*x % mod;
            n >>= 1;
        }
        return a;
    }

    static void verify() {
        need(negative_inverse()*mod == Rank(-1), "Montgomery inverse");
        need(power(root,Rank(1)<<29) == mod-1, "order certificate");
        need(times(encode(root),1) == root, "residue encoding");
    }

    static void transform(std::vector<Rank>& x, bool inverse) {
        std::size_t n = x.size();
        // Forward DIF gives bit-reversed output. Inverse DIT accepts it
        // in that order. The inverse scale is applied after the transform.
        for (std::size_t len = inverse ? 2 : n; len >= 2 && len <= n;
             len = inverse ? len*2 : len/2) {
            Rank stride = (Rank(1)<<30)/len;
            Rank step = encode(power(root, inverse ? (Rank(1)<<30)-stride : stride));
            std::size_t h = len/2;
            std::vector<Rank> powers(h);
            powers[0] = R;
            for (std::size_t j = 1; j < h; ++j)
                powers[j] = times(powers[j-1],step);
            for (std::size_t i = 0; i < n; i += len)
                for (std::size_t j = 0; j < h; ++j) {
                    Rank a = x[i+j], b = x[i+j+h];
                    if (inverse) {
                        Rank y = times(b,powers[j]);
                        x[i+j] = add(a,y);
                        x[i+j+h] = sub(a,y);
                    } else {
                        x[i+j] = add(a,b);
                        x[i+j+h] = times(sub(a,b),powers[j]);
                    }
                }
        }
    }

    static std::vector<Rank> conv(const Law& a, const Law& b, Rank n) {
        auto forward = [=](const Law& x) {
            std::vector<Rank> z(n);
            for (std::size_t i = 0; i < x.mass.size(); ++i)
                z[i] = encode(x.mass[i]%mod);
            transform(z, false);
            return z;
        };
        auto x = forward(a);
        if (&a == &b) {
            for (auto& v : x) v = times(v,v);
        } else {
            auto y = forward(b);
            for (std::size_t j = 0; j < n; ++j) x[j] = times(x[j],y[j]);
        }
        transform(x, true);
        // Each modulus is 1 mod n, so n^(-1) = mod - (mod-1)/n.
        Rank scale = mod-(mod-1)/n;
        need(Word(scale)*n % mod == 1, "inverse scale");
        for (auto& v : x) v = times(v,scale); // decode and divide by n
        return x;
    }
};

using First = Ring<p,6008705669855818705ULL>;
using Second = Ring<q,6701488886304400843ULL>;
using Third = Ring<r,74945880821193227ULL>;
using Fourth = Ring<s,6869677470223111746ULL>;

void verify() {
    First::verify();
    Second::verify();
    Third::verify();
    Fourth::verify();
    need(Word(p)*inv_p_q%q == 1, "CRT modulus 2");
    need((Word(p)*q%r)*inv_pq_r%r == 1, "CRT modulus 3");
    need(((Word(p)*q%s)*r%s)*inv_pqr_s%s == 1, "CRT modulus 4");
}

// Use mixed-radix digits to recover floor(c/2^108). Split the final
// product at bit 64 so that no addition exceeds 128 bits.
Word recover(Rank a, Rank b, Rank c, Rank d) {
    Rank e = Word(Second::sub(b,a%q))*inv_p_q%q;
    Word low = a + Word(p)*e;
    Rank f = Word(Third::sub(c,low%r))*inv_pq_r%r;
    constexpr Word mult = Word(p)*q;
    Word z = Rank(low) + Word(Rank(mult))*f;
    Word high = (low>>64) + (mult>>64)*f + (z>>64);
    Rank prev = ((high%s)*((Word(1)<<64)%s)+Rank(z))%s;
    Rank g = Word(Fourth::sub(d,prev))*inv_pqr_s%s;
    Word w = f+Word(r)*g;
    // Recover low + mult*w by schoolbook multiplication in base 2^64.
    Word z0 = Rank(low)+Word(Rank(mult))*Rank(w);
    Word z1 = (low>>64)+(z0>>64)+(mult>>64)*Rank(w)+Word(Rank(mult))*(w>>64);
    Word z2 = (z1>>64)+(mult>>64)*(w>>64);
    need(z2 <= (Word(1)<<(2*bits-128)), "CRT reconstruction");
    return (z2<<(128-bits)) + (Rank(z1)>>(bits-64));
}

Law convolution(const Law& a, const Law& b) {
    Rank len = a.mass.size()+b.mass.size()-1;
    Rank n = 1;
    while (n < len) n *= 2;
    need(n <= (Rank(1)<<30), "transform length");
    auto x = First::conv(a,b,n);
    auto y = Second::conv(a,b,n);
    auto z = Third::conv(a,b,n);
    auto w = Fourth::conv(a,b,n);
    Law out{a.start+b.start, {}, a.error+b.error+1};
    out.mass.reserve(len);
    for (Rank j = 0; j < len; ++j) out.mass.push_back(recover(x[j],y[j],z[j],w[j]));
    out.trim();
    return out;
}
} // namespace modular
