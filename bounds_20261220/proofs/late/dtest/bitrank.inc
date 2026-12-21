// Stream columns in arrival order. Map the encountered W coordinates injectively
// to small integer row indices. The pivot is the highest nonzero coordinate.
struct Ranks {
 struct Basis {
  vector<unsigned> entries;
  vector<uint64_t> packed;
 };
 unordered_map<W,unsigned> seen;
 unordered_map<unsigned,Basis> piv;
 vector<uint64_t> y;
 long count=0;
 bool add(const V& x) {
  if(x.empty())return false;
  int top=-1;
  for(W v:x) {
   unsigned r=seen.emplace(v,static_cast<unsigned>(seen.size())).first->second;
   unsigned b=r>>6;
   if(b>=y.size())y.resize(b+1);
   y[b]^=uint64_t(1)<<(r&63);
   if(int(b)>top)top=int(b);
  }
  while(top>=0) {
   if(!y[top]) {--top;continue;}
   unsigned r=(top<<6)+(63-__builtin_clzll(y[top]));
   auto i=piv.find(r);
   if(i!=piv.end()) {
    const Basis& v=i->second;
    if(v.packed.empty())for(unsigned q:v.entries)y[q>>6]^=uint64_t(1)<<(q&63);
    else for(int j=0;j<=top;j++)y[j]^=v.packed[j];
    continue;
   }
   auto& v=piv[r];
   int n=0;
   for(int j=0;j<=top;j++)n+=__builtin_popcountll(y[j]);
   count+=n;
   if(n*2<top+1) {
    v.entries.reserve(n);
    for(int j=0;j<=top;j++)for(uint64_t u=y[j];u;u&=u-1)
      v.entries.push_back((j<<6)+__builtin_ctzll(u));
   } else v.packed.assign(y.begin(),y.begin()+top+1);
   fill(y.begin(),y.begin()+top+1,0);
   return true;
  }
  return false;
 }
};
