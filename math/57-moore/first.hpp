// Early signed window of section 45. The test on later corrections is in section 49.
void check_first(const Computation& c){
    auto cell=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto X=[&](int s,Id b){return cell(200,s,b);};
    auto Y=[&](int s,Id b){return cell(199,s,b);};
    auto Z=[&](int s,Id b){return cell(201,s,b);};
    auto val=[&](int x,int y){
        if(!order.height[x][y])return Row{};
        assert(order.height[x][y]==1);
        return c.scalar(x,y);
    };
    const Row one{0};
    int x=X(12,2);
    Row a;
    for(int y:{Y(17,2),Y(17,4)}){
        assert(order.height[x][y]==2);
        int seen=0;
        for(int n=199;n<=200;n++)for(int j=13;j<=16;j++)for(int m:P.group[n][j])
            if(order.height[x][m] && order.height[m][y]){
                assert(m==X(14,4)||m==X(14,64));
                assert(order.height[x][m]==1&&val(m,y)==one);
                seen++;
            }
        assert(seen==2);
        plus_in(a,c.scalar(x,y));
    }
    Row p=val(Z(15,2),X(18,8)),q=val(cell(202,14,2),Z(17,4));
    assert(p==c.equations.reduce({ring.variable(30,2409)}));
    assert(q==c.equations.reduce({ring.variable(30,2499)}));
    plus_in(a,p);plus_in(a,q);assert(a.empty());
    cout<<"PASS X12[2] fifth obstruction on Y17[2+4] equals p2409 + p2499"<<endl;
}
