// Read two coordinates of the square in a basis adapted to its first factor.
#include "../66-hidden19/sigma_common.hpp"

void check(const Computation& c) {
    using namespace sigma;
    MatrixTest m{c};
    auto A=[](int s,Id b){return cell(192,s,b);};
    auto Y=[](int s,Id b){return cell(199,s,b);};
    auto X=[](int s,Id b){return cell(200,s,b);};
    auto range=[](int n,int a,int b){List v;append(v,n,a,b);return v;};
    auto op=[&](int x,int y) {
        assert(h(x,y)==1);
        int d=P.degree(x,y);
        Id mask=0;
        for(int k=0;k<alg.count[d];++k) {
            Row r=m.entry(x,y,k);
            assert(r==zero||r==one);
            if(r==one)mask|=Id(1)<<k;
        }
        return pair<int,Id>{d,mask};
    };

    // Coordinate systems in the original basis and in the changed basis.
    List starts{A(18,1),A(18,4),A(18,32),A(18,64)};
    List tail=range(192,19,20);
    List sources=starts;
    sources.insert(sources.end(),tail.begin(),tail.end());
    int forbidden=A(19,1);
    int test=cell(191,21,2);
    for(int u:starts)assert(!h(u,forbidden));
    direct(sources,{test});
    for(int u:sources)assert(m.entry(u,test)==(u==forbidden?one:zero));
    for(int u:starts)m.column(u,199,19,u==A(18,1)?8:0);
    assert(m.entry(X(16,1),Y(19,8))==one && h(X(16,1),Y(19,8))==1);
    for(int b:{1,8}){
        List outputs{Y(20,1),Y(21,b)};
        ac(outputs);
        // No secondary inputs in the projection except X16[1], X18[4].
        for(int y:outputs) {
            for(int n:{198,199})for(int x:range(n,19,20))assert(!h(x,y));
            for(int x:range(200,16,20)){
                bool hits=x==X(16,1)||x==X(18,4);
                assert(h(x,y)==int(hits));
                assert(m.entry(x,y)==(hits?one:zero));
            }
        }
        ac({X(16,1),X(18,4)});
        // Enumerate all intermediate paths and all residual Sq^8 bits.
        int count_a=0,count_b=0;
        for(int x:sources)if(x!=forbidden)for(int y:outputs){
            assert(h(x,y)<=2);
            assert(m.entry(x,y)==zero);
            for(int j=0;j<(int)P.cells.size();++j)if(h(x,j)&&h(j,y)){
                assert(y==Y(21,b));
                auto first=op(x,j),last=op(j,y);
                if(j==cell(195,19,16)) {
                    assert(x==A(18,4)||x==A(18,32));
                    assert(first==make_pair(4,Id(2)) && last==make_pair(5,Id(2)));
                    ++count_a;
                } else {
                    assert(b==8 && j==cell(197,20,2));
                    assert(x==A(19,2)||x==A(19,16)||x==A(19,32));
                    assert(first==make_pair(6,Id(2)) && last==make_pair(3,Id(3)));
                    ++count_b;
                }
            }
        }
        assert(count_a==2 && count_b==(b==8?3:0));
    }
    cout<<"PASS both projections of the square including all permitted corrections"<<endl;
}
