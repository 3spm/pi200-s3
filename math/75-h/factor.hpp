#define check check_u
#include "u.hpp"
#undef check
#include "adj201r.hpp"
#include "hopf24rows.hpp"
void check(const Computation& c){
    check_u(c);
    checkHopf24(c);
    using namespace sigma;
    MatrixTest t{c};
    auto X=[](int s,Id b){return cell(200,s,b);};
    auto Y=[](int s,Id b){return cell(199,s,b);};
    auto Z=[](int s,Id b){return cell(201,s,b);};
    auto sum=[&](List A,List B){
        Row r;
        for(int x:A) for(int y:B) {
            assert(h(x,y)<=1);
            plus_in(r,t.entry(x,y));
        }
        return r;
    };
    List init{X(26,2),Z(23,8),Z(23,32),Z(25,8),Z(26,1),Z(27,1)};
    List first=init, early{Y(29,8)};
    for(int x:{Z(27,4),Z(27,8),Z(28,8)}) first.push_back(x);
    append(first,200,27,29);
    append(early,200,24,30);
    direct(first,early);
    for(int x:first) for(int j=1;j<9;++j) assert(!h(x,first[j]));
    for(int y:early){
        if(y!=X(30,64)) assert(sum(init,{y})==zero);
        for(int x:first){
            if(find(init.begin(),init.end(),x)!=init.end()) continue;
            bool a=(x==X(27,16)&&(y==Y(29,8)||y==X(29,16)));
            if(y==X(30,16)) a=x==X(27,64)||x==Z(27,8);
            if(y==X(30,32)) a=x==X(27,2)||x==X(27,16)||x==X(27,32)
                             ||x==X(27,64)||x==X(28,4)||x==Z(27,4);
            if(y==X(30,64)) a=x==X(29,4)||x==Z(28,8);
            assert(t.entry(x,y)==(a?one:zero));
        }
    }
    List I{X(26,2),Z(23,8),Z(23,32),Z(25,8)};
    append(I,200,27,33);
    append(I,201,26,33);
    List R{X(28,2), X(29,8), X(29,16), X(30,16), X(30,32), X(32,1),
           Y(31,32),Y(29,8),Y(31,64),Y(30,16)};
    List D{X(30,64),X(31,2),X(32,4)};
    List E{X(30,64),X(31,2),X(34,2),Y(31,8),Y(34,32),Y(32,8)};
    List out=R;
    out.insert(out.end(),D.begin(),D.end());
    out.insert(out.end(),E.begin(),E.end());
    direct(I,out);
    ac(out);
    List C=init;
    C.push_back(X(27,2));
    C.push_back(Z(27,4));
    for(int y:R) assert(sum(C,{y})==zero);
    Row chi=sum({Z(23,32),Z(27,4)},{X(34,2)});
    plus_in(chi,one);
    assert(sum(C,E)==chi);
    assert(sum(C,D)==sum({Z(23,8),Z(25,8),Z(26,1),Z(27,1),X(26,2),X(27,2)},D));
    Row A=t.entry(X(29,4),Y(34,32));
    assert(A==adj201r(c));
    Row delta=sum(C,D);
    int last=cell(206,32,32);
    assert(delta==sum({cell(207,25,2)},{last}));
    plus_in(delta,one);
    assert(delta==sum({cell(207,23,32)},{last}));
    assert(A==sum({cell(198,28,1)},{cell(198,33,4)}));
    assert(A==sum({Y(27,8)},{Y(32,2)}));
    assert(A==sum({cell(197,26,1)},{cell(197,31,2)}));
    plus_in(A,one);
    for(int x:I){
        if(x==X(26,2)||x==Z(23,8)||x==Z(23,32)||x==Z(25,8)) continue;
        string row="0000000000";
        if(x==Z(26,1)) row="1000000000";
        if(x==Z(27,1)) row="010**00000";
        if(x==Z(26,2)) row="0010000000";
        if(x==Z(27,8)) row="0001000000";
        if(x==Z(27,4)||x==X(27,32)) row="0000100000";
        if(x==Z(30,1)) row="0000010000";
        if(x==X(27,2)) row="0000101000";
        if(x==X(27,16)) row="0010101110";
        if(x==X(27,64)) row="0001100010";
        if(x==X(28,4)) row="0000100011";
        for(int i=0;i<10;++i) if(row[i]!='*')
            assert(t.entry(x,R[i])==(row[i]=='1'?one:zero));
        if(row!="0000000000") continue;
        assert(sum({x},D)==(x==X(29,4)?one:zero));
        assert(sum({x},E)==(x==X(29,4)?A:zero));
    }
    assert(sum({X(27,32),Z(27,4)},D)==zero);
    assert(sum({X(27,32),Z(27,4)},E)==zero);
    cout<<"PASS simultaneous Moore test through 30 and factorization at 34"<<endl;
}
