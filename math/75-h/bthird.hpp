void check(const Computation& c) {
    fourth(c);
    using namespace sigma;
    MatrixTest t{c};
    const int x=cell(188,16,1),y=cell(192,19,4);
    const int a=cell(193,17,2),b=cell(195,21,1);
    const int q=cell(201,18,1),w=cell(200,22,2);
    assert(h(q,w)==1 && h(a,b)==1 && h(x,y)==1);
    assert(P.degree(x,y)==5 && alg.count[5]==2);
    assert(P.degree(a,b)==3 && alg.count[3]==2);
    assert(t.entry(x,y,1)==zero && t.entry(a,b,0)==zero);
    Row r=t.entry(x,y);
    plus_in(r,one);
    assert(r==t.entry(q,w) && r==t.entry(a,b,1));
    cout<<"PASS B is one plus the coefficient of Sq5 at span three"<<endl;
}
