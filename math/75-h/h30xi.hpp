// Include sigma_common.hpp in the driver.
namespace h30xi {
void run(const Computation& c) {
    using namespace sigma;
    MatrixTest m{c};
    auto X=[](int s,Id b){return cell(200,s,b);};
    auto Y=[](int s,Id b){return cell(199,s,b);};
    auto Z=[](int s,Id b){return cell(201,s,b);};
    auto check=[&](List I,List T,vector<pair<int,int>> ones){
        direct(I,T);
        for(auto [x,y]:ones){
            assert(count(I.begin(),I.end(),x));
            assert(count(T.begin(),T.end(),y));
        }
        for(int x:I)for(int y:T)
            assert(m.entry(x,y)==(count(ones.begin(),ones.end(),make_pair(x,y))?one:zero));
    };
    List I;append(I,200,30,31);
    assert(P.group[200][30].size()==7 && P.group[200][31].size()==3);
    check(I,{Y(32,4)},{{X(30,8),Y(32,4)}});
    List T;append(T,200,28,31);
    check({Z(27,4),Z(27,8),Z(28,8),Z(29,1)},T,
          {{Z(27,4),X(30,32)},{Z(27,8),X(30,16)},{Z(28,8),X(30,64)},
           {Z(27,8),X(31,2)},{Z(27,8),X(31,4)},
           {Z(29,1),X(31,2)},{Z(29,1),X(31,4)}});
    I={X(30,1),X(30,2),X(30,4)};
    append(I,200,31,31);
    ac(I);
    append(I,200,32,33);
    check(I,{Y(33,8),Y(34,32)},
           {{X(31,1),Y(33,8)},{X(31,2),Y(33,8)},{X(31,4),Y(33,8)},{X(31,1),Y(34,32)}});
    I={X(30,1),X(30,2),X(30,4)};
    append(I,200,32,33);
    T={Y(34,4)};append(T,200,31,34);
    check(I,T,{{X(32,16),Y(34,4)},{X(32,1),X(34,1)},
               {X(32,128),X(34,4)},{X(32,16),X(34,8)},{X(32,128),X(34,8)}});
    T.clear();append(T,200,33,34);
    check({Z(32,1),Z(32,16)},T,
          {{Z(32,1),X(34,1)},{Z(32,16),X(34,4)},{Z(32,16),X(34,8)}});
    cout<<"PASS Q(27;30,34;35) in degree 200 is elementary"<<endl;
}
}
