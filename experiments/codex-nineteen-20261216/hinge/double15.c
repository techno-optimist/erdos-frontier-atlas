// Check the six double stars by removing two adjacent sets of spokes.
// A successful split must admit all five specified 13-tree continuations.
#define ARMS_LIBRARY
#include "arms13.c"
static Mask host[19], after[19];
static int tail(void){
    // A necessary condition from asking for the 13-star. Its center
    // has degree 12 exactly, since the path is also available.
    int start=-1;
    for(int i=0;i<19;i++) {
        int d=pop(after[i]);
        if(d>12 || (d==12 && start>=0))return 0;
        if(d==12)start=i;
    }
    if(start<0)return 0;
    int top=0;
    for(int i=0;i<19;i++) if(i!=start){
        int d=pop(after[i]&~BIT(start));
        if(d<=5)continue;
        if(d>10 || (top&BIT(d)))return 0;
        top|=BIT(d);
    }
    if(top!=1984)return 0;
    // Relabel the live support for the 13-tree checker.
    int id[19];
    n=0;
    for(int i=0;i<19;i++)if(after[i])id[i]=n++;
    if(n<13)return 0;
    full=BIT(n)-1;
    for(int i=0;i<19;i++)if(after[i]){
        Mask r=0;
        EACH(x,after[i])r|=BIT(id[first(x)]);
        g[id[i]]=original[id[i]]=r;
        degree[id[i]]=pop(r);
    }
    if(!arm_count(0))return 0;
    if(!arm_count(-1))return 1;
    int k=1;
    while(k<=3 && arm_count(k))++k;
    return k+1;
}
static int attempt(Mask keep,int v,Mask take) {
    memcpy(after,host,sizeof host);
    EACH(x,host[0]^keep)after[first(x)]^=1;
    after[0]=keep;
    EACH(x,take)after[first(x)]^=BIT(v);
    after[v]^=take;
    return tail();
}
static int find_double(int k) {
    int best=0;
    // Swap an entire neighborhood with the isolated vertex 0.
    // The caller checks that removing the star at 0 already works.
    EACH(choice,host[0]){
        int v=first(choice);
        if(pop(host[v])==k+1 && !(host[v]&~(host[0]|1u)))return 5;
    }
    // Leave k of the old spokes and use k new edges from v.
    // Their other ends must avoid every leaf still used by 0.
    EACH(choice,host[0]){
        int v=first(choice);
        if(pop(host[v])<k+1)continue;
        // With at least seven new leaves, try a high second hub, retaining
        // the five spokes to the other original high vertices.
        if(k>6 && v>6)continue;
        Mask required=k>6?(126^BIT(v)):0;
        if(required&~host[0])continue;
        Mask available=(host[0] & ~BIT(v)) & (k>6 ? ~127u : 126u);
        for(Mask piece=available;piece;piece=(piece-1)&available){
            Mask keep=required | piece;
            if(pop(keep)!=k)continue;
            Mask take=host[v]&(keep|~host[0])&~1u;
            if(pop(take)<k)continue;
            for(Mask subset=take;subset;subset=(subset-1)&take)if(pop(subset)==k){
                int score=attempt(keep,v,subset);
                if(score>best)best=score;
                if(best==5)return best;
            }
        }
    }
    return best;
}
static int accepts(int k){
    return find_double(k)==5 || find_double(13-k)==5;
}
static int wide_double(int k) {
    int best=0;
    // Leave k of the old spokes and use k new edges from v.
    // Their other ends must avoid every leaf still used by 0.
    EACH(choice,host[0]){
        int v=first(choice);
        if(pop(host[v])<k+1)continue;
        // Use up to one fewer high spoke than a complete center graph.
        if(v>6&&k>6)continue;
        Mask options=host[0]&~BIT(v);
        Mask high=options&126;
        if(v>6){
            if(pop(high)<k)continue;
            options=high;
        }else if(pop(high)<4)continue;
        for(Mask keep=options;keep;keep=(keep-1)&options){
            if(pop(keep)!=k||pop(keep&126)<4)continue;
            Mask take=host[v]&(keep|~host[0])&~1u;
            if(pop(take)<k)continue;
            for(Mask subset=take;subset;subset=(subset-1)&take)if(pop(subset)==k){
                int score=attempt(keep,v,subset);
                if(score>best)best=score;
                if(best==5)return best;
            }
        }
    }
    return best;
}
static int wide_accepts(int k){
    return wide_double(13-k)==5 || wide_double(k)==5;
}
void init_double(const char *path){
    FILE *keyfile=fopen(path,"r");
    need(keyfile!=NULL,"keys11.txt");
    catalogue();
    read_bank(keyfile);
    fclose(keyfile);
}
int judge(const unsigned *rows,int required,int wide){
    memcpy(host,rows,sizeof host);
    if(wide){
        for(int k=1;k<=6;k++)if((required&BIT(k)) && !wide_accepts(k))return 0;
        return 1;
    }
    for(int k=6;k>0;--k)if((required&BIT(k)) && !accepts(k))return 0;
    memcpy(after,host,sizeof host);
    EACH(x,host[0])after[first(x)]^=1;
    after[0]=0;
    return tail()==5;
}
#ifndef NO_MAIN
int main(int argc,char **argv){
    int wide=argc==3 && !strcmp(argv[2],"--wide");
    need(argc==2 || wide,"usage: keys11.txt [--wide]");
    init_double(argv[1]);
    while(scanf("%u",host)==1){
        need(pop(host[0])==14,"center");
        for(int i=1;i<19;i++)need(scanf("%u",host+i)==1,"row");
        for(int i=0;i<19;i++){
            need(!(host[i]&(BIT(i)|~(BIT(19)-1))),"row bits");
            EACH(x,host[i])need(host[first(x)]&BIT(i),"symmetry");
        }
        int twice=0;
        for(int i=0;i<19;i++)twice+=pop(host[i]);
        need(twice==112,"initial size");
        memcpy(after,host,sizeof host);
        EACH(x,host[0])after[first(x)]^=1;
        after[0]=0;
        if(!wide)need(tail()==5,"star check");
        unsigned flags=0;
        for(int k=1;k<=6;k++)if(wide?wide_accepts(k):accepts(k))flags|=BIT(k);
        printf("%u\n",flags);
        ++turn;
    }
    need(feof(stdin)&&turn>0,"input");
    return 0;
}
#endif
