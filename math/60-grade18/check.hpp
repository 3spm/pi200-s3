#include "incoming.hpp"

// All operations here use unshifted placement, in the gauge of section 45.
void check(const Computation& c) {
    auto u=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto X=[&](int s,Id b){return u(200,s,b);};
    auto Y=[&](int s,Id b){return u(199,s,b);};
    auto Z=[&](int s,Id b){return u(201,s,b);};
    auto h=[](int x,int y){return order.height[x][y];};
    auto ac=[&](const vector<int>& S){
        for(int x:S)for(int y:S)assert(!h(x,y));
    };
    auto get=[&](int x,int y) {
        if(!h(x,y))return Row{};
        int d=P.degree(x,y);
        assert(0<=d && d<=2 && h(x,y)<=2);
        const auto& op=c.operation(x,y);
        if(op.empty())return Row{};
        assert(op.size()==1 && op.front().first==alg.base[d]);
        return c.equations.reduce(op.front().second);
    };
    auto sum=[](initializer_list<Row> terms){
        Row r;for(const auto& z:terms)plus_in(r,z);return r;
    };
    auto col=[&](int n,int s,Id mask,int y) {
        Row r;
        bits(mask,[&](int i){
            int x=P.index(n,s,i);
            assert(h(x,y)<=1);
            plus_in(r,get(x,y));
        });
        return r;
    };
    const Row zero{},one{0};
    const Row p=c.equations.reduce({ring.variable(30,2409)});
    const Row e=c.equations.reduce({ring.variable(30,1011),ring.variable(30,1012)});
    const int target=u(193,17,1);
    const Row v=sum({col(192,14,2,target),col(193,14,5,target),col(194,14,1,target)});
    const Row w=sum({col(192,15,29,u(192,18,8)),col(192,15,29,u(192,18,16))});
    const Row r=col(202,13,1,u(202,15,32));

    // For n=186 there is a parameter in the second obstruction.
    // Use the input 1 + a*8, or the separate input 2.
    const Row a=col(186,12,1,u(186,14,1));
    for(auto [n,s,mask,t]:vector<array<int,4>>{
            {191,14,1,17},{193,13,3,17},{185,13,3,16},{186,12,11,15}}) {
        bits(mask,[&](int i){
            int x=P.index(n,s,i);
            for(int j=s+1;j<t;j++)for(int m:{n-1,n})for(int y:P.group[m][j]){
                if(n==186 && (i==0 || i==3) &&
                    (y==u(186,14,1) || y==u(186,14,2))){
                    assert(h(x,y)==1 && get(x,y)==(i==0?a:one));
                }else assert(!h(x,y));
            }
        });
    }
    // The sole exception to the vanishing comparison on target symbols.
    for(int s=13;s<=15;s++)for(int x:P.group[185][s])
        assert(!h(x,u(184,16,64)));

    // Test one top coordinate on each smash, allowing all corrections.
    auto corrections=[&](int n,int s,int t,int bit,array<int,3> inputs) {
        int y=u(n,t,bit);
        vector<int> S;
        for(int m=n-1;m<=n+1;m++)for(int j=s;j<t;j++)for(int x:P.group[m][j]){
            if(j==s && !(inputs[m-n+1]>>P.cells[x].i&1))continue;
            if(!h(x,y))continue;
            assert(h(x,y)==1);
            S.push_back(x);
            if(j==s)continue;
            if(n==193){
                assert(j==14 && (m==192 || m==193));
                Row q=p;
                if(x==u(193,14,1))q=v;
                if(x==u(193,14,2))q=sum({w,p});
                assert(get(x,y)==q);
            }else{
                assert(n==185 && x==u(184,14,8));
                assert(get(x,y)==r);
            }
        }
        ac(S);
    };
    corrections(191,14,17,4,{1,7,0});
    int out=u(191,17,4);
    assert(sum({col(190,14,1,out),col(191,14,1,out)})==r);
    for(int b:{2,4})assert(col(191,14,b,out).empty());
    corrections(193,13,17,1,{12,3,1});
    Row A=sum({col(192,13,12,target),col(193,13,1,target),col(194,13,1,target)});
    Row B=sum({col(192,13,8,target),col(193,13,2,target)});
    corrections(185,13,16,2,{8,3,3});
    out=u(185,16,2);
    assert(col(184,13,8,out).empty() && col(186,13,2,out).empty());
    Row D=sum({col(185,13,3,out),col(186,13,1,out)});
    corrections(186,12,15,1,{28,15,3});
    out=u(186,15,1);
    for(int b:{4,8,16})assert(col(185,12,b,out).empty());
    assert(col(186,12,4,out).empty() && col(187,12,2,out).empty());
    assert(col(186,12,8,out)==r && col(187,12,1,out)==r);
    Row E=col(186,12,1,out), F=col(186,12,2,out);
    cout<<"PASS double Moore tests at 191, 193, 185 and 186"<<endl;

    const int l=X(14,4), m=X(14,64), y18=X(18,8), y19=X(19,8);
    const vector<int> J{Y(17,2),Y(18,8)};
    ac(J);
    for(int z:J) {
        for(int x:{l,m})assert(h(x,z)==1 && get(x,z)==one);
        assert(h(z,y19)==1 && get(z,y19)==one);
    }
    // The grade-14 normalization can use the extra pinch Z14[6].
    for(int x:{Z(14,2),Z(14,4)})for(int j=15;j<=17;j++)
        for(int y:P.group[200][j])assert(!h(x,y));
    for(int x:{l,m,X(14,8),X(14,32),Z(14,2),Z(14,4)})
        for(int n:{200,201})for(int y:P.group[n][15])
            if(h(x,y))assert(y==X(15,256) || y==Z(15,16));

    // Test X18[8] and the later sum separately. Grade 19 in the
    // correction list allows every possible ordinary input to Y20.
    for(const vector<int>& T:vector<vector<int>>{{y18},{y19,Y(19,8),Y(20,1)}}){
        bool first=T.front()==y18;
        ac(T);
        vector<int> S{l,m,X(14,8),X(14,32),Z(14,2),Z(14,4)};
        for(int n:{200,201})for(int j=15;j<=(first?17:19);j++)
            for(int x:P.group[n][j])if(x!=X(15,128) &&
                (n==200 || j>15 || x==Z(15,1)))S.push_back(x);
        vector<int> used;
        map<int,Row> q;
        for(int x:S){
            bool any=false;
            for(int y:T)if(h(x,y)){
                any=true;
                vector<int> middle;
                c.middle(x,y,left_stem,right_stem,[&](int z){middle.push_back(z);});
                if((x==l || x==m) && y==y19){
                    sort(middle.begin(),middle.end());
                    auto expected=J;
                    sort(expected.begin(),expected.end());
                    assert(h(x,y)==2 && middle==expected);
                }else assert(h(x,y)==1 && middle.empty());
                plus_in(q[x],get(x,y));
            }
            if(any){
                assert(x!=X(15,256) && x!=Z(15,16));
                assert(P.cells[x].s<=18);
                used.push_back(x);
            }
            if(P.cells[x].s>=16)assert(q[x].empty());
        }
        ac(used);
        Row b65=sum({q[X(15,1)],q[X(15,64)]});
        assert(b65==(first?sum({e,w}):r));
        assert(q[X(15,2)]==(first?v:zero));
        assert(sum({q[X(15,4)],q[Z(15,1)]})==(first?sum({w,p}):zero));
        assert(q[X(15,8)]==(first?p:zero));
        for(int b:{16,32,256})assert(q[X(15,b)].empty());
        assert(sum({q[X(14,8)],q[Z(14,2)],q[Z(14,4)],b65})==
               (first?A:sum({D,E,p,r})));
        assert(q[X(14,32)]==(first?B:F));
        Row residual=sum({q[l],q[m],b65});
        if(first){
            assert(ring.product(v,residual)==residual);
        }else{
            assert(residual.empty());
            assert(q[Z(14,4)].empty() && q[Z(15,1)]==one);
            assert(get(X(18,4),y19)==one && get(X(18,4),Y(20,1))==one);
        }
    }
    cout<<"PASS common corrections on the normalized halves, grades 14 and 15"<<endl;
    check_incoming18(c);
}
