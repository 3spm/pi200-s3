#include <fstream>// Ordinary secondary inputs for the mixed left product.
// Degree labels are unshifted, and each cell uses a single-bit mask.
void check(const Computation& c) {
    auto at=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto entry=[&](int x,int y,int i=0){
        int d=P.degree(x,y);
        assert(0<=d && d<=4 && P.gap(x,y)==2);
        Row q;
        for(auto &[k,e]:c.operation(x,y))if(k==alg.base[d]+i)plus_in(q,c.equations.reduce(e));
        return q;
    };
    auto zeroes=[&](int n,int s,int m,int t,Id b){
        for(int x:P.group[n][s])assert(entry(x,at(m,t,b)).empty());
    };
    const Row one{0};
    for(int i:{2,4,8,16}){
        int x=at(199,21,i);
        for(int v:P.group[198][23])assert(entry(x,v).empty());
        assert(entry(x,at(200,23,16)).empty());
    }
    int y=at(202,24,64);
    for(int z:P.group[203][22]){
        auto b=1u<<P.cells[z].i;
        assert(entry(z,y)==((b&7)?one:Row{}));
    }
    zeroes(202,22,202,24,64);
    assert(entry(at(199,21,16),at(199,23,1)).empty());
    assert(entry(at(201,22,16),y).empty());
    assert(entry(at(198,21,1),at(197,23,1)).empty());
    assert(entry(at(198,21,1),at(197,23,8)).empty());
    assert(entry(at(199,22,16),y)==one);
    int z=at(201,23,32);
    assert(entry(at(198,20,1),at(197,22,1)).empty());
    assert(entry(at(199,21,16),z).empty());
    assert(entry(at(199,21,16),z,1).empty());
    zeroes(201,21,201,23,32);
    zeroes(202,21,201,23,32);
    zeroes(201,21,200,23,16);
    cout<<"PASS signed ordinary secondary entries"<<endl;

    ofstream f(output_path);
    for(int n=197;n<=203;n++)for(int s=20;s<=22;s++)for(int x:P.group[n][s])
        for(int m=max(n-1,197);m<=min(n+3,203);m++)for(int y:P.group[m][s+2]){
            int d=m+1-n;
            for(int k=0;k<(d>=3?2:1);k++){
                f<<n<<" "<<s<<" "<<(1u<<P.cells[x].i)<<" "<<m<<" "<<s+2<<" "<<(1u<<P.cells[y].i)<<" "<<k;
                for(auto j:entry(x,y,k))f<<" "<<j;
                f<<"\n";
            }
        }
}
