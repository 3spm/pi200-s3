{
            // Add a coboundary to the secondary solution.
            auto move=[&](int x,int y){
                assert(P.degree(x,y)==1&&P.gap(x,y)==1);
                auto alter=[&](int i,int j,Id mask){
                    assert(P.gap(i,j)==2);
                    int d=P.degree(i,j);
                    if(d>Secondary::keep)return;
                    Id k=pair_key(i,j);
                    Operation& dst=v[k];
                    bits(mask,[&](int f){
                        int a=alg.base[d]+f;
                        auto it=find_if(dst.begin(),dst.end(),[&](auto& t){return t.first==a;});
                        if(it==dst.end())dst.emplace_back(a,Row{0});
                        else {
                            plus_in(it->second,Row{0});
                            if(it->second.empty())dst.erase(it);
                        }
                    });
                    if(dst.empty())v.erase(k);
                };
                for(auto [i,m]:P.cells[x].in)alter(i,y,m);
                for(auto [j,m]:P.cells[y].out)alter(x,j,m);
            };
            move(P.index(192,31,5),P.index(192,32,3));
        }
