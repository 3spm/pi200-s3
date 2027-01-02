// Additional tests on the normalized c from A18[5].
void n21_out(const Computation& c){
    using namespace sigma;
    MatrixTest m{c};
    auto B=[](int s,Id b=1){return cell(193,s,b);};
    auto X=[](int s,Id b=1){return cell(200,s,b);};
    auto Z=[](int s,Id b=1){return cell(201,s,b);};
    const List extra{B(27,8),B(28)};
    List T; append(T,200,27,29);
    for(int x:extra)for(int y:T){
        if(y==X(29,16))continue;
        assert(h(x,y)<=1);
        assert(m.entry(x,y)==(x==B(27,8)&&y==X(29,8)?one:zero));
    }
    // The old projection through 28 needs no new terms.
    for(int x:extra)for(int y:P.group[200][28])assert(!h(x,y));
    direct({Z(27)},T);
    m.column(Z(27),200,28,0);m.column(Z(27),200,29,8);
    List I{B(26,2)};append(I,193,27,29); append(I,201,26,29);
    int t=X(30);
    direct(I,{t});
    for(int x:I){
        if(h(x,t))for(int z:I)assert(!h(z,x)&&!h(t,z));
        assert(m.entry(x,t)==(x==B(27,8)?one:zero));
    }
    cout<<"PASS the bit at X30[1] on the residual cone"<<endl;
}
