#include "../66-hidden19/sigma_common.hpp"
void check(const Computation&){
    using namespace sigma;
    List I, O;
    for(int b:{2,16,32,64,128}) I.push_back(cell(201,18,b));
    for(int i:P.group[201][19])if(!P.stable[i]) I.push_back(i);
    for(int j:P.group[200][20])if(P.stable[j]) O.push_back(j);
    for(int k:{0,4}){
        int j=P.index(200,21,P.nn[200][21]+k);
        assert(P.stable[j]);
        O.push_back(j);
    }
    assert(I.size()==10 && O.size()==7);
    for(int i:I)for(int j:O)assert(!h(i,j));
    cout<<"PASS no path to the marked cells at 18 or to bits 1 and 16 at 19"<<endl;
}
