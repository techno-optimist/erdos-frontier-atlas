// Reuse the exact 11-host embedding test on explicit 42-edge graphs.
// There is no need to filter on any preselected 13-tree.
#define main classify13
#include "tail13.c"
#undef main

static int total[LIMIT];
int main(int argc,char **argv){
    need(argc==2,"usage: give path to keys11.txt");
    FILE *keyfile=fopen(argv[1],"r");
    need(keyfile!=NULL,"keys11.txt");
    catalogue();
    read_bank(keyfile);
    fclose(keyfile);
    while(scanf("%d",&n)==1){
        need(n>=13 && n<=19,"support");
        full=BIT(n)-1;
        int twice=0;
        for(int i=0;i<n;i++){
            unsigned r;
            need(scanf("%u",&r)==1 && r && !(r&BIT(i)) && !(r&~full),"mask");
            degree[i]=pop(r);
            g[i]=original[i]=r;
            twice+=degree[i];
        }
        need(twice==84,"edges");
        for(int i=0;i<n;i++)EACH(x,g[i])need(g[first(x)]&BIT(i),"symmetry");
        ++turn;
        found=0;
        target=0;
        roots(0,full,0,full);
        need(!memcmp(g,original,n*sizeof(Mask)), "replay");
        for(int i=0;i<LIMIT;i++) if(hit[i]==turn) total[i]++;
    }
    need(feof(stdin) && turn>0,"input");
    int count=0;
    for(int i=0;i<TYPES;i++){
        Mask *tree=lists[0][i].g;
        int leaves=0, maximum=0;
        for(int j=0;j<13;j++){
            int a=pop(tree[j]);
            leaves+=a==1;
            if(a>maximum)maximum=a;
        }
        uint32_t w=shape(tree,BIT(13)-1);
        int p=cell(w);
        need(w && words[p]==w,"identity");
        count+=total[p]==turn;
        printf("%d %d %d %u",total[p],leaves,maximum,w);
        for(int j=0;j<13;j++)printf(" %u",tree[j]);
        putchar('\n');
    }
    fprintf(stderr,"%d common requests on %d remainders\n",count,turn);
    return 0;
}
