// An obstruction from stem 201. All mask arguments are powers of two.
void check_late(const Computation& c) {
    auto Z=[](int s,Id b){return P.index(201,s,countr_zero(b));};
    auto X=[](int t,Id b){return P.index(200,t,countr_zero(b));};
    const Row one{0}, zero{};
    assert(P.group[201][19].size()==5);
    for (int s : {19,20,21})
        for (int z : P.group[201][s]) {
            bool on=z==Z(19,1);
            assert(order.height[z][X(22,4)]==int(on));
            if (on) assert(c.scalar(z,X(22,4))==one);
        }
    const vector<int> S={Z(19,2),Z(19,4),Z(19,8),Z(19,16),
                         Z(20,1),Z(20,4),Z(20,8),Z(20,16),Z(21,1)};
    const vector<int> T={X(23,2),X(23,16),X(25,1),X(25,4),X(26,2)};
    for (auto& layer : {S,T})
        for (int u : layer) for (int v : layer)
            assert(!order.height[u][v]);

    // The raw unit 2 has no obstruction through 23.
    for (int t=20; t<=23; ++t)
        for (int y : P.group[200][t]) assert(!order.height[Z(19,2)][y]);
    // Check that no unlisted corrections can reach the output tests.
    for (int y : T) {
        for (int s=20; s<P.cells[y].s; ++s)
            for (int z : P.group[201][s])
                if (find(S.begin(),S.end(),z)==S.end()) assert(!order.height[z][y]);
        for (int z : S) assert(order.height[z][y]<=1);
    }

    Row a=c.scalar(Z(20,1),X(25,1));
    Row b=c.scalar(Z(20,1),X(25,4));
    Row q=c.scalar(Z(20,1),X(23,16));
    Row d=c.scalar(Z(20,1),X(26,2));
    Row r=c.scalar(Z(20,8),X(26,2));
    Row na=a, nb=b, nr=r;
    plus_in(nr,one);
    plus_in(na,one);
    plus_in(nb,one);
    const vector<vector<Row>> matrix={
        {zero,zero,one,one,one},
        {zero,one,zero,one,nr},
        {zero,one,zero,one,r},
        {zero,one,one,one,nr},
        {one,q,a,b,d},
        {one,q,na,nb,d},
        {zero,one,zero,one,r},
        {zero,one,zero,zero,nr},
        {zero,zero,one,one,zero}
    };
    for (unsigned i=0; i<S.size(); ++i)
        for (unsigned j=0; j<T.size(); ++j)
            assert(c.scalar(S[i],T[j])==matrix[i][j]);
    cout << "PASS obstruction at X26 from Z19" << endl;
}
