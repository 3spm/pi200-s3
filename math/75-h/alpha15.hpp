// A pinched Moore comparison which itself extends over a Moore source.
#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c) {
    using namespace sigma;
    MatrixTest t{c};
    auto C=[](int s,int b){return cell(180,s,b);};
    auto D=[](int s,int b){return cell(181,s,b);};
    auto E=[](int s,int b){return cell(182,s,b);};
    int a=cell(179,16,2),b=cell(179,17,1);
    List I{C(12,1)},O{a,b,C(15,2),C(16,8),C(16,16),C(16,32),D(15,8),D(15,32)};
    append(I,180,13,16);
    append(I,181,12,15);
    append(I,182,12,14);
    assert(P.group[180][12].size()==3);
    assert(P.group[180][14].size()==5);
    direct(I,O);
    for(int x:I)for(int y:O){
        if (y==C(16,32)&&(x==C(13,1)||x==D(12,1)||x==D(13,1)))continue;
        bool hit=(y==a&&x==C(13,1))||(y==b&&x==C(14,2))||
            (y==C(15,2)&&(x==C(14,4)||x==D(12,1)))||
            (y==C(16,8)&&(x==C(13,1)||x==D(12,1)||x==D(13,1)))||
            (y==C(16,16)&&(x==C(13,1)||x==D(13,1)))||
            (y==C(16,32)&&(x==C(12,1)||x==C(14,1)))||
            (y==D(15,8)&&(x==D(12,1)||x==E(13,1)))||
            (y==D(15,32)&&(x==C(14,1)||x==E(13,1)));
        assert(t.entry(x,y)==(hit?one:zero));
    }
    // Retained Moore labels and bottom projection.
    for(int i=0;i<3;++i)t.column(C(12,1<<i),180,13,vector<int>{0,2,0}[i]);
    for(int i=0;i<5;++i)t.column(C(14,1<<i),180,15,vector<int>{0,0,2,0,4}[i]);
    assert(P.group[181][13].size()==3);
    for(int i=0;i<3;++i)t.column(D(13,1<<i),180,15,vector<int>{5,0,4}[i]);
    for(int j=10;j<=13;++j)for(int x:P.group[181][j])
        for(int k:{1,2})assert(!h(x,C(14,k)));
    for(int i=0;i<6;++i)
        t.column(cell(179,17,1<<i),179,18,vector<int>{0,0,16,24,8,16}[i]);
    cout<<"PASS simultaneous scalar, double and eta tests of S180.12 through 17"<<endl;
}
