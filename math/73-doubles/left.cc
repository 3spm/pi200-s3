// Primary J on the three-sphere. A coefficient on the output resolution
// lifts h1 to the double suspension of the input resolution.
#include "matrix.inc"

namespace {
constexpr int top=202, grade=34;
L ok[MAXM+1][MAXM+1]{};
L admissible(int d,int n) { return ok[d][min(n,M)]; }

void excesses() {
    vector<L> basis{0};
    for(int d=1;d<=M;++d) {
        vector<L> u;
        for(int i=0;(2<<i)-1<=d;++i){
            int r=d-((2<<i)-1);
            for(I j=offset[r];j<offset[r+1];++j)
                u.push_back(basis.at(j)+(L(1)<<(8*i)));
        }
        sort(u.begin(),u.end());
        u.erase(unique(u.begin(),u.end()),u.end());
        assert(u.size()==dim[d]);
        basis.insert(basis.end(),u.begin(),u.end());
    }
    for(int d=0;d<=M;++d)for(I i=0;i<dim[d];++i) {
        int e=0;
        for(L k=basis.at(offset[d]+i);k;k>>=8)e+=k&255;
        for(int h=e;h<=M;++h)ok[d][h]|=L(1)<<i;
    }
}

Matrix systemJ;
I columns=1;
vector<int> selected;
void allocate(){
    for(int s=1;s<=grade+1;++s)
        for(int n=4;n<=top+1;++n)
            for(int x:loc[s][n])selected.push_back(x);
    // Put every scalar first. No normalization by a change of chain map.
    auto block=[](int i,int d){
        auto& x=G[i];
        if(x.n-1-d<3)return;
        x.ptr[d]=columns;
        columns+=dim[d]*loc[x.s-1][x.n-1-d].size();
    };
    for(int i:selected)block(i,0);
    I last=columns-1;
    for(int i:selected)for(int d=1;d<M;++d)block(i,d);
    systemJ.init(columns,last);
    assert(loc[1][4].size()==1 && loc[0][3].size()==1);
    systemJ.feed({G[loc[1][4][0]].ptr[0]},true);
}

void squares(int i,int d){
    auto& x=G[i];
    int n=x.n-d;
    if(n<3 || x.s<2)return;
    L mask=admissible(d,n+x.s-2);
    for(int j:loc[x.s-2][n]){
        auto& y=G[j]; V rows[64];
        auto add=[&](Gen& a,Gen& b,L op,bool reverse){
            int e=a.n-1-b.n;
            if(e<0)return;
            assert(e<d && a.s==b.s+1 && a.ptr[e]);
            FOREACH(k,admissible(e,b.n+b.s)){
                I pos=a.ptr[e]+b.i*dim[e]+ctz(k);
                L v=matvec(op,offset[d-e],offset[e]+ctz(k),reverse);
                FOREACH(h,v&mask)rows[ctz(h)].push_back(pos);
            }
        };
        for(auto [p,op]:x.dx)add(G[p],y,op,false);
        for(auto [p,op]:y.inv)add(x,G[p],op,true);
        FOREACH(h,mask)systemJ.feed(rows[ctz(h)],false);
    }
}

void expect(int n,int s, I src,I column,I free=0){
    int k=loc[s][n].at(ctz(src));
    assert((1u<<G[k].i)==src);
    assert((column|free)<(1u<<loc[s+1][n+1].size()));
    for(int i:loc[s+1][n+1]) {
        I b=1u<<G[i].i;
        if(free&b)continue;
        auto& w=systemJ.W;
        w.bit(G[i].ptr[0]+G[k].i);
        if(b&column)w.bit(0);
        while(w.b4[0]){
            I pivot=w.top();
            assert(pivot && systemJ.piv.at(pivot));
            auto row=systemJ.get(systemJ.piv[pivot]);
            for(I j=1;j<=*row;++j)w.bit(row[j]);
        }
    }
}
}

int main(int argc,char**argv){
    assert(argc==3);eager=1;capblocks=70;
    algebra(argv[1]);load(argv[2]);
    assert(leftN==3 && rightN>=top+1 && high>=grade+1 && M==12);
    excesses();allocate();
    for(int n=4;n<=top+1;n++)for(int s=1;s<=grade+1;s++)
        for(int i:loc[s][n])for(int d=1;d<=M;d++)squares(i,d);
    expect(198,28,1,4,8);
    expect(199,31,1,4);expect(199,31,2,8);
    for(I b:{8,16,32,64})expect(199,31,b,b==16?64:0);
    cout<<"PASS left eta on T28[1] and the six allowed units at Y31"<<endl;
}
