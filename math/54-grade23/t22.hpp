// Two bit tests on raw cycles in stem 198.
void check_t22(const Computation& c) {
    auto cell=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto ac=[](const vector<int>& v){for(int x:v)for(int y:v)assert(!order.height[x][y]);};
    auto test=[&](int start,const vector<int>& out){
        ac(out);
        vector<int> in;
        for(int s=start;s<27;s++)for(int x:P.group[198][s]){
            Row a;
            bool used=false;
            for(int y:out)if(order.height[x][y]){
                assert(order.height[x][y]==1);
                used=true;
                plus_in(a,c.scalar(x,y));
            }
            if(used)in.push_back(x);
            assert(a==(x==cell(198,start,1)?Row{0}:Row{}));
        }
        ac(in);
    };
    test(21,{cell(197,27,4)});
    test(22,{cell(197,25,1),cell(197,27,2)});
    cout<<"PASS T21 and T22 raw cycles have bit 1 zero"<<endl;
}
