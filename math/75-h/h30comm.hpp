// Called by h30invol on the same unshifted signed diagram.
namespace h30comm {
void run(const Computation& c) {
    using namespace sigma;
    MatrixTest m{c};
    auto X=[](int s,Id b){return cell(200,s,b);};
    auto Y=[](int s,Id b){return cell(199,s,b);};
    auto Z=[](int s,Id b){return cell(201,s,b);};
    auto W=[](int s,Id b){return cell(202,s,b);};
    auto check=[&](List I,List T,vector<pair<int,int>> terms){
        direct(I,T);
        for(auto [x,y]:terms){
            assert(count(I.begin(),I.end(),x));
            assert(count(T.begin(),T.end(),y));
        }
        for(int x:I)for(int y:T)
            assert(m.entry(x,y)==(count(terms.begin(),terms.end(),make_pair(x,y))?one:zero));
    };
    List I{X(30,1),X(30,2)},T;
    append(I,200,32,33);
    check(I,{Y(34,1),Y(34,4),Y(34,8),Y(34,64)},{
        {X(32,2),Y(34,1)},{X(32,16),Y(34,4)},{X(32,32),Y(34,8)},
        {X(32,32),Y(34,64)},{X(32,128),Y(34,64)}});
    for(int b:{2,16,32,128})I.erase(find(I.begin(),I.end(),X(32,b)));
    append(T,201,31,34);
    check(I,T,{{X(32,1),Z(34,2)},{X(32,8),Z(34,2)},
               {X(32,1),Z(34,8)},{X(32,64),Z(34,8)},{X(32,256),Z(34,8)},
               {X(33,1),Z(34,16)},{X(33,8),Z(34,32)}});
    check({W(31,8),W(31,16),W(31,32),W(32,4)},T,{
        {W(31,8),Z(34,8)},{W(31,16),Z(34,32)},{W(31,32),Z(34,16)},
        {W(31,32),Z(34,32)},{W(32,4),Z(34,2)}});

    I={X(27,2),X(27,64),X(28,4),X(29,1)};
    T.clear();append(T,199,28,29);append(T,200,28,29);
    check(I,T,{});
    T={Y(31,1),Y(31,8),Y(31,32),Y(31,64)};append(T,199,28,30);
    check(I,T,{{X(28,4),Y(30,16)},{X(27,2),Y(31,32)},{X(27,64),Y(31,64)},
               {X(28,4),Y(31,64)},{X(29,1),Y(31,8)}});
    I.clear();append(I,199,32,33);
    T.clear();append(T,200,33,34);
    check(I,T,{{Y(32,2),X(34,2)},{Y(32,4),X(34,4)},{Y(32,8),X(34,8)}});

    List J=I;append(J,200,30,32);
    check(J,{Y(32,4),Y(33,2)},{{X(30,8),Y(32,4)},{X(30,1),Y(33,2)},
                               {X(30,2),Y(33,2)}});
    append(I,200,31,33);
    check(I,{Y(33,8),Y(34,32)},{{X(31,1),Y(33,8)},{X(31,2),Y(33,8)},
               {X(31,4),Y(33,8)},{X(31,1),Y(34,32)},{Y(32,2),Y(34,32)}});
    I={Y(31,8),Y(31,16)};
    append(I,199,32,33);
    check(I,{cell(198,34,32)},{{Y(31,16),cell(198,34,32)}});
    cout<<"PASS right products and Moore corrections for the second test"<<endl;
}
}
