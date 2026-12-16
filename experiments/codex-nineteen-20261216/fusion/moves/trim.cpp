// Optional discovery program. The independent proof only needs choices.txt.
#include <algorithm>
#include <array>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
using Row = array<int,4>;
using Sig = array<int,7>;
struct Tree{
    int p[7]={0,1,2,3,4,5,6};
    int root(int i){while(i!=p[i])i=p[i];return i;}
    bool join(int mask){
        int base=0;
        while(mask){
            int i=root(__builtin_ctz(mask)+1);
            if(!base) base=i;
            else if(base==i)return false;
            else p[i]=base;
            mask&=mask-1;
        }
        return true;
    }
};
struct State{
   Tree f[3];
   int b=0,c=0;
};
vector<Row> possible[7];
Row rows[7];
map<Sig,int> ids;
int code[7][7][64][64];
int indexof(Sig a){
    sort(a.begin(),a.end());
    int j=ids.size()+1;
    return ids.emplace(a,j).first->second;
}
void prepare(){
    Sig full={0,1,3,7,15,31,63};
    for(int j=1;j<=6;j++){
        int J=full[j];
        // A, B, C and all smaller trees together. A must touch each row.
        for(int a=1;a<=J;a++)
          for(int b=0;b<=J;b++)if(!(a&b))
            for(int c=0;c<=J;c++)if(!(c&(a|b)))
                possible[j].push_back({a,b,c,J^(a|b|c)});
        for(int y=1;y<J;y++){
            for(int i=2;i<j;i++){
                int I=full[i];
                for(int x=1;x<I;x++){
                    if((x&y)||(x|y)==I||(x|y)==J||(J^y)==I)continue;
                    auto m=full;m[0]=x|y;m[i]^=x;m[j]^=y;
                    code[i][j][x][y]=indexof(m);
                }
            }
        }
    }
}
long long hist[1024]={};
int take[1024]={};
// The return value is zero when no selected signature works.
int option(int j){
    auto q=rows[j];
    for(int i=2;i<j;i++){
        auto r=rows[i];
        for(int u=0;u<4;u++)for(int v=0;v<4;v++)if(u!=v){
          int id=code[i][j][r[u]][q[v]];
          if(take[id])return id;
        }
    }
    return 0;
}
long long counts[7];
bool fail(int j=1, State st={}){
    if(j>6)return true;
    for(auto row:possible[j]){
        if(!row[1]&&st.b>=2)continue;
        if(!row[2]&&st.c>=4)continue;
        State s=st;
        if(!s.f[0].join(row[0])||!s.f[1].join(row[1])||!s.f[2].join(row[2]))continue;
        rows[j]=row;int id=option(j);
        if(id){hist[id]++;continue;}
        counts[j]++;
        s.b+=!row[1];s.c+=!row[2];
        if(fail(j+1,s))return true;
    }
    return false;
}
int main(){
    prepare();
    if(ids.size()>=1024)return 1;
    for(auto [a,id]:ids)take[id]=1;
    if(fail()){cerr<<"Failed"<<endl;return 1;}
    // Discard unused signatures and then try deleting least-used ones first.
    vector<int> order;
    for(auto [a,id]:ids)if(take[id]&&hist[id])order.push_back(id);else take[id]=0;
    cerr<<ids.size()<<" initial, "<<order.size()<<" active ";
    for(int i=1;i<=6;i++)cerr<<counts[i]<<" ";
    cerr<<endl;
    stable_sort(order.begin(),order.end(),[](int l,int r){return hist[l]<hist[r];});
    int size=order.size();
    for(int id:order){
        take[id]=0;
        if(fail())take[id]=1;else --size;
    }
    cerr<<size<<" retained\n";
    for(auto [a,id]:ids)if(take[id]){
        for(int i=0;i<=6;i++)cout<<(i?" ":"")<<a[i];
        cout<<'\n';
    }
}
