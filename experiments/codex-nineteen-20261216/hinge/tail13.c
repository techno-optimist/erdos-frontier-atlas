// Exhaustive classification of descending online 13,11,9,7,5,3 hosts.
// Build with a C11 compiler. Input keys11.txt on stdin, see TAIL13.md.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <limits.h>

_Static_assert(UINT_MAX==UINT32_MAX, "requires a 32-bit unsigned int");

typedef uint32_t Mask;
#define BIT(i) (UINT32_C(1) << (i))
#define EACH(x, bits) for (Mask x = (bits); x; x &= x-1)
static inline int first(Mask x) { return __builtin_ctz(x); }
static inline int pop(Mask x) { return __builtin_popcount(x); }
static void need(int ok, const char *msg) {
    if (!ok) { fprintf(stderr,"invalid %s\n",msg); exit(2); }
}

enum { MAXV=28, BANK=488, TYPES=1301, LIMIT=4096 };
typedef struct { int n, row[10]; } Host11;
static Host11 bank[BANK];
static int hex(char c) {
    if (c >= '0' && c <= '9') return c-'0';
    if (c >= 'a' && c <= 'f') return c-'a'+10;
    need(0, "hexadecimal digit");
    return 0;
}
static void read_bank(FILE *file) {
    char word[80], prev[80] = "";
    for (int k=0; k<BANK; ++k) {
        need(fscanf(file,"%79s", word)==1 && strlen(word)==34 &&
             !strncmp(word,"3ff",3) && strcmp(prev,word)<0, "bank key");
        strcpy(prev, word);
        Host11 *h = bank+k;
        int d[5] = {0};
        for (int s=5; s>=1; --s) for (int m=31; m; --m) if (pop(m)==s) {
            for (int j=hex(word[m+2]); j; --j) {
                need(h->n < 10, "bank order");
                h->row[h->n++] = m;
                EACH(b,m) ++d[first(b)];
            }
        }
        need(h->n>=7 && h->row[0]==31, "bank support");
        for (int i=0; i<5; ++i) need(d[i]==6-i, "bank margins");
    }
    need(fscanf(file,"%79s", word)==EOF, "bank length");
}

// Rooted words use 1 for opening, 0 for closing. Sort child words
// numerically, preserving each exact length (a word begins with 1).
static uint32_t rootword(const Mask *g, int v, Mask parent) {
    uint32_t child[12];
    int count=0;
    EACH(x,g[v] & ~parent) {
        uint32_t a = rootword(g, first(x), BIT(v));
        int j=count++;
        while (j && child[j-1]>a) { child[j]=child[j-1]; --j; }
        child[j]=a;
    }
    uint32_t a=1;
    for (int j=0; j<count; ++j) a=(a << (32-__builtin_clz(child[j]))) | child[j];
    return a<<1;
}

// g has order-1 edges on the declared support. Reject disconnected graphs.
static uint32_t shape(const Mask *g, Mask live) {
    Mask reach = live & -live, todo = reach;
    while (todo) {
        Mask add = g[first(todo)] & ~reach;
        todo=(todo & (todo-1)) | add;
        reach |= add;
    }
    if (reach!=live) return 0;
    while (pop(live)>2) {
        Mask smaller=0;
        EACH(x,live) {
            Mask p=g[first(x)] & live;
            if (p & (p-1)) smaller |= x & -x;
        }
        live=smaller;
    }
    uint32_t best=UINT32_MAX;
    EACH(x,live) {
        uint32_t w=rootword(g, first(x), 0);
        if (w<best) best=w;
    }
    return best;
}

// Regenerate the 13-tree catalogue by attaching one leaf everywhere.
typedef struct { Mask g[13]; } Tree;
static Tree lists[2][TYPES];
static uint32_t words[LIMIT];
static int hit[LIMIT], turn;
static int cell(uint32_t w) {
    unsigned i=(w*UINT32_C(2654435761))>>20;
    while (words[i] && words[i]!=w) i=(i+1)&(LIMIT-1);
    return (int)i;
}
static void catalogue(void) {
    int count=1;
    for (int v=1; v<13; ++v) {
        int next=0;
        memset(words,0,sizeof words);
        for (int j=0; j<count; ++j) for (int i=0; i<v; ++i) {
            Tree t=lists[(v-1)&1][j];
            t.g[i] |= BIT(v);
            t.g[v] |= BIT(i);
            uint32_t w=shape(t.g, BIT(v+1)-1);
            int p=cell(w);
            if (!words[p]) {
                need(next<TYPES, "catalogue capacity");
                lists[v&1][next++]=t;
                words[p]=w;
            }
        }
        count=next;
    }
    need(count==TYPES, "catalogue count");
}

