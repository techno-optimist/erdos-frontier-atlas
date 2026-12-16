// Inventory check for the pairs identified in brooms.md.
// Run only after checking the given gaps and conditional list.
#include "gap.hpp"
using namespace move1;
int main(int argc,char**argv)try{
    need(argc==3,"menu and checked gaps");
    ifstream src(argv[1]);string line;int count=0;
    while(getline(src,line)){
        istringstream row(line);int group,tag,num;
        need(bool(row>>group>>tag>>num),"metadata");
        Graph g;Mask x;
        while(row>>x)g.a.at(g.n++)=x;
        need(g.n>=14&&g.n<=16&&g.edges()==49,"inventory");
        int clique=0;
        for(int i=0;i<7;i++)clique+=pop(g.a[i]&below(i));
        for(int i=7;i<g.n;i++)need(g.a[i]<bit(7),"independent side");
        need(clique==20,"must be missing exactly one edge");
        ++count;
    }
    need(src.eof()&&count==412,"inventory size");
    Catalogue db(18);Gaps open(argv[2],false);
    int excluded=0,covered=0;
    for(int d=7;d<=10;d++){
        Graph t;
        for(int i=1;i<18;i++)t.add(i,i<=d?0:i-1);
        int i=db.id[18].at(shape(t,18)),all=0,yes=0;
        for(int j=0;j<cols;j++){
            auto&g=db.tree[16][j];
            int high=0;
            for(int x=0;x<16;x++)high=max(high,g.degree(x));
            if(high>=(18-d-2)/2)continue;
            ++all;yes+=!open.has(i,j);
        }
        cout<<d<<" "<<yes<<" of "<<all<<"\n";
        covered+=yes;excluded+=all;
    }
    cout<<covered<<" of "<<excluded<<"\n";
    need(excluded==4822,"broom count");
}catch(const exception&ex){cerr<<ex.what()<<endl;return 1;}
