// The needed fourth entry is also a known second entry twenty stems higher.
void check(const Computation& c) {
    auto unit=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    int a=unit(174,29,4), b=unit(193,33,1);
    for (int s=30;s<=33;s++) for (int y:P.group[173][s]) {
        assert(order.height[a][y]<=1);
        if (s==33 && y==unit(173,33,8)) continue;
        if (s==33 && y==unit(173,33,4)) continue;
        assert(c.scalar(a,y).empty());
    }
    for (Id k : {1,4}) {
        int t=unit(173,33,k==1?4:8), u=unit(192,35,k);
        assert(order.height[a][t]==1 && order.height[b][u]==1);
        assert(c.scalar(a,t)==c.scalar(b,u));
    }
    int x=unit(174,29,1), z=unit(172,31,4);
    for (int u:{x,z}) for (int d=1;d<=4;d++) {
        for (int y:P.group[P.cells[u].n-1][P.cells[u].s+d]) {
            assert(order.height[u][y]<=1);
            if (d==4 && (P.cells[y].i==2 || P.cells[y].i==3)) continue;
            assert(c.scalar(u,y).empty());
        }
    }
    for(Id k:{4,8}){
        auto r=c.scalar(x,unit(173,33,k));
        plus_in(r,c.scalar(z,unit(171,35,k)));
        assert(r==(k==4?Row{}:Row{0}));
    }
    cout<<"PASS the two fourth columns by comparison with stems 193 and 172"<<endl;
}
