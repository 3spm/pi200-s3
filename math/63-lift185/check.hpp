// The first vector at (185,14) has been replaced by the old mask 25.
void check(const Computation& c) {
    auto cell=[](int n, int s, unsigned u) {
        assert(has_single_bit(u));
        return P.index(n,s,countr_zero(u));
    };
    auto X=[&](int s, unsigned b){return cell(185,s,b);};
    auto Y=[&](int s, unsigned b){return cell(184,s,b);};
    vector<int> inputs{X(14,1), X(16,1), X(17,4), X(17,16), X(16,4), X(15,1)};
    auto antichain=[](const vector<int>& v) {
        for (int x:v) for (int y:v) assert(!order.height[x][y]);
    };
    antichain(inputs);
    vector<int> outputs;
    for (int s=15; s<=20; ++s) for (int y:P.group[184][s]) {
        bool used=false;
        for (int x:inputs) if (order.height[x][y]) {
            assert(order.height[x][y]==1);
            used=true;
        }
        if (used) outputs.push_back(y);
    }
    antichain(outputs);
    auto sum=[](Row r,const Row& q){plus_in(r,q);return r;};
    auto at=[&](int col,int t,unsigned u){
        return c.scalar(inputs.at(col),Y(t,u));
    };
    const Row zero{}, one{0};
    Row a=at(0,18,32), b=at(0,19,2), h=at(0,19,4);
    Row f=at(0,20,4), g=at(0,20,8), k=at(1,20,8);
    // Record all direct entries. An empty interval has coefficient zero.
    map<int,vector<Row>> table{
        {Y(18,32), {a,one,zero,zero,zero,zero}},
        {Y(19,2),  {b,zero,one,one,one,zero}},
        {Y(19,4),  {h,zero,zero,one,one,zero}},
        {Y(19,8),  {a,one,zero,zero,zero,zero}},
        {Y(19,16), {sum(a,b),one,one,one,one,zero}},
        {Y(20,2),  {sum(a,b),one,one,one,one,zero}},
        {Y(20,4),  {f,one,one,zero,one,zero}},
        {Y(20,8),  {g,k,one,zero,zero,one}}
    };
    for (int s=15; s<=20; ++s) for (int y:P.group[184][s]) {
        for (int j=0; j<int(inputs.size()); ++j) {
            int x=inputs[j];
            Row r=order.height[x][y] ? c.scalar(x,y) : zero;
            assert(r==(table.count(y) ? table.at(y)[j] : zero));
        }
    }
    // The only product required for a solution is the last correction.
    for (int v=0; v<64; ++v) {
        int A=v&1, B=v>>1&1, H=v>>2&1, F=v>>3&1, G=v>>4&1, K=v>>5&1;
        int U=A, V=B^H, W=F^U^V, D=H^W, E=G^(K&U)^V;
        assert(!(A^U) && !(B^V^D^W) && !(H^D^W));
        assert(!(A^B^U^V^D^W) && !(F^U^V^W) && !(G^(K&U)^V^E));
    }
    cout << "PASS antichains, all scalar entries and lifts through grade 20" << endl;
}
