// One bit per pair of top shapes. Padding rows and bits stay zero.
#pragma once
#include <algorithm>
#include <cstdint>
#include <numeric>
#include <stdexcept>
#include <vector>

namespace products {
using Word=uint64_t;
using Words=std::vector<Word>;
inline bool has(const Words& b,int i) { return (b[i/64]>>(i%64))&1; }
inline void mark(Words& b,int i) { b[i/64]|=Word(1)<<(i%64); }

class Grid {
    int rows,cols,width;
    Words data;
    std::vector<int> left;
    Word open;
    Word last() const { return cols%64 ? (Word(1)<<(cols%64))-1 : ~Word(0); }

    // Swap successively smaller off-diagonal squares in a 64 x 64 tile.
    static void turn(Word *tile) {
        Word mask=0xffffffffULL;
        for (int step=32;step;step>>=1,mask^=mask<<step)
            for (int base=0;base<64;base+=2*step)
                for (int i=base;i<base+step;++i) {
                    Word move=((tile[i]>>step)^tile[i+step])&mask;
                    tile[i]^=move<<step;
                    tile[i+step]^=move;
                }
    }
public:
    Grid(int a,int b):rows(a),cols(b),width((b+63)/64),
        data(((a+63)/64)*64*width),left(a,b),open(Word(a)*b) {}

    Word missing() const { return open; }
    int height() const { return rows; }
    int count() const { return width; }
    int full_rows() const { return std::count(left.begin(),left.end(),0); }
    int full_cols() const {
        Words common(width,~Word(0));
        for (int i=0;i<rows;++i)
            for (int j=0;j<width;++j) common[j]&=data[i*width+j];
        int result=0;
        for (Word w:common) result+=__builtin_popcountll(w);
        return result;
    }
    bool active(int i) const { return left.at(i)>0; }
    bool missing(int i,int j) const { return !(data[i*width+j/64]>>(j%64)&1); }
    void ask(int i, Words& need) const {
        if (!active(i)) return;
        for (int j=0;j<width;++j) need[j]|=~data[i*width+j];
        need.back()&=last();
    }
    // If no new cell is marked, the caller can omit the row from the stream.
    bool add(int i,const Words& mask) {
        if (!active(i)) return false;
        int extra=0;
        Word *p=data.data()+i*width;
        for (int j=0;j<width;++j) {
            extra+=__builtin_popcountll(mask[j]&~p[j]);
            p[j]|=mask[j];
        }
        left[i]-=extra;
        open-=extra;
        return extra>0;
    }

    // Changing orientation lets either tree play the role of the first
    // choice without allocating a second copy of the entire matrix.
    void flip() {
        int h=(rows+63)/64;
        Words tmp(64*std::max(h,width));
        for (int x=0;x<h;++x) {
            Word *a=data.data()+64*width*x;
            for (int y=0;y<width;++y) for (int i=0;i<64;++i) tmp[64*y+i]=a[width*i+y];
            for (int y=0;y<width;++y) turn(&tmp[64*y]);
            std::copy_n(tmp.begin(),width*64,a);
        }
        // The blocks are internally transposed. Permute whole blocks in cycles.
        std::vector<char> visited(h*width);
        for (int i=0;i<h*width;++i) if (!visited[i]) {
            std::copy_n(&data[i*64],64,tmp.begin());
            int t=i;
            for (;;) {
                visited[t]=1;
                int from=(t%h)*width+t/h;
                if (from==i) {
                    std::copy_n(tmp.begin(),64,&data[64*t]);
                    break;
                }
                std::copy_n(&data[64*from],64,&data[64*t]);
                t=from;
            }
        }
        for (int y=0;y<width;++y) {
            Word *a=data.data()+64*h*y;
            for (int x=0;x<h;++x) for (int i=0;i<64;++i) tmp[h*i+x]=a[64*x+i];
            std::copy_n(tmp.begin(),h*64,a);
        }
        std::swap(rows,cols);
        width=h;
        left.assign(rows,cols);
        Word total=0;
        for (int i=0;i<rows;++i) {
            const Word *a=data.data()+i*width;
            if (a[width-1]&~last()) throw std::runtime_error("padding");
            for (int j=0;j<width;++j) left[i]-=__builtin_popcountll(a[j]);
            total+=left[i];
        }
        if (total!=open) throw std::runtime_error("transpose count");
    }
};
}
