// Ordinary placement and equations of compat.py.
void check(const Computation& c){
    using namespace sigma;
    const MatrixTest m{c};
    auto X=[](int s,Id b){return cell(200,s,b);};
    auto Z=[](int s,Id b){return cell(201,s,b);};
    auto W=[](int s,Id b){return cell(202,s,b);};
    const int z=Z(13,8),u=Z(14,16),v=Z(14,8),w=Z(15,1);
    const int p=W(13,2),q=W(13,1),t=W(14,2),l=W(15,1),o=W(16,2);
    List I{z,Z(13,32),p,q,t},J;
    append(I,201,14,17);
    append(J,201,14,17);
    for(Id b:{1,2,4,8,128})J.push_back(Z(18,b));
    const int F=X(16,4),G=X(17,2),H=X(17,4);
    J.insert(J.end(),{F,G,H});
    direct(I,J);
    for(int i:I){
        for(int j:J){
            if(h(i,j))for(int a:I)assert(!h(a,i));
            if(j==Z(17,4)||j==Z(18,4)||j==Z(18,8))continue;
            bool bit=false;
            if(j==F)bit=(i==u);
            if(j==G)bit=(i==u||i==v||i==w);
            if(j==H)bit=(i==u||i==v||i==z);
            if(j==Z(15,8))bit=(i==z||i==p);
            if(j==Z(16,8))bit=(i==z||i==p||i==u);
            if(j==Z(17,1)||j==Z(18,2))
                bit=(i==z||i==p||i==u||i==v||i==w);
            if(j==Z(18,128))bit=(i==Z(17,2));
            assert(m.entry(i,j)==(bit?one:zero));
        }
        Row b=m.entry(i,Z(18,4));plus_in(b,m.entry(i,Z(18,8)));
        assert(b==(i==p||i==z?one:zero));
        assert(!h(i,t)&&!h(i,q)&&!h(i,p));
    }
    assert(m.entry(t,Z(17,4))==one);
    List K;
    append(K,201,14,18);
    erase(K,Z(18,64));
    direct({q,t,l},K);
    for(int i:{q,t,l}){
        for(int j:K){
            if(j==Z(17,4)||j==Z(18,4)||j==Z(18,8)||j==Z(18,16))continue;
            assert(m.entry(i,j)==(i==q&&j==Z(18,32)?one:zero));
        }
        assert(m.entry(i,Z(18,4))==m.entry(i,Z(18,8)));
    }
    assert(!h(l,Z(17,4))&&!h(l,Z(18,4))&&!h(l,Z(18,8)));
    assert(m.entry(l,Z(18,16))==one);
    K.push_back(Z(18,64));
    direct({o},K);
    for(int j:K)assert(m.entry(o,j)==(j==Z(18,64)?one:zero));
    // Two short sources and the change of lift on Z17[2].
    for(int a:{Z(16,1),Z(16,16),Z(17,2)}){
        List out;
        append(out,200,17,19);
        append(out,201,17,18);
        direct({a},out);
        for(int j:out){
            const bool b=(a==Z(16,1)&&(j==Z(17,4)||j==X(19,2)))
                ||(a==Z(16,16)&&j==X(19,4))||(a==Z(17,2)&&j==Z(18,128));
            assert(m.entry(a,j)==(b?one:zero));
        }
    }
    cout<<"PASS doubles on Z13[40] and all later changes through 18, "
          "with the two short sources and the free change on Z17[2]"<<endl;
}
