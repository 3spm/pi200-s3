#define PACK_INCLUDED
#include "pack.cc"
#undef PACK_INCLUDED
namespace bar {
void extract(const char *src,const char *dest,int lim0,int n,int *tar){
 lim=lim0;depth=9;auto M=new Model(3,4,255);
 M->setup();M->activate();
 FILE *fp=fopen(src,"rb");assert(fp);
 int a[4];
 while(fread(a,4,4,fp)==4){
  int s=a[0],t=a[1];assert(a[2]==M->f[s].size());
  V x(a[3]);assert(fread(x.data(),8,x.size(),fp)==x.size());
  M->f[s].push_back({t,std::move(x),{}});
 }
 fclose(fp);fp=fopen(dest,"wb");assert(fp);
 for(int i=0;i<n;i++){
  int t=tar[2*i],s=tar[2*i+1];assert(s>=2&&t<=lim);
  vector<V> cand;
  for(int j=s-1;j<=s;j++){
   auto&f=M->f[j];Lin T;
   for(int k=0;k<f.size()&&f[k].t<t;k++){
    int d=t-f[k].t;
    for(int r=0;r<M->A[d].reps.size();r++){
     auto y=M->projectProduct(j,t,k,r);
     V p={term(k,M->A[d].reps[r])};
     if(!T.add(std::move(y),p)&&j==s-1)cand.push_back(std::move(p));
    }
   }
   if(j==s){
    int count=0,expected=int(cand.size())-int(T.piv.size());assert(expected>=0);
    for(auto&x:cand){
     V tmp;if(!T.add(x,tmp))continue;
     int data[4]={s,t,count,(int)x.size()};fwrite(data,4,4,fp);fwrite(x.data(),8,x.size(),fp);
     count++;
    }
    assert(count==expected);
    cout<<s<<" "<<t<<" "<<count<<" "<<cand.size()<<" "<<sec()<<" "<<mem()<<endl;
   }
  }
 }
 fclose(fp);
}
}
int main(int argc,char**argv){
 vector<int>q;
 for(int i=4;i<argc;i++)q.push_back(atoi(argv[i]));
 assert(q.size()%2==0);
 bar::extract(argv[1],argv[2],atoi(argv[3]),q.size()/2,q.data());
}
