// Reread the Moore projections of sections 58 and 60 in this window.
// At the new span the order has not yet been extended. Use its old
// chains together with every nonempty direct operation of this span.
if (g==3 || g==4) {
    auto unit=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto h=[&](int x,int y) {
        int k=order.height[x][y];
        if (!k && P.gap(x,y)==g && values[g][0].count(pair_key(x,y))) return 1;
        return k;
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
    auto col=[&](int n,int s,Id mask,int y){
        Row r;
        bits(mask,[&](int i){plus_in(r,get(P.index(n,s,i),y));});
        return r;
    };
    auto add=[](Row r,const Row& t){plus_in(r,t);return r;};
    auto test=[&](int n,int s,int t,int bit,array<int,3> masks) {
        int y=unit(n,t,bit);
        vector<int> inputs;
        for(int j=s;j<t;j++)for(int m=n-1;m<=n+1;m++)for(int x:P.group[m][j]){
            if(j==s && !(masks[m-n+1]>>P.cells[x].i&1))continue;
            if(!h(x,y))continue;
            inputs.push_back(x);
            if(j>s)assert(get(x,y).empty());
        }
        for(int x:inputs)for(int z:inputs)assert(!h(x,z));
        return y;
    };
    const Row one{0};
    if (g==3) {
        // First test of section 58. Sum the bottom test and the two
        // top tests before checking all possible correction terms.
        int bottom=unit(190,18,8), l=unit(192,18,8), r=unit(192,18,16);
        auto top=[&](int x){return add(get(x,l),get(x,r));};
        Row w;
        for(int i:{1,4,8,16}) {
            int x=unit(192,15,i);
            for(int n:{191,192})for(int s:{16,17})for(int y:P.group[n][s]){
                int b=1<<P.cells[y].i;
                if(s==16)assert(!h(x,y));
                bool hit=n==191 ? (i==1||i==8)&&b==16
                                : b==2 || (b==4&&(i==4||i==8));
                assert(get(x,y)==(hit && s==17 ? one : Row{}));
            }
            assert(!h(x,unit(191,18,1)));
            plus_in(w,top(x));
        }
        for(int s:{16,17})for(int n:{191,192,193})for(int x:P.group[n][s]){
            if(n==192)assert(!h(x,unit(191,18,1)));
            if(h(x,l)||h(x,r)||h(x,bottom)){
                assert(s==16);
                for(int i:{1,4,8,16})assert(!h(unit(192,15,i),x));
            }
            Row q=top(x);
            if(n==191)plus_in(q,get(x,bottom));
            assert(q.empty());
        }
        equations.add(w);
        // Second test of section 58.
        int out=test(193,14,17,1,{2,5,1});
        Row v;
        for(int x:{unit(192,14,2),unit(193,14,4),unit(193,14,1),unit(194,14,1)}){
            int n=P.cells[x].n;
            for(int s:{15,16})for(int m=n-1;m<=193;m++)
                for(int y:P.group[m][s])assert(!h(x,y));
            plus_in(v,get(x,out));
        }
        equations.add(v);
        cout<<"PASS both double Moore projections of section 58"<<endl;
    }

    // Check the input obstructions for the four tests of section 60.
    const Row a=col(186,12,1,unit(186,14,1));
    for(auto [n,s,mask,t]:vector<array<int,4>>{
            {191,14,1,17},{193,13,3,17},{185,13,3,16},{186,12,11,15}}) {
        if(t-s!=g)continue;
        bits(mask,[&](int i){
            int x=P.index(n,s,i);
            for(int j=s+1;j<t;j++)for(int m:{n-1,n})for(int y:P.group[m][j]){
                if(n==186 && (i==0 || i==3) &&
                    (y==unit(186,14,1)||y==unit(186,14,2))){
                    assert(get(x,y)==(i==0?a:one));
                }else assert(!h(x,y));
            }
        });
    }
    if(g==3){
        int out=test(191,14,17,4,{1,7,0});
        Row t=add(col(190,14,1,out),col(191,14,1,out));
        for(int b:{2,4})assert(col(191,14,b,out).empty());
        equations.add(t);

        for(int s=13;s<=15;s++)for(int x:P.group[185][s])
            assert(!h(x,unit(184,16,64)));
        out=test(185,13,16,2,{8,3,3});
        assert(col(184,13,8,out).empty() && col(186,13,2,out).empty());
        equations.add(add(col(185,13,3,out),col(186,13,1,out)));

        out=test(186,12,15,1,{28,15,3});
        for(int b:{4,8,16})assert(col(185,12,b,out).empty());
        assert(col(186,12,4,out).empty() && col(187,12,2,out).empty());
        assert(col(186,12,8,out).empty() && col(187,12,1,out).empty());
        for(int i:{1,2})equations.add(col(186,12,i,out));
        cout<<"PASS Moore projections at 191, 185 and 186"<<endl;
    }else{
        int y=test(193,13,17,1,{12,3,1});
        equations.add(add(add(col(192,13,12,y),col(193,13,1,y)),col(194,13,1,y)));
        equations.add(add(col(192,13,8,y),col(193,13,2,y)));
        cout<<"PASS Moore projections at 193"<<endl;
    }
}
#include "../67-chi/refine.hpp"
