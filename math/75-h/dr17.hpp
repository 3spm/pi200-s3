// Marked R, ordinary block followed by the block shifted by two grades.
#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest m{c};
    auto star=[](int n,int s,Id b){
        assert(has_single_bit(b));
        int i=P.index(n,s+2,P.nn[n][s+2]+countr_zero(b));
        assert(P.stable[i]);
        return i;
    };
    int x=cell(201,17,1),a=cell(201,18,1),b=cell(201,18,4),c8=cell(201,18,8);
    List I{x},J;
    for(int s=18;s<=20;++s) for(int i:P.group[201][s]) I.push_back(i);
    for(int k:{1,2,4,8,16}) J.push_back(star(200,18,k));
    for(int k:{1,16}) J.push_back(star(200,19,k));
    direct(I,J);
    auto p=m.entry(x,J[4]),q=m.entry(x,J[5]),k=m.entry(c8,J[5]);
    for(int i:I){
        const bool l=i==x,u=i==a,v=i==b,w=i==c8;
        const vector<Row> row={u?one:zero,zero,zero,v?one:zero,
            l?p:((u||v||w)?one:zero),l?q:((u||v||w)?k:zero),zero};
        for(size_t j=0;j<J.size();++j)assert(m.entry(i,J[j])==row[j]);
    }
    for(int i:{x,a,b,c8})for(int j:I)assert(!h(j,i));
    // Include the entire marked block of the initial target grade.
    for(int y:P.group[200][19])if(P.stable[y]){
        for(int i:I)assert(!h(i,y));
    }
    cout<<"PASS marked rows through 19, including zero on bit 16"<<endl;
}
