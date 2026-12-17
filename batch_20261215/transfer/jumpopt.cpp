// A candidate generator only. jumps.py verifies each certificate over the integers.
#include <iostream>
#include <vector>
#include <cmath>
#include <algorithm>
#include <iomanip>
using namespace std;
using Real=double;
const Real eps=1e-8;
struct Table {
    int m,n,steps=0;
    vector<int> B,N;
    vector<vector<Real>> a;
    Table(const vector<vector<Real>>& A,const vector<Real>& b,const vector<Real>& c):
      m(b.size()),n(c.size()),B(m),N(n+1),a(m+2,vector<Real>(n+2)){
        for(int i=0;i<m;i++){
            B[i]=n+i;
            for(int j=0;j<n;j++) a[i][j]=A[i][j];
            a[i][n]=-1; a[i][n+1]=b[i];
        }
        for(int j=0;j<n;j++){N[j]=j;a[m][j]=-c[j];}
        N[n]=-1; a[m+1][n]=1;
    }
    void pivot(int r,int s){
        if(++steps>50000)throw 1;
        const Real t=1/a[r][s];
        for(int i=0;i<m+2;i++)if(i!=r && abs(a[i][s])>1e-12){
            const Real v=a[i][s]*t;
            for(int j=0;j<n+2;j++)a[i][j]-=a[r][j]*v;
            a[i][s]=-v;
        }
        for(int j=0;j<n+2;j++)a[r][j]*=t;
        a[r][s]=t; swap(B[r],N[s]);
    }
    void simplex(int obj){
        for(;;){
            int s=-1;
            for(int k=0;k<=n;k++)if(N[k]!=-1 && a[obj][k]<-eps){
                if(s==-1||a[obj][k]<a[obj][s]-eps||
                 (abs(a[obj][k]-a[obj][s])<eps && N[k]<N[s]))s=k;
            }
            if(s==-1)return;
            int r=-1;
            for(int i=0;i<m;i++)if(a[i][s]>eps){
                if(r==-1)r=i;
                else {
                    Real d=a[i][n+1]/a[i][s]-a[r][n+1]/a[r][s];
                    if(d<-eps||(abs(d)<=eps && B[i]<B[r]))r=i;
                }
            }
            if(r==-1)throw 2;
            pivot(r,s);
        }
    }
    void run(){
        int r=0;
        for(int i=0;i<m;i++)if(a[i][n+1]<a[r][n+1])r=i;
        if(a[r][n+1]<-eps){
            pivot(r,n);simplex(m+1);
            if(abs(a[m+1][n+1])>eps)throw 3;
            for(int i=0;i<m;i++)if(B[i]==-1){
                for(int j=0;j<=n;j++)if(abs(a[i][j])>eps){pivot(i,j);break;}
            }
        }
        simplex(m);
        vector<Real>d(m),pr(n);
        for(int j=0;j<=n;j++)if(N[j]>=n)d[N[j]-n]=a[m][j];
        for(int i=0;i<m;i++)if(B[i]>=0 && B[i]<n)pr[B[i]]=a[i][n+1];
        cout<<setprecision(15)<<a[m][n+1];
        for(auto v:d)cout<<' '<<v;
        for(auto v:pr)cout<<' '<<v;
        cout<<'\n';
    }
};
int main(){
    ios::sync_with_stdio(false);
    int m,n,k;
    if(!(cin>>m>>n>>k))return 1;
    vector<vector<Real>> A(m,vector<Real>(n));
    vector<Real>b(m),c(n);
    for(int i=0;i<m;i++){cin>>b[i];for(auto &x:A[i])cin>>x;}
    try{for(int i=0;i<k;i++){for(auto &v:c)cin>>v; Table(A,b,c).run();}}
    catch(int i){cerr<<"optimizer error "<<i<<"\n";return 2;}
}
