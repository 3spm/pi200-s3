#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    auto X=[](int s,Id m){return cell(200,s,m);};
    auto Y=[](int s,Id m){return cell(199,s,m);};
    auto Z=[](int s,Id m){return cell(201,s,m);};
    auto W=[](int s,Id m){return cell(202,s,m);};
    int a=X(17,1), w=W(16,2), b=W(17,1);
    List I{a,w,b};
    append(I,200,20,24);
    List O{Y(23,1),Y(24,4),Y(25,8),Z(22,2)};
    List D=O; append(D,201,17,21);
    direct(I,D);
    List early;
    append(early,199,18,22);
    for(int y:early)assert(!h(a,y));
    for(int x:I)assert(!h(x,w)&&!h(x,b));
    cout<<"PASS projected correction rows"<<endl;
    for(int s=17;s<=21;s++)for(int y:P.group[201][s]){
        for(int x:I){
            if((x==a||x==w)&&y==Z(18,64))assert(t.entry(x,y)==one);
            else if((x==b||x==X(20,4))&&y==Z(21,2))assert(t.entry(x,y)==one);
            else if(x!=w||y!=Z(21,2))assert(t.entry(x,y)==zero);
        }
    }
    cout<<"PASS products through 21"<<endl;
    Row r;
    for(int x:I){
        for(int y:O)plus_in(r,t.entry(x,y));
        if(x==a)continue;
        assert(r.empty());
    }
    cout<<"PASS product through 22"<<endl;
}
