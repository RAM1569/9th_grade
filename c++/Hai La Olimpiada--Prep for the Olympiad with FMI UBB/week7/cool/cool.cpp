#include <fstream>
using namespace std;
ifstream fin("cool.in");
ofstream fout("cool.out");
int main(){
    int x[1000],p,n,k;
    fin>>p;
    fin>>n>>k;
    for(int i=0; i<=n; i++)
        fin>>x[i];
    if(p==1)
    {
        
       bool sortat;
        do
        {
            sortat=true;
            for(int i=0; i<=k-2; i++)
                if(x[i]>x[i+1])
                {
                    int aux=x[i];
                    x[i]=x[i+1];
                    x[i+1]=aux;
                    sortat=false;
                }
        } while (!sortat);
        int ok=1;
        for(int i=0; i<=k-1; i++)
            if((x[i]+1)!=x[i+1])
                ok=0;
        if(ok==1)
        {
            int maxe=0;
            for(int i=0; i<=k-1; i++)
                if(x[i]>maxe)
                    maxe=x[i];
            fout<<maxe;
        }
        else {
            int fr[10]={0};
            int cont=0;
            int max=0;
            for(int d=0; d<=k-1; d++)
                fr[x[d]]++;
            for(int i=0; i<=k-1; i++)
                    if(max<x[i])
                        max=x[i];
                for(int i=0; i<=k-1; i++)
                    if(fr[x[i]]==1)
                    cont++;
            fout<<cont;
            
        }
    }
}