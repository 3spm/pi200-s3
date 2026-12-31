#include "../66-hidden19/sigma_common.hpp"

void check(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    auto B=[](int s,Id i){return cell(194,s,i);};
    auto T=[](int s,Id i){return cell(195,s,i);};
    auto U=[](int s,Id i){return cell(196,s,i);};
    auto V=[](int s,Id i){return cell(197,s,i);};
    auto block=[](int n,int a,int b){
        List v;
        append(v,n,a,b);
        return v;
    };
    auto except=[](List v,int x){
        auto it=find(v.begin(),v.end(),x);
        assert(it!=v.end());
        v.erase(it);
        return v;
    };
    auto table=[&](const List& I,const List& O,const vector<pair<int,int>>& ones){
        auto contains=[](const List& l,int x){return find(l.begin(),l.end(),x)!=l.end();};
        for(auto [x,y]:ones)assert(contains(I,x)&&contains(O,y));
        direct(I,O);
        List S,R;
        for(int x:I)for(int y:O){
            assert(t.entry(x,y)==(find(ones.begin(),ones.end(),make_pair(x,y))==ones.end()?zero:one));
            if(h(x,y)){S.push_back(x);R.push_back(y);}
        }
        for(int x:S){
            for(int y:I)assert(!h(y,x));
            for(int y:R)assert(!h(y,x));
        }
    };
#ifdef RESIDUAL_LOW
    // T19[4] is hit by a class whose product vanishes through 17.
    List I{U(15,16),U(16,2)},O=block(195,16,19);
    ac(I);
    table(I,O,{{I[0],T(18,8)},{I[1],T(18,8)},{I[0],T(19,4)}});
    I.push_back(cell(198,15,2));
    ac(I);
    table(I,block(197,16,17),{{I[1],V(17,8)},{I[2],V(17,8)}});
    // The connecting change on T20[8] also has this property.
    int q=U(16,1);
    List D=block(195,17,19);
    D.push_back(T(20,8));
    table({q},D,{{q,T(20,8)}});
    table({q},block(197,17,17),{});
    cout<<"PASS the connecting changes on T19 and T20 preserve eta from 18"<<endl;
#else
    table(block(197,17,17),{U(19,2)},{{V(17,1),U(19,2)}});
    List d=block(196,20,20);
    d.push_back(U(21,4));
    table(block(197,18,19),d,{{V(18,1),U(20,16)},{V(18,4),U(20,16)},
                                {V(18,8),U(20,4)},{V(18,1),U(21,4)}});
    cout<<"PASS d2 from V17 and V18 and the U21[4] test from V18 and V19"<<endl;
    // Initial equations for t from 19 and the half from 18.
    table(block(195,19,20),{B(21,4)},{{T(19,1),B(21,4)}});
    List A=block(195,19,19);
    A.push_back(U(18,8));
    append(A,196,19,19);
    append(A,197,18,19);
    table({U(18,8)},block(196,19,19),{});
    table(A,{U(20,2)},{{T(19,1),U(20,2)},{T(19,2),U(20,2)}});
    cout<<"PASS T19[1] and T19[2] tests"<<endl;
    // A relative eta null through 23 for the residual, with its chosen next bit.
    List J=block(195,21,23);
    J.push_back(V(20,1));
    List K=block(196,21,23);
    K.push_back(U(24,4));
    table(J,K,{{T(21,4),U(22,2)},{V(20,1),U(22,2)},{T(23,1),U(24,4)}});
    for(int x:J)assert(!h(x,V(20,1))&&!h(x,T(23,1)));
    cout<<"PASS eta residual at U24[4] from T23[1]"<<endl;
    // The given Moore extension starts on the allowed cells.
    List M{U(18,8)};
    append(M,196,19,23);
    append(M,197,18,23);
    for(int i:{1,4,8})M=except(M,V(18,i));
    table(M,{U(20,16),U(21,4)},{{U(19,2),U(20,16)},{U(20,1),U(21,4)}});
    M=except(except(M,U(19,2)),U(20,1));
    vector<pair<int,int>> ones;
    for(int x:{V(19,16),U(20,16),U(21,4)})for(int y:{U(23,1),U(24,4)})ones.emplace_back(x,y);
    table(M,{U(23,1),U(24,4)},ones);
    cout<<"PASS double after a prescribed null through 23 has zero bit 4 at U24"<<endl;
    // Keep T22[1] until after the removal of T21[6].
    List E=block(195,21,27);
    table(E,{B(23,2)},{{T(21,8),B(23,2)}});
    for(int i:{1,8,16})E=except(E,T(21,i));
    E=except(E,T(23,1));
    table(E,{B(24,8),B(25,8)},{{T(22,4),B(24,8)},{T(23,4),B(25,8)}});
    E=except(except(E,T(22,4)),T(23,4));
    table(E,{B(25,32)},{{T(23,16),B(25,32)}});
    E=except(E,T(23,16));
    table(E,{B(27,16),B(28,8)},{{T(24,4),B(27,16)},{T(24,4),B(28,8)},
                                      {T(21,2),B(28,8)},{T(21,4),B(28,8)}});
    E=block(195,22,24);
    table(E,{B(24,8)},{{T(22,4),B(24,8)}});
    E=except(except(E,T(22,4)),T(22,1));
    table(E,{B(25,2)},{{T(22,2),B(25,2)}});
    E=except(block(195,23,27),T(23,1));
    table(E,{B(25,8),B(25,32)},{{T(23,4),B(25,8)},{T(23,16),B(25,32)}});
    E=except(except(E,T(23,4)),T(23,16));
    table(E,{B(26,4)},{{T(23,8),B(26,4)}});
    E=except(E,T(23,8));
    table(E,{B(28,1),B(28,4)},{{T(25,1),B(28,1)},{T(25,1),B(28,4)},{T(23,2),B(28,4)}});
    cout<<"PASS reduction of the residual to a start at 24"<<endl;
#endif
}
