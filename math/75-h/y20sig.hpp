void check(const Computation& c){
 using namespace sigma;
 MatrixTest t{c};
 auto l=cell(185,17,1),b=cell(192,18,1),q=cell(192,19,1);
 List K{l},M{q};
 append(K,185,18,18); append(M,192,18,18);
 direct(K,M);
 for(int i:K)assert(!h(i,q));
 for(int x:K)for(int y:M)assert(t.entry(x,y)==(x==l&&y==b?one:zero));
 const int x=cell(200,16,1),z=cell(200,18,4);
 List S{b,x,z}; append(S,192,19,19); erase(S,q);
 List T{cell(199,20,4)};
 append(T,199,17,19);
 direct(S,T);
 for(int i:S)for(int j:T){
    if(i==x&&j==T[0])continue;
    assert(t.entry(i,j)==((i==b||i==x)&&j==cell(199,19,8)?one:zero));
 }
 for(int y:P.group[199][20])assert(t.entry(z,y)==(y==cell(199,20,1)?one:zero));
 trans13::Expansion e(c);
 Row q0;
 for(auto& [a,r]:c.operation(x,T[0]))if(a==alg.base[0])plus_in(q0,r);
 auto v=e.substitute(e.row(q0,false));
 assert(v.empty());
 assert(!h(x,cell(200,17,16))&&!h(x,cell(201,18,128)));
 for(int i:P.group[201][17])assert(!h(x,i)||i==cell(201,17,4));
 int a=cell(202,14,2);
 List Z{cell(201,18,128)};append(Z,201,14,17);
 direct({x,a},Z);
 for(int i:Z)for(int j:{x,a})
     assert(t.entry(j,i)==(i==cell(201,17,4)?one:zero));
 cout<<"PASS Y19[8], Y20[4] and X16[1] corrections from k sigma-square"<<endl;
}
