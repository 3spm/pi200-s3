void test(Matrix&A){
 RecordingTrail T(A);auto mark=T.mark();
 int total=0;
 for(int f=2;f<=ceilingS;f++){
  auto& xs=qloc[f][ceilingN+1];int r=xs.size();
  if(!r)continue;assert(r<64);
  Masks H;
  for(int i=0;i<r;i++)H.push_back(L(1)<<i);
  int extra=0;
  while(H.size()){
   try{
    for(int i=0;i<H.size();i++)hypothesis(T,f,H[i],i);
    T.revert(mark);break;
   }catch(inconsistency&){
    T.revert(mark);
    map<int,vector<Eq>> dual;
    for(Eq e:T.certificate)dual[e.slot].push_back(e);
    Masks known;
    set<I> check;
    for(auto& [slot,g]:dual){
     L mask=0;int free=0;
     for(int i=0;i<r;i++){
      auto reduced=contract(A,g,xs[i]);
      for(I a:reduced){
       if(!a)mask^=L(1)<<i;else free++;
       if(((H[slot]>>i)&1)&&!check.erase(a))check.insert(a);
      }
     }
     cout<<"projection f "<<f<<" h "<<H[slot]<<" mask "<<mask<<" free "<<free<<" terms "<<g.size();
     for(Eq e:g){auto& z=G[e.zi];cout<<" "<<z.s<<","<<z.n<<","<<z.i<<","<<e.k;}
     cout<<endl;
     if(!free)known.push_back(mask);
    }
    assert(check.size()==1&&*check.begin()==0);
    int before=H.size();
    for(L v:known)if(narrow(H,v))cout<<"image f "<<f<<" mask "<<v<<endl;
    if(H.size()==before){extra=1;break;}
   }
  }
  int lower=r-H.size()+extra;
  cout<<"f "<<f<<" r "<<r<<" lower "<<lower<<" fixed "<<r-H.size()<<" time "<<elapsed()<<" peak "<<rss()<<endl;
  total+=lower;
 }
 cout<<"incoming rank total >= "<<total<<endl;
}