from pathlib import Path
p=Path('prod_low.cpp')
c=p.read_text()
c=c.replace('set<int>want;', 'set<int>want; map<pair<int,int>,vector<int>> picks;')
c=c.replace('if(t)for(int j=0;','if(t>1)for(int j=0;')
c=c.replace('int q;while(cin>>q)want.insert(q);','int q,r,z;while(cin>>q>>r>>z){want.insert(q);picks[{q,r}].push_back(z);}')
c=c.replace('vector<Bits> cur(X[u].size());\n    cur[ix].alloc(base[0][0]);cur[ix].flip(0);','''if(x.j)continue;
    for(int mask:picks[{stem,u}]){
    vector<Bits> cur(X[u].size());
    for(int k=0;k<31;k++)if((mask>>k)&1){
     assert(X[u].at(ix+k).t==x.t);
     cur[ix+k].alloc(base[0][0]);cur[ix+k].flip(0);
    }''').replace('z++;\n  }','z++;}\n  }')
c=c.replace('<<x.j<<','<<mask<<')
c=c.replace('if(t>1)for(int j=0;j<(int)B.raw.size();j++){Bits v;', 'if(t)for(int j=0;j<(int)B.raw.size();j++){if(t==cone&&W[wd(B.raw[j])].a==t)continue;Bits v;')
c=c.replace('int Pmax,dimU', 'int cone=1; int Pmax,dimU')
c=c.replace('threads=1;', 'if(getenv("CONE"))cone=atoi(getenv("CONE")); threads=1;')
c=c.replace('push_back({3,0,{}});','push_back({getenv("BOTTOM")?atoi(getenv("BOTTOM")):3,0,{}});')
Path('prod_moore.cpp').write_text(c)
