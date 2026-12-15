// Exact smooth-gap audit for A327909. Each prime power contributes one
// integer weight to its multiples. See README.md for the separation bound.
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef uint64_t u64;
enum { BLOCK = 32768, CAP = 4096 };
typedef struct { u64 step, pos; unsigned char weight; } Strike;

static int is_prime(unsigned p) {
    for (unsigned d = 2; d*d <= p; ++d)
        if (p % d == 0) return 0;
    return 1;
}

static unsigned log_floor(u64 n) {
    unsigned b = 0;
    while (n >>= 1) ++b;
    return b;
}

// Return a nonzero bit in each byte that is >= cut (no cross-byte carries).
static inline u64 mask(u64 x, unsigned cut) {
    const u64 top = UINT64_C(0x8080808080808080);
    const u64 ones = UINT64_C(0x0101010101010101);
    if (cut == 128) return x & top;
    u64 high = (x & ~top) + ((128 - cut) & 127) * ones;
    return (cut >= 128 ? x & high : x | high) & top;
}

int main(int argc, char **argv) {
    if (argc != 4) return 2;
    u64 lo = strtoull(argv[1], NULL, 10), hi = strtoull(argv[2], NULL, 10);
    u64 bound = strtoull(argv[3], NULL, 10);
    if (!lo || lo > hi || hi >= (UINT64_C(1)<<44) ||
        bound < 1024 || bound > 4096) return 2;

    Strike strikes[CAP];
    unsigned n = 0;
    for (u64 p = 2; p <= bound; ++p) if (is_prime((unsigned)p)) {
        unsigned w = log_floor(p*p*p*p*p);
        for (u64 q = p; q <= hi; q *= p) {
            if (n == CAP) return 3;
            strikes[n++] = (Strike){q, ((lo+q-1)/q)*q, (unsigned char)w};
        }
    }
    u64 first = 0, prev = 0, left = 0, span = 0, count = 0;
    unsigned char score[BLOCK];
    for (u64 base = lo; base <= hi;) {
        unsigned b = log_floor(base), cut = 4*b;
        u64 end = UINT64_C(1) << (b+1);
        if (end > hi + 1) end = hi + 1;
        if (end > base + BLOCK) end = base + BLOCK;
        size_t len = (size_t)(end - base);
        memset(score, 0, len);
        for (unsigned i = 0; i < n; ++i) {
            u64 j = strikes[i].pos - base, step = strikes[i].step;
            unsigned char w = strikes[i].weight;
            for (; j < len; j += step) score[j] += w;
            strikes[i].pos = base + j;
        }
        for (size_t j = 0; j < len;) {
            if (j + 8 <= len && cut) {
                u64 word;
                memcpy(&word, score + j, 8);
                if (!mask(word, cut)) { j += 8; continue; }
            }
            size_t stop = j + 8 < len ? j + 8 : len;
            for (; j < stop; ++j) if (score[j] >= cut) {
                u64 m = base + j;
                if (!first) first = m;
                if (prev && m-prev > span) { span = m-prev; left = prev; }
                prev = m;
                ++count;
            }
        }
        base = end;
    }
    printf("%" PRIu64 " %" PRIu64 " %" PRIu64 " %" PRIu64 " %" PRIu64 "\n",
           count, first, prev, left, span);
    return 0;
}
