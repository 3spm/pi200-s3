struct Trail{
 Matrix& A; V seq;
 struct Mark {size_t size,blocks; I end;};
 Mark mark(){return {seq.size(),A.pool.size(),A.end};}
 void feed(const V& row,bool rhs,int,int,I){
  L r=A.rank;A.feed(row,rhs);
  if(A.rank!=r)seq.push_back(A.temp.back());
 }
 void revert(Mark m){
  while(seq.size()>m.size){A.piv[seq.back()]=0;seq.pop_back();}
  while(A.pool.size()>m.blocks){delete [] A.pool.back();A.pool.pop_back();}
  A.end=m.end;
  A.W.clear([](I){});
 }
};
// Hypothesis h * W_f = 0. With omitted 201 generators and h * incoming zero,
// sum_i h_i U(x_i,p) for p.n<=200 is an arbitrary vector of variables. Use
// x=loc[f][200][slot] for those unknowns and scale d(x_i,p) and RHS by h.
struct Eq {int slot,zi;I k;};
struct RecordingTrail:Trail {
 V parents;
 vector<V> deps;
 vector<Eq> records;
 vector<Eq> certificate;
 RecordingTrail(Matrix& m):Trail{m}{A.record_from=A.end; A.record=&parents;}
 void feed(const V& row,bool rhs,int slot,int zi,I k){
  parents.clear();
  auto size=seq.size();
  try{Trail::feed(row,rhs,slot,zi,k);}
  catch(inconsistency&){
   // Trace the inconsistent row back through endpoint pivots; every interior
   // row evaluates identically to zero in the unknown but true solution.
   certificate.clear();certificate.push_back({slot,zi,k});
   set<I> use(parents.begin(),parents.end());
   for(size_t j=size;j--;){
    if(!use.erase(seq[j]))continue;
    certificate.push_back(records[j]);
    for(I v:deps[j])if(!use.erase(v))use.insert(v);
   }
   assert(use.empty());
   throw;
  }
  if(size!=seq.size()){
   deps.push_back(parents);
   records.push_back({slot,zi,k});
  }
 }
 void revert(Mark m){
  Trail::revert(m);deps.resize(m.size);records.resize(m.size);
 }
};
// The ordinary equations have no leading U(x,p) with x.n=rightN. Therefore
// each certificate cancels these U(x,p) even before interior elimination.
using Masks=vector<L>;
bool dot(L a,L b){return __builtin_parityll(a&b);}
bool narrow(Masks&H,L v){
 for(int j=0;j<H.size();j++)if(dot(H[j],v)){
  L h=H[j];H.erase(H.begin()+j);
  for(auto&x:H)if(dot(x,v))x^=h;
  return true;
 }
 return false;
}
