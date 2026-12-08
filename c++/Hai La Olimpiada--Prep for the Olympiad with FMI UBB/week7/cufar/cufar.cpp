#include <fstream>
using namespace std;
ifstream fin("cufar.in");
ofstream fout("cufar.out");
int main(){
    int p,nr,k;
    fin>>p;
    if(p==1)
    {
        fin>>n>>nr>>k;
        int nrDiv=0;
        int ans=0;
        for(int d=2; d*d<=nr; d++)
            {if(nr%d==0)
                {
                    bool prim = true;
                    if(d<2)
                        prim=false;
                    for(int i=2; i*i<=d; i++)
                        if(d%i==0)
                            prim=false;
                    if(prim)
                    nrDiv++;
                    if(nrDiv==k)
                    ans=d;
                }
                
            }
        fout<<ans;
    }
    if (p==2)
    {
        fin>>n;
        int s=0,nrWhile=0;
        while (n>nrWhile)
            {
                int nrDiv=0,ans=0;
                fin>>nr>>k;
                for(int d=2; d*d<=nr; d++)
                {
                    if(nr%d==0)
                    {
                        bool prim = true;
                        if(d<2)
                            prim=false;
                        for(int i=2; i*i<=d; i++)
                            if(d%i==0)
                                prim=false;
                        if(prim)
                        nrDiv++;
                        if(nrDiv==k)
                        ans=d;
                    }
                    
                }
            s=s+ans;
            nrWhile++;
            }
            fout<<s;
    }
    
}
