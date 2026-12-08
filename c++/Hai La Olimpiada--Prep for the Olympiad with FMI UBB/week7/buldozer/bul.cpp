#include <iostream>
#include <fstream>

using namespace std;
ifstream fin("buldo.in");
ofstream fout("buldo.out");

int main(){
    int x[100],n,maxd=0,s=0;
    fin>>n;
    for(int d=0; d<=n-1; d++)
        fin>>x[d];

    int ok=0;
    fout<<2;
    do
    {
    for (int i=0; i<=n-1; i++)
        {
        if(maxd<x[i])
            s=s+x[i]-maxd;
        else s=s+maxd-x[i];
        if(s<0)
            {
                
            }
            if(i==n-1)
            {
                maxd++;
            }
        
        }
    }
    while(ok==0);
    
    
    
    

    
}