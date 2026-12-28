// Two partial lifts to grade 22 in stem 202 and a fourth incoming column.
void check(const Computation& c) {
    const Row one{0},zero;
    auto W=[](int s,Id b){return P.index(202,s,countr_zero(b));};
    auto bit=[](int x){return 1u<<P.cells[x].i;};
    auto ac=[](const vector<int>& S){
        for(int x:S)for(int y:S)assert(!order.height[x][y]);
    };
    auto verify=[&](const vector<int>& S, Id mask,Id free){
        ac(S);
        vector<int> T;
        Row common;
        for(int t=19;t<=22;++t)for(int y:P.group[201][t]){
            Row sum;
            bool used=false;
            for(int x:S)if(order.height[x][y]){
                assert(order.height[x][y]==1);
                plus_in(sum,c.scalar(x,y));
                used=true;
            }
            if(used) T.push_back(y);
            if(t==22 && (bit(y)&free)) {
                plus_in(common,sum);
            } else {
                assert(sum==((t==22 && (bit(y)&mask)) ? one : zero));
            }
        }
        ac(T);
        assert(common.empty());
    };
    verify({W(19,1),W(19,16)},0,10);
    verify({W(18,1)},16,10);
    verify({W(19,16)},16,10);
    verify({W(19,2)},4,10);
    verify({W(20,1)},10,0);
    for(int t=18;t<=21;++t)for(int y:P.group[201][t]){
        int x=W(17,1);
        if(t==21 && bit(y)==2) {
            assert(order.height[x][y]==1 && c.scalar(x,y)==one);
        } else {
            assert(!order.height[x][y]);
        }
    }
    cout<<"PASS W19[17] and W18[1] lift through 22"<<endl;
}