static const char *tests[] = {
    "((()()())(()()())(()()()))",
    "((()())(()())(()())(()()))",
    "((()()()()())(()()()()()))",
    "(((()()()()))((()()()())))",
    "((()()()())(()()()())()())",
    "(((()()())(()()()))(()()))",
    "((()()()()()())(()()()()))",
    "(((()()()()()))((()()())))",
    "((()()()()())(()()())(()))",
    "((()()()())(()()())(()()))",
    "(((()()()))((()()()))()())",
    "(((()()()()()))(()()()()))",
    "(((()())(()())(()()))(()))",
    "((()()()()())(()())(()()))",
    "((()()())(()()())(())(()))",
    "((()()()())(()()()())(()))",
    "((()()())(()()())(()())())",
    "((()()()())(()())(()())())",
    "(((()()()()()()))((()())))",
    "(((()()))((()()))((()())))",
};
enum { FILTERS=sizeof tests/sizeof *tests };
typedef struct { uint32_t word; int need[13]; } Filter;
static Filter filter[FILTERS];
static void filters(void) {
    for (int j=0; j<FILTERS; ++j) {
        Mask g[13]={0};
        int stack[13], k=0, n=0;
        for (const char *s=tests[j]; *s; ++s) {
            if (*s=='(') {
                need(n<13 && (!n || k), "test length or root");
                if (k) {
                    g[n] |= BIT(stack[k-1]);
                    g[stack[k-1]] |= BIT(n);
                }
                stack[k++]=n++;
            } else need(*s==')' && --k>=0, "test close");
        }
        need(k==0 && n==13, "test size");
        for (int i=0; i<13; ++i) ++filter[j].need[pop(g[i])];
        uint32_t w=shape(g,BIT(13)-1);
        need(w && words[cell(w)]==w, "test word");
        filter[j].word=w;
    }
}

// For a fixed 13-host g embed every possible 11-host as a subgraph.
// Nonzero target requests just one 13-tree with a degree-multiset filter.
// A zero target records the complete set of distinct complement shapes.
static int n, degree[MAXV], center[5], remain[13], found;
static Mask g[MAXV], original[MAXV], full, eligible[32], edges[32];
static uint32_t target;
static int record(Mask live, Mask unused) {
    if (pop(live)!=13) return 0;
    if (target) {
        int left[13];
        memcpy(left, remain, sizeof left);
        EACH(x,unused) if (--left[degree[first(x)]]<0) return 0;
    }
    uint32_t w=shape(g,live);
    if (target) return w==target;
    if (!w) return 0;
    const int p=cell(w);
    need(words[p]==w, "unrecognized tree");
    if (hit[p]!=turn) { hit[p]=turn; ++found; }
    return found==TYPES;
}
static int lows(const Host11 *h, int index, Mask free, Mask live, int last) {
    if (index==h->n) return record(live,free);
    const int m=h->row[index];
    Mask choices=free & eligible[m];
    if (index && h->row[index-1]==m) choices &= ~(BIT(last+1)-1);
    const int loss=pop(m);
    EACH(x,choices) {
        int v=first(x), d=degree[v]-loss;
        if (target && !remain[d]) continue;
#ifndef NO_TWINS
        if (v>6 && original[v]==original[v-1] && (free & BIT(v-1))) continue;
#endif
        if (target) --remain[d];
        g[v] ^= edges[m];
        EACH(y,m) g[center[first(y)]] ^= BIT(v);
        int done=lows(h,index+1,free ^ BIT(v),d ? live : live ^ BIT(v),v);
        EACH(y,m) g[center[first(y)]] ^= BIT(v);
        g[v] ^= edges[m];
        if (target) ++remain[d];
        if (done) return 1;
    }
    return 0;
}
static int roots(int k, Mask available, Mask used, Mask live) {
    if (k<5) {
        EACH(x,available) {
            int v=first(x), d=degree[v]-(10-k);
            if (d<0 || (target && !remain[d])) continue;
#ifndef NO_TWINS
            if (v>6 && original[v]==original[v-1] && (available & BIT(v-1))) continue;
#endif
            if (target) --remain[d];
            center[k]=v;
            int done=roots(k+1,available & g[v],used | BIT(v),d ? live : live ^ BIT(v));
            if (target) ++remain[d];
            if (done) return 1;
        }
        return 0;
    }
    for (int i=0; i<5; ++i) g[center[i]] ^= used ^ BIT(center[i]);
    eligible[0]=full ^ used;
    for (int m=1; m<32; ++m) {
        int v=center[first(m)];
        eligible[m]=eligible[m & (m-1)] & g[v];
        edges[m]=edges[m & (m-1)] | BIT(v);
    }
    int done=0;
    for (int j=0; j<BANK && !done; ++j) {
        const Host11 *h=bank+j;
        if (h->n>n-5) continue;
        done=lows(h,0,full ^ used,live,-1);
    }
    for (int i=0; i<5; ++i) g[center[i]] ^= used ^ BIT(center[i]);
    return done;
}

