// Reuse the exact 11-host embedding test on explicit 42-edge graphs.
// Check the star on 13-k vertices with k different edges subdivided.
#define main classify13
#include "tail13.c"
#undef main

static int arm_count(int k){
    Mask t[13]={0};
    if(k==-1){
        for(int i=1;i<=12;i++){
            t[i]|=BIT(i-1);
            t[i-1]|=BIT(i);
        }
    } else for(int i=1;i<=12-k;i++){
        t[0]|=BIT(i);
        t[i]|=BIT(0);
        if(i<=k){
            int j=12-k+i;
            t[j]|=BIT(i);
            t[i]|=BIT(j);
        }
    }
    memset(remain,0,sizeof remain);
    for(int i=0;i<13;i++)++remain[pop(t[i])];
    remain[0]=n-13;
    target=shape(t,BIT(13)-1);
    need(target && words[cell(target)]==target,"subdivided star");
    int ok=roots(0,full,0,full);
    need(!memcmp(g,original,n*sizeof(Mask)), "replay");
    return ok;
}
#ifndef ARMS_LIBRARY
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
        int k=1;
        while(k<=3 && arm_count(k))++k;
        printf("%d\n",k-1);
        ++turn;
    }
    need(feof(stdin) && turn>0,"input");
    return 0;
}
#endif
