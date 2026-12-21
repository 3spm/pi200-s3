// Direct minimization of the sphere resolution tensored with the second layer.
// Usage ./strip power21.alg index.txt Lin.csv stemlo stemhi fmin fmax prefix
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdio>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <tuple>
#include <vector>
#include <string>
#include <sys/resource.h>
using namespace std;
using U=uint64_t;
using B=unsigned;
using I=uint16_t;
auto startall=chrono::steady_clock::now();
double elapsed(){return chrono::duration<double>(chrono::steady_clock::now()-startall).count();}
long rss(){rusage ru;getrusage(RUSAGE_SELF,&ru);
#ifdef __APPLE__
 return ru.ru_maxrss>>20;
#else
 return ru.ru_maxrss>>10;
#endif
}
#define FOREACH(x,mask) for(U x=(mask);x;x&=x-1)
int low(U x){assert(x);return __builtin_ctzll(x);}
int high(U x){assert(x);return 63-__builtin_clzll(x);}
int M,L,H,F,G;
const int MAXM=33;
vector<U> ops;
int off[MAXM+2],dim[MAXM+1],wt[4096];
int maxop=0;
vector<vector<U>> mul;
int weight(U a){int d=0;for(int i=1;a;a>>=8,++i)d+=int(a&255)*((1<<i)-1);return d;}
void alg(const string& f){
 ifstream t(f);int Y;t>>M>>Y;Y++;
 assert(t&&M>0&&M<=MAXM);
 for(int d=0;d<=M;d++){t>>dim[d];off[d+1]=off[d]+dim[d];assert(dim[d]&&dim[d]<=64);}
 for(int i=1;i<Y;i++){int a;t>>a;}
 for(int d=0;d<=M;d++){
   vector<U> red;
   if(!d)red.push_back(0);
   for(int k=1;(1<<k)-1<=d;++k){
     int e=d-((1<<k)-1);
     for(int i=off[e];i<off[e+1];i++)red.push_back(ops[i]+(U(1)<<(8*k-8)));
   }
   sort(red.begin(),red.end());red.erase(unique(red.begin(),red.end()),red.end());assert(red.size()==dim[d]);
   for(U x:red){
     assert(weight(x)==d&&ops.size()<4096);wt[ops.size()]=d;ops.push_back(x);
     for(int u=0;u<Y;u++){U tmp;t>>tmp;}
     mul.emplace_back();
     for(int y=0;y<off[M+1-d];++y){
       int n;U a,b;t>>a>>b>>n;assert(t&&n<Y);
       while(n--){int j;U v;t>>j>>v;}
       mul.back().push_back(a);
     }
   }
 }
 maxop=ops.size();
}
struct Sphere{int r;long pos;int len;}; // r is sphere stem
vector<vector<Sphere>> sphere;
void indexfile(string f){
 ifstream t(f);assert(t);
 sphere.resize(300);
 int s,v,i,sz,last=0;long p;
 while(t>>s>>v>>i>>p>>sz){
   assert(sphere[s].size()==i&&v>=last);last=v;
   sphere[s].push_back({v-s,p,sz});
 }
 assert(last>=H-28);
}
FILE *csv;
inline int decimal(char*&p){int a=0;assert(*p>='0'&&*p<='9');do{a=a*10+*p-'0';++p;}while(*p>='0'&&*p<='9');return a;}
