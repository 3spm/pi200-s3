#include "_SIGMA_"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest m{c};
    vector<string> labels={_CELLS_};
    auto unit=[&](string name){
        auto p=find(labels.begin(),labels.end(),name);
        assert(p!=labels.end() && count(labels.begin(),labels.end(),name)==1);
        return int(p-labels.begin());
    };
    auto V=[&](int b){return unit("X16/"+to_string(b)+"b");};
    auto Z=[&](int b){return unit("Z16/"+to_string(b)+"t");};
    auto A=[&](int b){return unit("X16/"+to_string(b)+"*");};
    auto B=[&](int b){return unit("X17/"+to_string(b)+"*");};
    List I{V(2),V(4),V(8),Z(1),Z(2),Z(4),Z(8),Z(16)};
    List J{A(1),A(2),A(4),A(8)};
    direct(I,J);
    for(int x:I)for(int y:J){
        bool nonzero=(x==Z(1)&&y==A(1)) ||
                  ((x==V(2)||x==Z(4))&&y==A(2)) ||
                  ((x==V(4)||x==Z(8))&&y==A(4));
        assert(m.entry(x,y)==(nonzero ? one : zero));
    }
    List D{B(1),B(2),B(8),B(16),B(32)};
    for(int y:J)for(int z:D)assert(!h(y,z));
    List S{V(2),V(4),V(8),Z(4),Z(8),Z(16)};
    append(S,200,17,17);
    direct(S,D);
    auto test=[&](List inputs){
        Row bit, sum;
        for(int x:inputs){
            plus_in(bit,m.entry(x,B(1)));
            for(int b:{2,8,16,32})plus_in(sum,m.entry(x,B(b)));
        }
        assert(bit==zero && sum==zero);
    };
    test({V(2),Z(4)});
    test({V(4),Z(8)});
    test({V(8)});
    test({Z(16)});
    for(int x:P.group[200][17])test({x});
    cout<<"PASS N on the two layers from 16"<<endl;
    auto B15=[&](int b){return unit("X15/"+to_string(b)+"b");};
    auto T15=[&](int b){return unit("Z15/"+to_string(b)+"t");};
    List W;
    for(int b:{2,4,8,16,32,256})W.push_back(B15(b));
    for(int b:{1,2,4,16})W.push_back(T15(b));
    append(W,200,16,16);
    direct(W,{A(8)});
    auto first=[&](List v){
        for(int i=0;i<9;i++){
            int y=unit("X15/"+to_string(1<<i)+"*");
            Row r;
            for(int x:v){
                assert(h(x,y)<=1);
                plus_in(r,m.entry(x,y));
            }
            assert(r==zero && !h(y,A(8)));
        }
        Row q;
        for(int x:v)plus_in(q,m.entry(x,A(8)));
        assert(q==zero);
    };
    first({B15(2),T15(2)});
    first({B15(4),T15(1)});
    first({B15(8),T15(4)});
    first({B15(16)});
    first({B15(32),T15(4)});
    first({B15(256),T15(16)});
    for(int x:P.group[200][16])assert(m.entry(x,A(8))==zero);
    cout<<"PASS N from 15 with bit 1 zero"<<endl;
}
