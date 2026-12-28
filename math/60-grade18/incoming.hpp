// Both obstruction rows live in one signed calculation. See the proof for
// the rank calculation after evaluating the still undetermined entries.
void check_incoming18(const Computation& c) {
    auto Z=[](int s,Id b){return P.index(201,s,countr_zero(b));};
    auto X=[](int s,Id b){return P.index(200,s,countr_zero(b));};
    auto bit=[](int x){return 1u<<P.cells[x].i;};
    auto ac=[](const vector<int>& v){
        for(int x:v)for(int y:v)assert(!order.height[x][y]);
    };
    const Row zero{}, one{0};
    auto add=[](Row r,const Row& t){plus_in(r,t);return r;};
    auto p=[&](int k){return c.equations.reduce({ring.variable(30,k)});};
    Row a=p(2409), b=add(p(1011),p(1012));
    assert(P.group[201][12].size()==2 && P.group[201][13].size()==6);
    assert(P.group[201][14].size()==7 && P.group[201][15].size()==5);
    vector<int> inputs={Z(12,2)}, outputs={X(19,8)}, S,T;
    for(int s=13;s<=18;s++){
        for(int x:P.group[201][s])inputs.push_back(x);
        for(int y:P.group[200][s])outputs.push_back(y);
    }
    // Check the whole support, including zero entries in nonempty intervals.
    for(int x:inputs){
        bool used=false;
        for(int y:outputs)if(order.height[x][y]){
            assert(order.height[x][y]==1);
            used=true;
        }
        if(used) S.push_back(x);
    }
    for(int y:outputs)for(int x:S)if(order.height[x][y]){
        T.push_back(y);break;
    }
    ac(S);ac(T);
    Row lambda=c.scalar(Z(12,2),X(17,2));
    for(int x:inputs){
        int s=P.cells[x].s;
        Id u=bit(x);
        Row ten,sixty_eight;
        if(s==12){ten=lambda;sixty_eight=one;}
        if(x==Z(13,1))ten=add(a,b);
        if(x==Z(13,2))ten=a;
        if(x==Z(13,8))sixty_eight=one;
        if(x==Z(14,8))ten=sixty_eight=one;
        if(x==Z(15,1))ten=one;
        for(int y:outputs){
            int t=P.cells[y].s;
            if(s>=t)continue;
            Row r=c.scalar(x,y);
            // Only this column can contribute at 16. Drop it after
            // checking the test there, as every lift has coefficient zero.
            if(t<=16){
                assert(r==((x==Z(14,16)&&y==X(16,4))?one:zero));
                continue;
            }
            if(x==Z(14,16))continue;
            if(t==17){
                Row v;
                if(bit(y)&10)plus_in(v,ten);
                if(bit(y)&68)plus_in(v,sixty_eight);
                assert(r==v);
                continue;
            }
            // The two tested rows have support only on the indicated
            // eight inputs and the two corrections, after using p2409=0.
            bool core=s==12 || (s==13 && (u&15)) || (s==14 && (u&7));
            if((t==18 || t==19) && bit(y)==8){
                if(core || x==Z(14,8) || x==Z(15,1))continue;
                assert(r==((x==Z(15,2) && t==18)?a:zero));
            }else if(y!=X(18,16))assert(r.empty());
        }
    }
    cout<<"PASS common projections for the incoming tests at 18 and 19"<<endl;
}
