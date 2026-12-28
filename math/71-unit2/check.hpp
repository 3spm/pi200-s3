void check(const Computation& c) {
    auto p=[](Id i){return ring.variable(30,i);};
    assert(c.equations.reduce({0,p(1158),p(1011),p(1012)}).empty());
    assert(c.equations.reduce({p(2330),p(1011),p(1012)}).empty());
    cout<<"PASS p1158 + p1011 + p1012 = 1 and p2330 = p1011 + p1012"<<endl;
}
