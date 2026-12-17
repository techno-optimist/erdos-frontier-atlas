// Combine a placement of a 19-tree with rectangles in the chosen odd host.
// The 13-hosts marked U are prerequisites from the verified parity certificate.
#define PARITY_LIBRARY
#include "replay.cpp"
#include <bitset>
#include <ctime>
#include <unordered_map>

using Choices=bitset<7741>;
using Ids=vector<int>;
struct Cell {
    int row, column;
    Choices have;
};
const vector<string> signatures={
    "0177b","0335f","0337d","0357b","03779","1127f","1136f","1137e",
    "1167b","1177a","1235f","1237d","1257b","12779","1334f","1335e",
    "1336d","1337c","1347b","1356b","1357a","13679","13778"
};

Graph root(int move) {
    Graph g;
    for(int i=0;i<19;i++)for(int j=i+1;j<19;j++)if(i+j>=18)g.add(i,j);
    if(move) {
        g.erase(1,18);
        g.add(1,move);
    }
    need(g.edges()==90,"upper size");
    return g;
}
Graph odd(const string& word) {
    Graph g;
    for(int i=0;i<13;i++)for(int j=i+1;j<13;j++)if(i+j<17)g.add(i,j);
    for(int r=0;r<5;r++) {
        int mask=stoi(word.substr(r,1),nullptr,16);
        for(int j=0;j<4;j++)if(mask&bit(j))g.add(j,17-r);
    }
    need(g.edges()==72,"odd size");
    Arr p;
    return g.sorted(p);
}
Graph difference(const Graph& base,const Graph& child,const Arr& image) {
    Graph h=base;Mask used=0;
    for(int i=0;i<child.n;i++) {
        int x=image[i];
        need(x>=0&&x<h.n&&!(used&bit(x)),"invalid injection");
        used|=bit(x);
        for(Mask m=child.a[i]&below(i);m;) {
            int y=image[take(m)];
            need(h.a[x]&bit(y),"missing edge");
            h.erase(x,y);
        }
    }
    return h;
}

struct Work {
    Catalogue db{19};
    vector<Cell> cells;
    vector<Graph> low, hosts;
    vector<bool> universal;
    vector<unordered_map<int,Ids>> ids;
    int complete=0;
    void read(istream& input) {
        int i,j;set<pair<int,int>> unique;
        while(input>>i) {
            need(bool(input>>j),"incomplete pair");
            need(i>=0&&i<int(db.tree[19].size())&&j>=0&&j<int(db.tree[17].size()),"index");
            need(unique.emplace(i,j).second,"duplicate pair");
            cells.push_back({i,j,{}});
        }
        need(input.eof()&&!cells.empty(),"invalid pair list");
    }
    void prepare(const string& dir) {
        for(string name:{"hosts15.txt","extra17.txt"}) {
            ifstream input(dir+"/"+name);
            string line;
            while(getline(input,line))if(line.substr(0,3)=="13 ") {
                istringstream s(line.substr(5));Graph g;Mask mask;
                while(s>>mask)g.a.at(g.n++)=mask;
                need(g.edges()==42,"order-13 host");
                Arr p;
                low.push_back(g.sorted(p));
                universal.push_back(line[3]=='U');
            }
            need(input.eof(),"lower list");
        }
        need(low.size()==1209,"lower host count");
        vector<bool> wanted(db.tree[19].size());
        for(const auto& cell:cells)wanted[cell.row]=true;
        for(const auto& word:signatures) {
            hosts.push_back(odd(word));ids.emplace_back();
            auto& middle=hosts.back();
            vector<bool> reached(wanted.size());
            for(int d:{0,16,15}) {
                auto h=root(d);
                auto offer=[&](int t,const Arr& image) {
                    if(!wanted[t]||reached[t])return;
                    auto tree=difference(h,middle,image);
                    need(db.id[19].at(shape(tree,19))==t,"first tree");
                    reached[t]=true;
                };
                Embeddings(h,middle,19,db,offer).run();
            }
            for(int i=0;i<int(cells.size());i++)
                if(reached[cells[i].row])ids.back()[cells[i].column].push_back(i);
        }
    }
    bool visit(int z,const Graph& g,const Ids& children,Choices& lower,bool& ready) {
        const Graph& h=hosts.at(z);
        auto& targets=ids.at(z);
        if(targets.empty())return false;
        Ids active;
        auto accept=[&](int t,const Arr& image) {
            auto it=targets.find(t);
            if(it==targets.end())return;
            auto tree=difference(h,g,image);
            need(db.id[17].at(shape(tree,17))==t,"second tree");
            active.insert(active.end(),it->second.begin(),it->second.end());
        };
        Embeddings(h,g,17,db,accept).run();
        if(active.empty())return false;
        if(!ready) {
            for(int j:children) {
                const auto& destination=low.at(j);
                need(universal.at(j),"unverified lower host");
                auto collect=[&](int t,const Arr& image) {
                    if(lower[t])return;
                    auto tree=difference(g,destination,image);
                    need(db.id[15].at(shape(tree,15))==t,"third tree");
                    lower.set(t);
                };
                Embeddings(g,destination,15,db,collect).run();
            }
            ready=true;
        }
        bool gain=false;
        for(int i:active) {
            auto& b=cells[i].have;
            if((lower&~b).none())continue;
            b|=lower;gain=true;
            if(b.all())++complete;
        }
        return gain;
    }
    void run(const string& dir,bool search,istream& source) {
        ifstream rectangles(dir+"/rectangles.txt");
        map<int,Ids> schedule;
        if(!search) {
            int line,z;
            while(source>>line) {
                need(bool(source>>z),"truncated schedule");
                schedule[line].push_back(z);
            }
            need(source.eof(),"schedule");
        }
        string text;int line=0,used=0;
        while(getline(rectangles,text)) {
            ++line;
            if(!search&&!schedule.count(line))continue;
            if(text.find(':')==string::npos)continue;
            string token;istringstream row(text);Graph g;
            while(row>>token&&token!=":")g.a.at(g.n++)=number(token);
            if(g.edges()!=56)continue;
            Ids children;
            while(row>>token)children.push_back(number(token));
            Choices lower;
            bool ready=false;
            auto attempt=[&](int z){
                if(visit(z,g,children,lower,ready)) {
                    if(search) cout<<line<<" "<<z<<"\n";
                    ++used;
                }
            };
            if(search)for(int z=0;z<int(hosts.size());z++)attempt(z);
            else for(int z:schedule.at(line))attempt(z);
            if(complete==int(cells.size()))break;
            if(search&&line%1000==0)
                cerr<<line<<" complete "<<complete<<" used "<<used<<" t "<<double(clock())/CLOCKS_PER_SEC<<endl;
        }
        need(complete==int(cells.size()),"open pair");
        cerr<<"PASS "<<complete<<" pairs, "<<used<<" steps t "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
};
int main(int argc,char**argv)try {
    need(argc==4,"certificate directory, pairs, schedule or --search");
    Work w;
    ifstream pairs(argv[2]);
    w.read(pairs);
    w.prepare(argv[1]);
    bool search=string(argv[3])=="--search";
    ifstream steps;
    if(!search)steps.open(argv[3]);
    w.run(argv[1],search,steps);
} catch(const exception& e) {
    cerr<<"Rejected "<<e.what()<<endl;
    return 1;
}
