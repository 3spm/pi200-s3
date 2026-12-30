// The cone of eta has inputs Q and Y on its two cells.
#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    auto D=[](int s,Id b){return cell(196,s,b);};
    auto Q=[](int s,Id b){return cell(197,s,b);};
    auto T=[](int s,Id b){return cell(198,s,b);};
    auto Y=[](int s,Id b){return cell(199,s,b);};
    auto set=[](int n,int a,int b){List v;append(v,n,a,b);return v;};
    auto sum=[&](int x,List O){
        Row r;
        for(int y:O)plus_in(r,t.entry(x,y));
        return r;
    };
    assert(P.group[197][20].size()==4&&P.group[197][21].size()==1&&P.group[197][22].size()==2);
    // Initial restrictions using the bottom first, then the two cells jointly.
    int j=D(23,2);
    List S=set(197,20,22);
    direct(S,{j});
    for(int x:S)assert(t.entry(x,j)==(x==Q(20,1)?one:zero));
    S={Q(20,4),Q(20,8),Y(18,8),Y(18,16),Y(18,32),Y(18,64)};
    append(S,197,21,27);append(S,199,19,27);
    direct(S,{T(21,4),T(22,4),T(23,4),T(23,8),T(25,8),T(25,32),D(27,2)});
    for(int x:S){
        assert(sum(x,{T(21,4),T(23,4),T(23,8),T(25,8)})==(x==Q(20,4)?one:zero));
        assert(sum(x,{T(21,4),T(22,4),T(23,4),T(25,32),D(27,2)})==(x==Q(22,1)?one:zero));
    }
    cout<<"PASS three restrictions through Q22"<<endl;
    // Last projection. Eight independent binary rows.
    S=set(197,23,27);append(S,199,21,27);
    List A{T(25,1),T(25,2),T(25,4),T(25,16),T(25,32),T(26,16),D(26,2),D(27,1)};
    List B{T(27,2),T(27,8),D(28,2),T(28,4),T(28,8)},O=A;
    O.insert(O.end(),B.begin(),B.end());
    direct(S,O);
    List H[8]={
        {Y(21,2),Y(22,2),Y(22,4)},
        {Y(21,1),Y(22,1)},
        {Q(23,1),Q(23,8),Y(21,4),Y(21,8),Y(21,16),Y(22,2),Y(22,4)},
        {Q(24,1),Y(22,1),Y(22,4)},
        {Q(24,2)},
        {Q(23,1),Y(22,4)},
        {Q(23,1),Q(23,2),Q(23,4)},
        {Q(23,2),Q(23,4),Q(24,1),Q(24,2)}
    };
    for(int x:S)for(int i=0;i<8;++i)
        assert(t.entry(x,A[i])==(count(H[i].begin(),H[i].end(),x)?one:zero));
    // Give each free input unit coefficient one, all the others zero,
    // and solve the eight binary equations, starting with D26 and T25[32].
    List pivots{Q(23,4),Q(24,2),Q(24,1),Y(22,4),Y(22,1),Y(21,1),Y(22,2),Y(21,16)};
    List solve{6,4,7,5,3,1,0,2};
    Row lambda=t.entry(Y(24,1),T(28,4));
    for(int x:S)if(!count(pivots.begin(),pivots.end(),x)){
        List L{x};
        auto col=[&](int y){Row v;for(int u:L)plus_in(v,t.entry(u,y));return v;};
        for(int i=0;i<8;++i)if(col(A[solve[i]])==one)L.push_back(pivots[i]);
        for(int y:A)assert(col(y)==zero);
        assert(col(T(27,8))==col(D(28,2)));
        bool hit=(x==Y(21,2)||x==Y(24,1));
        assert(col(T(27,2))==(hit?one:zero));
        assert(col(T(28,4))==(hit?lambda:zero)&&col(T(28,8))==(hit?lambda:zero));
    }
    cout<<"PASS last projection at T27 and T28"<<endl;
}
