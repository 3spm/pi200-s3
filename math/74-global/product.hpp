// The functional on the two-cell product. No higher scalar is selected.
#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c) {
    using namespace sigma;
    MatrixTest m{c};
    auto name=[](int x){auto v=P.cells[x];return to_string(v.n)+"."+to_string(v.s)+"/"+to_string(1<<v.i);};
    auto list=[](int n,int a,int b){List v;append(v,n,a,b);return v;};
    auto sel=[](int n,int s,Id b){List v;bits(b,[&](int j){v.push_back(P.index(n,s,j));});return v;};
    auto L=[](int s,Id j){return cell(185,s,j);};
    auto J=[](int s,Id j){return cell(184,s,j);};
    auto A=[](int s,Id j){return cell(192,s,j);};
    auto H=[](int s,Id j){return cell(191,s,j);};
    auto Y=[](int s,Id j){return cell(199,s,j);};
    auto V=[](int s,Id j){return cell(183,s,j);};
    int y=Y(21,2);
    int failures=0;
    auto eq=[&](Row r,Row a,string t){plus_in(r,a);if(!r.empty()){
        ++failures;cout<<"Failed "<<t<<" size "<<r.size()<<" first "<<r.front()<<endl;
    }};
    auto verify=[&](bool ok,string reason){
        if(!ok){++failures;cout<<"Failed "<<reason<<endl;}
    };
    // Only the last cell can carry a sphere in degree 199 on the ideal.
    for(int n:{198,199,200})for(int x:list(n,n==198?18:n==199?17:16,20))
        verify(!h(x,y),"ideal "+name(x));
    m.column(L(16,8),184,18,0);
    m.column(L(16,8),184,19,4);
    m.column(L(17,4),184,19,18);
    for(int x:P.group[184][19]){
        assert(h(x,V(21,16))<=1);
        eq(m.entry(x,V(21,16)),x==J(19,1)?one:zero,"bottom 1 "+name(x));
    }
    for(int i:{1,2}){
        m.column(V(18,i),182,20,0);
        m.column(V(18,i),184,19,i==1?24:8);
        m.column(V(18,i),190,19,2);
    }
    m.column(cell(190,19,2),197,20,0);
    for(int i:list(184,20,20)){
        m.column(i,184,21,0);
        m.column(i,199,21,i==J(20,2)?16:0);
    }
    // The first shift by sigma, with a nu product removed.
    int v=cell(189,16,16);
    for(int i:list(188,17,21))if(h(v,i)){
        verify(h(v,i)==1,"nu path "+name(i));
        eq(m.entry(v,i),zero,"nu "+name(i));
    }
    m.column(v,192,17,6);
    for(int i:list(185,16,16)){
        m.column(i,184,18,i==L(16,1)?32:0);
        m.column(i,192,17,i==L(16,1)?4:i==L(16,16)?6:0);
    }
    List in=sel(185,16,30);append(in,185,17,17);
    List out=sel(192,18,143);append(out,192,17,17);
    ac(in);ac(out);direct(in,out);
    List vin{v};
    append(vin,189,17,17);
    ac(vin);direct(vin,out);
    for(int x:list(189,17,17))for(int j:sel(192,18,143))eq(m.entry(x,j),zero,"nu correction "+name(x));
    assert(P.group[192][18].size()==9);
    for(int i:in)for(int mask:{3,12,128}){
        Row sum;
        for(int j:sel(192,18,mask)){
            plus_in(sum,m.entry(i,j));
            if(i==L(16,16))plus_in(sum,m.entry(v,j));
        }
        eq(sum,zero,"first shift "+name(i)+" mask "+to_string(mask));
    }
    List U=list(192,18,19),T{H(20,32),H(21,2),H(21,4)};
    direct(U,T);
    for(int x:U){
        auto a=P.cells[x];
        Id t=a.s==18?Id(1)<<a.i:0;
        eq(m.entry(x,T[0]),t&25?one:zero,"H20 "+name(x));
        eq(m.entry(x,T[1]),x==A(19,1)?one:zero,"H21a "+name(x));
        eq(m.entry(x,T[2]),x==A(19,1)||(t&463)?one:zero,"H21b "+name(x));
    }
    // Reject any missing combination and verify the whole linear span.
    auto odd=[](Id n){return popcount(n)&1;};
    vector<Id> permitted;
    for(Id n=0;n<512;++n)if(!(n&128)&&!odd(n&3)&&!odd(n&12)&&!odd(n&25)&&!odd(n&463))
        permitted.push_back(n);
    assert(permitted.size()==16);
    for(Id b:{19,28,32,320})assert(find(permitted.begin(),permitted.end(),b)!=permitted.end());
    // For a middle cell of stem 192, changes of the null act by
    // the last Sq^8 coefficient, checked to be zero below.
    List middle;
    for(int x:list(192,18,20))if(h(x,y)){
        assert(h(x,y)<=2);
        if(P.cells[x].s>18){
            assert(h(x,y)==1);
            eq(m.entry(x,y),zero,"higher shift "+name(x));
        }
        for(int i=0;i<(int)P.cells.size();++i)if(h(x,i)&&h(i,y)){
            assert(h(x,i)==1&&h(i,y)==1);
            assert(191<=P.cells[i].n&&P.cells[i].n<=194);
            if(find(middle.begin(),middle.end(),i)==middle.end())middle.push_back(i);
        }
    }
    ac(middle);
    auto op=[&](int a,int b){
        int deg=P.degree(a,b);
        Id mask=0;
        for(int j=0;j<alg.count[deg];++j){
            Row r=m.entry(a,b,j);
            assert(r==zero||r==one);
            if(r==one)mask|=1u<<j;
        }
        return mask;
    };
    for(int x:list(192,18,18))m.column(x,199,19,x==A(18,1)?8:0);
    for(Id n:permitted){
        // Group identical last operations before taking carries.
        Row residual;
        map<tuple<int,Id,int>,int> counts;
        for(int x:sel(192,18,n)){
            plus_in(residual,m.entry(x,y));
            for(int i:middle)if(h(x,i)){
                int d=P.degree(x,i);
                assert(d+P.degree(i,y)==9);
                Id last=op(i,y);
                bits(op(x,i),[&](int k){++counts[{d,last,k}];});
            }
        }
        Id correction=0;
        for(auto& [key,total]:counts){
            auto [d,last,k]=key;
            assert(total%2==0);
            if(total&2)bits(last,[&](int j){
                correction^=alg.theta(alg.base[9-d]+j,0,alg.base[d]+k);
            });
        }
        assert(!(correction&1));
        eq(residual,zero,"second shift "+to_string(n));
    }

    assert(failures==0);
    cout<<"PASS two-cell restriction and both shifts for all 16 possible symbols"<<endl;
}
