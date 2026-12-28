// Use the comparison at span four before refining the order.
if (g==4) {
    auto unit=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto h=[&](int x,int y){
        int k=order.height[x][y];
        if (!k && P.gap(x,y)==g && values[g][0].count(pair_key(x,y))) return 1;
        return k;
    };
    auto ac=[&](const vector<int>& v){
        for(int x:v)for(int y:v)assert(!h(x,y));
    };
    auto get=[&](int x,int y){
        int span=P.gap(x,y), d=P.degree(x,y);
        assert(span>=1 && span<=g && h(x,y)<=1);
        if (!h(x,y)) return Row{};
        assert(0<=d && d<=2);
        auto& v=values[span][0];
        Row r;
        if (v.count(pair_key(x,y))) for (auto& [k,t]:v.at(pair_key(x,y))) {
            assert(k==alg.base[d]);
            plus_in(r,equations.reduce(t));
        }
        return r;
    };

    // The source K has cells of degrees 195,196,197. Use only the
    // bottom inputs. At 30 we need just two tests on the bottom cell.
    vector<int> initial{unit(195,26,8),unit(195,26,16),
                        unit(195,27,4),unit(195,27,16)}, targets;
    ac(initial);
    for(int s=27;s<=30;++s)for(int n=194;n<=196;++n)for(int y:P.group[n][s]){
        if(s==30 && (n!=194 || !(Id(9)>>P.cells[y].i&1)))continue;
        Row q;
        bool hit=false;
        for(int x:initial)if(P.gap(x,y)>0){
            hit|=bool(h(x,y));
            plus_in(q,get(x,y));
        }
        if(hit)targets.push_back(y);
        assert(q.empty());
    }
    ac(targets);

    // In K smash P, test bit sum 3 on each of cells (1,1) and
    // (2,0). In both the obstruction stem is 195. Only the bottom
    // copy can feed both cells, with coefficient Sq^2 each time.
    const int a=unit(195,30,1), b=unit(195,30,2);
    const int stem[6]={194,195,195,196,196,197};
    const Id masks[6]={8,50,42,4,4,0};
    vector<int> used;
    Row total;
    for(int j=0;j<6;++j)for(int s=26;s<30;++s)for(int x:P.group[stem[j]][s]){
        if(s==26 && !(masks[j]>>P.cells[x].i&1))continue;
        if(h(x,a)||h(x,b))used.push_back(x);
        // Every interval to the tests must be empty or direct, even
        // for cells on which the Steenrod operation will vanish.
        assert(h(x,a)<=1 && h(x,b)<=1);
        if(j==5)continue;
        Row q=get(x,a);
        plus_in(q,get(x,b));
        if(j==0)q.clear(); // two equal copies
        if(s==26)plus_in(total,q);
        else assert(q.empty());
    }
    ac(used);
    const Row one{0};
    Row v=get(unit(200,25,1),unit(199,29,8));
    plus_in(v,one);
    assert(total==v);
    equations.add(total);
    cout<<"PASS three-cell Moore comparison, v=1"<<endl;
}
#include "../67-chi/refine.hpp"
