#include "../55-joint21/check_power21.hpp"

// M denotes the ordinary cell of stem 197. Use bottom-first Moore order.
void check(const Computation& c){
    auto cell=[](int n,int s,Id b){
        assert(has_single_bit(b));
        return P.index(n,s,countr_zero(b));
    };
    auto M=[&](int s,Id b){return cell(197,s,b);};
    auto T=[&](int s,Id b){return cell(198,s,b);};
    auto Y=[&](int s,Id b){return cell(199,s,b);};
    auto X=[&](int s,Id b){return cell(200,s,b);};
    auto Z=[&](int s,Id b){return cell(201,s,b);};
    auto append=[](vector<int>& v,int n,int a,int b){
        for(int s=a;s<=b;++s)for(int x:P.group[n][s])v.push_back(x);
    };
    auto ac=[](const vector<int>& v){
        for(int x:v)for(int y:v)assert(!order.height[x][y]);
    };
    auto direct=[&](const vector<int>& S,const vector<int>& D){
        vector<int> A,B;
        for(int x:S)for(int y:D)if(order.height[x][y]){
            assert(order.height[x][y]==1);
            A.push_back(x);B.push_back(y);
        }
        ac(A);ac(B);
    };
    const Row zero,one{0};
    auto entry=[&](int x,int y){
        Row v;
        if(order.height[x][y]){
            int d=P.degree(x,y);
            assert(order.height[x][y]==1 && 0<=d && d<=3);
            assert(P.gap(x,y)<=max_gap && d<=c.stored_width(P.gap(x,y)));
            for(auto& [k,r]:c.operation(x,y))
                if(k==alg.base[d])plus_in(v,c.equations.reduce(r));
        }
        return v;
    };
    auto both=[](Row a,const Row& b){plus_in(a,b);return a;};
    vector<int> A{Y(18,2),Y(18,32),Y(19,2),Y(20,2)},B;
    append(B,198,19,24);
    ac(A);direct(A,B);
    for(int x:A)for(int y:B){
        Row r=entry(x,y);
        if(x==Y(18,2) && (y==T(22,2)||y==T(22,4)||y==T(23,4)||y==T(23,8)))continue;
        bool bit=(x==Y(18,32)&&(y==T(22,2)||y==T(22,4)))||
                 (x==Y(19,2)&&y==T(22,2))||
                 (x==Y(20,2)&&(y==T(22,4)||y==T(23,4)||y==T(23,8)));
        assert(r==(bit?one:zero));
    }
    assert(entry(Y(18,2),T(23,4))==entry(Y(18,2),T(23,8)));
    for(int y:P.group[198][21])assert(entry(Y(19,1),y)==zero);
    for(int x:{Y(18,2),Y(18,32),Y(19,1)})
        for(int y:P.group[200][P.cells[x].s+1]){
            int m=x==Y(18,32)?0:12;
            assert(entry(x,y)==((m>>P.cells[y].i&1)?one:zero));
        }
    cout<<"PASS ordinary lifts and two primary eta products"<<endl;

    vector<int> E{M(22,2),M(23,8),T(21,4),T(23,4),T(23,8)};
    vector<int> C{T(18,4),T(18,8),Y(18,64)};
    for(int n:{198,199})append(C,n,19,22);
    vector<int> S=C;
    for(int x:{X(17,16),X(17,2),Z(17,2),X(18,2)})S.push_back(x);
    vector<int> D;
    for(int n:{199,200})append(D,n,18,21);
    auto U=D;U.insert(U.end(),E.begin(),E.end());
    direct(S,U);
    for(int x:C){
        assert(entry(x,E[0])==(x==T(19,2)?one:zero));
        assert(entry(x,E[1])==((x==T(19,4)||x==T(19,8)||x==T(20,1))?one:zero));
        bool p=x==T(19,2)||x==T(19,4)||x==T(19,32)||x==Y(19,4)||x==Y(19,16);
        assert(entry(x,E[2])==(p?one:zero));
        bool q=x==T(19,2)||x==T(19,8)||x==T(19,32)||x==T(20,1)||x==Y(19,1)||x==Y(19,16);
        assert(both(entry(x,E[3]),entry(x,E[4]))==(q?one:zero));
    }
    cout<<"PASS four tests on the Moore lift through grade 23"<<endl;

    // Each row gives Y20, Y21, X19, X20, X21 respectively.
    map<int,array<int,5>> columns{
        {T(18,8), {0,0,4,0,58}}, {Y(18,64), {0,0,4,0,58}},
        {T(19,2), {4,0,0,0,0}}, {T(19,4), {4,4,0,0,0}},
        {T(19,8), {0,4,0,0,0}}, {T(19,32), {4,0,0,0,0}},
        {T(20,1), {0,16,0,0,32}},
        {Y(19,1), {0,0,0,12,0}}, {Y(19,4), {0,0,0,4,0}},
        {Y(19,16), {0,0,0,8,0}},
        {X(17,16), {4,20,4,0,40}}, {X(17,2), {0,0,4,0,58}},
        {Z(17,2), {0,0,0,8,50}}, {X(18,2), {0,20,0,0,32}}
    };
    for(int x:S)for(int y:D){
        // Terms with a wrong source dimension have no entry in this map.
        if(P.cells[x].n==199 && P.cells[y].n==199)continue;
        auto [n,s,i]=tuple{P.cells[y].n,P.cells[y].s,P.cells[y].i};
        int mask=n==199?(s<20?0:columns[x][s-20]):(s<19?0:columns[x][s-17]);
        assert(entry(x,y)==((mask>>i&1)?one:zero));
    }
    cout<<"PASS product on the Moore source and all nulling columns"<<endl;
    // One supplementary bottom relation in the same coordinates as section 55.
    check_power21(c);
    assert(entry(Y(21,8),T(27,2))==entry(Y(21,16),T(27,2)));
    cout<<"PASS extra equality for bottom masks 12 and 24"<<endl;
}
