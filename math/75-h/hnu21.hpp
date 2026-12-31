#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    auto D=[](int s,int b){return cell(192,s,b);};
    auto R=[](int s,int b){return cell(193,s,b);};
    auto U=[](int s,int b){return cell(196,s,b);};
    auto V=[](int s,int b){return cell(197,s,b);};
    const int x=R(19,1);
    List I{x,R(22,1),R(22,4),R(24,4)},O;
    append(O,192,20,28);
    ac(I); direct(I,O);
    for(int y:O){
        Row v=t.entry(x,y);
        plus_in(v,t.entry(I[1],y));
        if(y!=D(24,8)&&y!=D(26,8)&&y!=D(28,4))assert(v.empty());
        assert(t.entry(I[2],y)==(y==D(24,8)?one:zero));
        assert(t.entry(I[3],y)==(y==D(26,8)?one:zero));
    }
    t.column(D(28,4),191,30,16);
    cout<<"PASS stable stem 193 lift through 28"<<endl;

    List J{x,cell(195,19,2),V(18,1),V(18,2)},K,L;
    append(K,196,19,21);
    append(L,193,20,20);
    append(L,195,20,20);
    for(int l:L)for(int k:K)assert(!h(l,k));
    int z=U(20,8), y=U(21,16);
    ac(J);
    List reached;
    for(int k:K){
        bool yes=false;
        for(int j:J)if(h(j,k)){
            assert(h(j,k)==(j==x&&k==y?2:1));
            yes=true;
        }
        if(yes)reached.push_back(k);
        assert(t.entry(x,k)==((k==U(20,2)||k==U(20,16)||k==U(21,2)||k==U(21,4)||k==y)?one:zero));
        assert(t.entry(J[1],k)==(k==U(20,2)?one:zero));
        assert(t.entry(J[2],k)==((k==U(20,16)||k==U(21,4))?one:zero));
        assert(t.entry(J[3],k)==(k==U(21,2)?one:zero));
    }
    for(int a:reached)for(int b:reached)if(h(a,b))assert(a==z&&b==y);
    for(int i=0;i<int(P.cells.size());++i)
        if(h(x,i)&&h(i,y))assert(i==z);
    assert(h(x,z)==1&&h(z,y)==1);
    assert(t.entry(x,z,1)==one&&t.entry(z,y)==one);
    cout<<"PASS initial nu comparison through 21"<<endl;
}
