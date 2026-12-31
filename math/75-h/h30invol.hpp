#include "h30comm.hpp"
// Include sigma_common.hpp once in the calling window.
namespace h30invol {
void run(const Computation& c) {
    using namespace sigma;
    h30comm::run(c);
    MatrixTest m{c};
    auto X=[](int s,Id b){return cell(200,s,b);};
    auto Y=[](int s,Id b){return cell(199,s,b);};
    auto test=[&](List I,List T,List pivots){
        assert(T.size()==pivots.size());
        direct(I,T);
        for(int x:I){
            auto it=find(pivots.begin(),pivots.end(),x);
            auto k=static_cast<size_t>(it-pivots.begin());
            // Check the triangular part. All nonpivot columns must vanish.
            for(size_t j=0;j<T.size() && j<=k;++j)
                assert(m.entry(x,T[j])==(j==k ? one : zero));
        }
    };
    assert(P.group[200][27].size()==7 && P.group[200][28].size()==4
           && P.group[200][29].size()==5);
    for(int s:{27,28,29}){
        List I;
        if(s==27)I={X(27,2),X(27,16),X(27,64)};
        if(s==28)I={X(28,4)};
        if(s==29)append(I,200,29,29);
        append(I,200,s+1,35);
        for(int b:{1,2,16})I.push_back(Y(30,b));
        append(I,199,31,35);
        if(s==27)test(I,{Y(29,8),Y(30,16),Y(31,32),Y(31,64)},
                           {X(27,16),X(28,4),X(27,2),X(27,64)});
        if(s==28)test(I,{Y(30,16)},{X(28,4)});
        if(s==29)test(I,{Y(31,8),Y(32,1),Y(32,4),Y(36,16)},
                           {X(29,1),X(29,2),X(30,8),X(29,4)});
    }
    cout<<"PASS doubles through 29"<<endl;
}
}
