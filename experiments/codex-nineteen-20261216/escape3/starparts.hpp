#pragma once
#include "twelve.hpp"
namespace move1 {

// Each row gives the whole partition into the largest tree, the next
// star and the remaining graph. Read edges by increasing larger endpoint
// and then increasing smaller endpoint.
template<class Visit>
void starparts(int n,const Catalogue& db,const string& name,Visit use) {
    need(n==16||n==18,"host order");
    need(db.tree[n-2][0].degree(0)==n-3,"star index");
    Graph root=half(n);root.erase(1,n==16?14:15);root.add(1,n);
    ifstream file(name);
    string line;
    int count=0;
    while(getline(file,line)){
        need(line.size()==size_t(n*n/4),"star record length");
        size_t pos=0;
        Graph a,b,g;
        for(int x=0;x<=n;x++)for(Mask m=root.a[x]&below(x);m;){
            int y=take(m),digit=line.at(pos++)-'0';
            need(0<=digit&&digit<=2,"star digit");
            (digit==1?a:digit==2?b:g).add(x,y);
        }
        need(pos==line.size()&&a.edges()==n-1&&b.edges()==n-3&&
             g.edges()==(n-4)*(n-4)/4,"star edge counts");
        int i=db.id[n].at(shape(a,n));
        need(db.id[n-2].at(shape(b,n-2))==0,"expected star");
        Arr order;
        use(i,g.sorted(order));++count;
    }
    need(file.eof(),"star list read");
    cerr<<"star partitions "<<count<<endl;
}
}
