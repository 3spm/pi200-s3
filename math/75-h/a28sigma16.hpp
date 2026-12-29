// Through 17 we need every correction on B12, B13, B14 and B15.
// The terminal coordinate 32 in N18 is removable by B16[1].
void check(const Computation& c){
    auto B=[](int s,Id b){return P.index(185,s,countr_zero(b));};
    auto h=[](int x,int y){return order.height[x][y];};
    vector<int> inputs{B(12,16),B(14,2),B(14,4)};
    assert(P.group[185][15].size()==5);
    for(int x:P.group[185][15])inputs.push_back(x);
    bool ok=true;
    for(int x:inputs){
        vector<int> outputs;
        for(int s=P.cells[x].s+1;s<=18;++s)
            for(int y:P.group[184][s])
                if((s!=18||P.cells[y].i!=5)&&h(x,y))outputs.push_back(y);
        for(int y:outputs){
            assert(h(x,y)==1);
            for(int z:outputs)assert(!h(y,z));
            for(auto &[k,v]:c.operation(x,y))if(k!=0||!c.equations.reduce(v).empty()){
                cerr<<"failure at "<<P.cells[x].s<<"."<<(1<<P.cells[x].i)<<" to "<<P.cells[y].s<<"."<<(1<<P.cells[y].i)<<endl;
                ok=false;
            }
        }
    }
    assert(ok);
    cout<<"PASS lifts to grade 18 for B12[16], B14[2,4] and B15"<<endl;
}
