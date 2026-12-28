#include "sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest m{c};
    auto A=[](int s,Id b){return cell(192,s,b);};
    auto B=[](int s,Id b){return cell(193,s,b);};
    auto X=[](int s,Id b){return cell(200,s,b);};
    auto Y=[](int s,Id b){return cell(199,s,b);};
    m.column(B(17,1),200,18,8);
    m.column(B(17,4),192,19,16);
    // The first shift extends one extra grade by these zero columns.
    for(int i:P.group[185][23])m.column(i,192,24,0);
    // The two bottom cells at (184,23) are checked in the early window.
    List V{B(18,1)},D{cell(191,21,2),cell(191,22,1),A(20,8),A(21,4),A(24,1)};
    for(int n:{192,193})append(V,n,19,23);
    direct(V,D);
    for(int i:V){
        if(P.cells[i].n==192){
            assert(m.entry(i,D[0])==(i==A(19,1)?one:zero));
            assert(m.entry(i,D[1])==(i==A(19,2)?one:zero));
        }
        assert(m.entry(i,D[2])==(i==A(19,8)?one:zero));
        if(i==A(19,1)||i==A(19,2)||i==A(19,8))continue;
        bool u=i==B(19,1)||i==B(19,2);
        assert(m.entry(i,D[3])==(u?one:zero));
        if(!u)assert(m.entry(i,D[4])==(i==A(19,4)?one:zero));
    }
    assert(m.entry(B(19,1),D[4])==m.entry(B(19,2),D[4]));
    cout<<"PASS five tests on the image after one sigma"<<endl;

    // Counts of paths with primary products individually zero.
    // Each has first operation index 1, and the four types are
    // specified by (first degree, last mask) in the Milnor basis.
    using PathCount=array<int,4>;
    const PathCount none{},a{1,0,0,0},b{0,1,0,0};
    int top=B(18,1), z=cell(201,16,1), e=A(20,1);
    auto paths=[&](int x,int y,List& middle){
        PathCount counts{};
        assert(h(x,y)<=2);
        if(h(x,y)<2)return counts;
        for(int i=0;i<(int)P.cells.size();++i)if(h(x,i)&&h(i,y)){
            middle.push_back(i);
            assert(h(x,i)==1&&h(i,y)==1);
            int d=P.degree(x,i), f=P.degree(i,y);
            assert(d+f==9&&4<=d&&d<=6);
            assert(P.cells[i].n>=195&&P.cells[i].n<=198);
            auto op=[&](int l,int r,int degree){
                Id mask=0;
                for(int j=0;j<alg.count[degree];++j){
                    auto v=m.entry(l,r,j);
                    assert(v==zero||v==one);
                    if(v==one)mask|=1u<<j;
                }
                return mask;
            };
            assert(op(x,i,d)==2);
            Id mask=op(i,y,f);
            assert(mask==2||(mask==3&&d==6));
            bits(mask,[&](int j){assert(!alg.mul[alg.base[f]+j][alg.base[d]+1]);});
            ++counts[d==4?0:d==5?2:mask==2?3:1];
        }
        assert(counts!=none);
        return counts;
    };
    List S{A(19,16),A(19,32)};
    append(S,192,20,20);
    for(int n:{199,200}){
        List middle,O;
        if(n==200){
            S.push_back(top);
            S.push_back(z);
            append(S,193,19,20);
        }
        append(O,n,17,21);
        ac(S);
        List active;
        for(int y:O){
            bool used=false;
            for(int i:S){
                auto v=paths(i,y,middle);
                PathCount want{};
                if(n==199){
                    if(i==A(19,16)&&y==Y(21,4))want=a;
                    if((i==A(19,16)||i==A(19,32))&&
                       (y==Y(21,8)||y==Y(21,16)))want=b;
                }else{
                    if(i==top){
                        if(y==X(21,2)||y==X(21,16))want={1,0,3,1};
                        if(y==X(21,8))want={0,0,0,2};
                        if(y==X(21,32))want={1,1,3,3};
                    }
                    if((i==B(19,1)||i==B(19,2)||i==B(19,4))&&
                       y==X(21,32))want=a;
                }
                assert(v==want);
                used|=h(i,y)>0;
                if(i==z&&y==X(19,2)){
                    assert(h(i,y)==1); // the third differential of section 31
                    continue;
                }
                bool bit=(i==top&&y==X(19,2))||
                         ((i==B(19,1)||i==B(19,2))&&y==X(21,8))||
                         (i==e&&(y==Y(21,4)||y==Y(21,16)||y==X(21,32)));
                assert(m.entry(i,y)==(bit?one:zero));
            }
            if(used)active.push_back(y);
        }
        ac(middle);ac(active);
    }
    cout<<"PASS both cone projections, path types and all residual coefficients"<<endl;
    List U{X(21,2),X(21,16),X(21,32)};
    append(U,199,22,23);append(U,200,22,23);
    direct(U,{Y(24,16)});
    for(int i:U)assert(m.entry(i,Y(24,16))==(P.cells[i].s==21?one:zero));
    cout<<"PASS obstruction to a pure top 50"<<endl;
}
