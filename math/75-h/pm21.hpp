#include "_SIGMA_"
void check(const Computation& c) {
    using namespace sigma;
    vector<string> tags={_CELLS_};
    auto stable=[&](int n,int s,int b){
        string a=to_string(n)+"."+to_string(s)+"/"+to_string(b)+"*";
        auto w=find(tags.begin(),tags.end(),a);
        assert(w!=tags.end() && count(tags.begin(),tags.end(),a)==1);
        int k=w-tags.begin();
        assert(P.cells[k].n==n+3 && P.cells[k].s==s+3 && P.stable[k]);
        return k;
    };
    auto U=[&](int s,int b){return stable(196,s,b);};
    auto V=[&](int s,int b){return stable(197,s,b);};

    // Predecessors in physical degree 200, both blocks.
    List I;
    append(I,200,19,22);
    for(int y:{U(19,4),U(20,1)})for(int x:I){
        if(h(x,y))cerr<<"Unexpected "<<tags[x]<<" -> "<<tags[y]<<endl;
        assert(!h(x,y));
    }
    for(int s:{18,19}) for(int x:P.group[199][s+3])
        if(P.stable[x] && (s>18 || x==U(18,8)))
            for(int y:{U(19,2),U(19,4),U(20,1)})assert(!h(x,y));
    cout<<"PASS no source in the predecessors of the two stable cells"<<endl;

    I={U(18,8)};
    for(int s:{19,20}) for(int x:P.group[199][s+3])if(P.stable[x])I.push_back(x);
    for(int s:{18,19}) for(int x:P.group[200][s+3])if(P.stable[x])I.push_back(x);
    List O{U(20,4),U(20,16),U(21,4)};
    direct(I,O);
    for(int x:I)for(int y:O)if(h(x,y)){
        if(x==V(18,8))continue;
        if(y==O[0])assert(x==U(19,4));
        if(y==O[1])assert(x==U(19,2)||x==V(18,1)||x==V(18,4));
        if(y==O[2])assert(x==U(20,1)||x==V(18,1));
    }
    cout<<"PASS direct stable Moore projection through 21"<<endl;
}