static int counts[FILTERS+2], win[MAXV], cores[2];
static void emit(void) {
    char digit[]="0123456789abcdef";
    int c[64]={0}, flags=0, bit=1;
    for (int i=0; i<6; ++i) for (int j=i+1; j<6; ++j) {
        if (g[i] & BIT(j)) flags |= bit;
        bit *= 2;
    }
    for (int v=6; v<n; ++v) ++c[g[v]];
    printf("%04x",flags);
    for (int m=1; m<64; ++m) putchar(digit[c[m]]);
    putchar('\n');
}
static void solve(void) {
    ++counts[0];
    full=BIT(n)-1;
    memcpy(g, original, n*sizeof(Mask));
    for (int i=0; i<n; ++i) degree[i]=pop(g[i]);
    for (int i=0; i<FILTERS; ++i) {
        target=filter[i].word;
        memcpy(remain, filter[i].need, sizeof remain);
        remain[0]=n-13;
        if (!roots(0,full,0,full)) return;
        ++counts[i+1];
    }
    target=0;
    ++turn;
    found=0;
    if (!roots(0,full,0,full)) return;
    need(found==TYPES && !memcmp(g,original,n*sizeof(Mask)), "winning replay");
    ++counts[FILTERS+1];
    ++win[n];
    ++cores[(g[0]>>5)&1];
    emit();
}

// Enumerate extensions by one 12-star. The path forces the first
// five centers to form a clique. The subdivided 6-star forces a common low.
static void extend(const Host11 *h, int idx, int left) {
    int start=n;
    if (idx==h->n) {
        while (left--) original[n++]=1;
        for (int i=0; i<6; ++i) original[i]&=63;
        for (int v=6; v<n; ++v) EACH(x,original[v]) original[first(x)] |= BIT(v);
        solve();
        n=start;
        return;
    }
    const int m=h->row[idx];
    int count=1;
    while (idx+count<h->n && h->row[idx+count]==m) ++count;
    for (int a=(m==31); a<=count && a<=left; ++a) {
        for (int j=0; j<count; ++j) original[n++]=(m<<1)+(j<a);
        extend(h,idx+count,left-a);
        n=start;
    }
}
// Count all extensions before requiring the clique and common neighbor.
static int star_count(const Host11 *h) {
    int ways[13]={1};
    for (int i=0; i<h->n;) {
        int j=i+1;
        while (j<h->n && h->row[j]==h->row[i]) ++j;
        for (int b=12; b>0; --b)
            for (int k=1; k<=j-i && k<=b; ++k) ways[b]+=ways[b-k];
        i=j;
    }
    int count=0;
    for (int inner=0; inner<32; ++inner)
        for (int b=12-pop(inner); b>=0; --b) count+=ways[b];
    return count;
}
int main(void) {
    catalogue();
    filters();
    read_bank(stdin);
    int star=0;
    for (int k=0; k<BANK; ++k) star+=star_count(bank+k);
    need(star==3764419, "star count");
    fprintf(stderr,"star %d\n",star);
    for (int k=0; k<BANK; ++k) for (int a=0; a<2; ++a) {
        for (int i=0; i<6; ++i) original[i]=63 ^ BIT(i);
        if (!a) { original[0] ^= BIT(5); original[5] ^= BIT(0); }
        n=6;
        extend(bank+k,0,8-a);
    }
    fprintf(stderr,"filters");
    for (int j=0; j<FILTERS+2; ++j) fprintf(stderr," %d",counts[j]);
    fprintf(stderr,"\ncores %d %d\n",cores[0],cores[1]);
    for (int j=0; j<MAXV; ++j) if (win[j]) fprintf(stderr,"size %d count %d\n",j,win[j]);
    static const int expected[]={116252,26436,8309,3160,2014,1593,1339,1268,
        1162,1152,1152,1136,1051,982,928,923,908,908,908,702,546,44};
    need(sizeof counts==sizeof expected && !memcmp(counts,expected,sizeof counts),
         "filter counts");
    need(cores[1]==44 && win[15]==28 && win[16]==16, "support counts");
    return 0;
}
