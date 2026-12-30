// The first double and the product of a partial Moore extension.
void double13(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    auto Q=[](int s,Id b){return cell(197,s,b);};
    auto T=[](int s,Id b){return cell(198,s,b);};
    auto Y=[](int s,Id b){return cell(199,s,b);};
    auto X=[](int s,Id b){return cell(200,s,b);};
    auto get=[](int n,int a,int b){List v;append(v,n,a,b);return v;};
    List S=get(198,12,16);
    auto row=[&](int y,List support){
        direct(S,{y});
        for(int x:S)assert(t.entry(x,y)==(count(support.begin(),support.end(),x)?one:zero));
    };
    row(Q(16,64),{T(13,2)});erase(S,T(13,2));
    row(Q(17,128),{T(14,1)});erase(S,T(14,1));
    row(Q(17,32),{T(12,1),T(14,16)});
    List I=S;append(I,198,17,19);
    direct(I,{Q(18,16),Q(20,2)});
    for(int x:I)if(x!=T(12,1)&&x!=T(14,16)){
        assert(t.entry(x,Q(18,16))==t.entry(x,Q(20,2)));
    }
    append(S,198,17,17);
    S.push_back(Y(12,1));S.push_back(Y(14,2));
    List O=get(198,13,17);
    O.push_back(T(18,2));direct(S,O);
    for(int x:S)for(int y:O){
        if(y==T(18,2)&&(x==T(12,1)||x==T(14,16)||x==Y(12,1)))continue;
        if(y==T(17,4)&&(x==T(12,1)||x==Y(12,1)))continue;
        bool v=(x==T(12,1)||x==Y(12,1))&&(y==T(16,128)||y==T(17,32));
        v|=(x==Y(12,1)||x==T(14,16))&&y==T(16,1024);
        v|=x==Y(14,2)&&(y==T(17,4)||y==T(18,2));
        assert(t.entry(x,y)==(v?one:zero));
    }
    cout<<"PASS extension of t over the Moore source through 17"<<endl;
    // On the desuspended coextension, the lower cells use the
    // second Milnor coefficient at degree three and Sq^2.
    S=get(197,20,20);append(S,198,18,20);
    S.push_back(X(17,16));append(S,200,18,20);
    O=get(199,18,20);O.push_back(Y(21,8));
    direct(S,O);
    for(int x:S)for(int y:O){
        bool v=(x==T(19,2)||x==T(19,4)||x==T(19,32)||x==X(17,16))&&y==Y(20,4);
        v|=(x==Q(20,2)||x==T(18,2))&&y==Y(21,8);
        v|=x==X(18,4)&&(y==Y(20,1)||y==Y(21,8));
        assert(t.entry(x,y,P.degree(x,y)==3)==(v?one:zero));
    }
    cout<<"PASS residual obstruction on Q20[2] via Y21[8]"<<endl;
}
