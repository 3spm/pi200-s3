// Partial doubles on the sphere in stem 196. The top stem is 197.
void check(const Computation& c) {
    auto cell=[](int n,int s,Id a) { return P.index(n,s,countr_zero(a)); };
    auto bit=[](int x) { return 1u<<P.cells[x].i; };
    auto test=[&](int phase,vector<int> targets,vector<vector<int>> cols) {
        vector<int> inputs;
        for(int n : {196,197}) for(int s=19;s<24;++s) for(int x:P.group[n][s]) {
            if(phase==2 && n==197)continue;
            if(n==196 && s==19 && !(bit(x)&80))continue;
            if(n==196 && phase>=2 && s==20 && (bit(x)&9))continue;
            if(n==196 && phase>=3 && s==21 && bit(x)==1)continue;
            bool used=false;
            for(size_t j=0;j<targets.size();++j) {
                int y=targets[j];
                if(P.cells[y].s<=s)continue;
                assert(order.height[x][y]<=1);
                if(order.height[x][y])used=true;
                Row got;
                if(n==197 || phase==2)got=c.scalar(x,y);
                else for(const auto &[op,q]:c.operation(x,y)){
                    assert(op==alg.base[1]);
                    plus_in(got,c.equations.reduce(q));
                }
                bool expected=find(cols[j].begin(),cols[j].end(),x)!=cols[j].end();
                assert(got==(expected?Row{0}:Row{}));
            }
            if(used)inputs.push_back(x);
        }
        for(auto v : {inputs,targets}) for(int x:v)for(int y:v)
            if(x!=y)assert(!order.height[x][y]);
    };
    test(1,{cell(196,21,4),cell(196,21,16)},
           {{cell(196,20,1)},{cell(196,20,8)}});
    test(2,{cell(195,24,2)},{{cell(196,21,1)}});
    vector<int> common{cell(196,20,16),cell(196,21,4),cell(197,19,16)};
    test(3,{cell(196,22,1),cell(196,22,4),cell(196,23,4),cell(196,24,4)},
           {{},common,{},common});
    for(int s:{21,22}) for(int y:P.group[196][s]){
        int x=cell(197,19,16);
        assert(order.height[x][y]<=1);
        assert(c.scalar(x,y)==((s==22&&(bit(y)&6))?Row{0}:Row{}));
    }
    cout<<"PASS simultaneous tests on a stable partial double through 24"<<endl;
}
