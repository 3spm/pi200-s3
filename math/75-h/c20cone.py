"""Primary homotopy for stabilization after J and H."""
if not __debug__:raise RuntimeError("Enable assertions")
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,sys
here=Path(__file__).resolve().parent
math=Path.cwd()/'math'
sys.path.insert(0,str(math/'75-h'))
import v23
import j34
lo=190
hi=202
a,b=18,25
M=7
body=r"""
    for(int s=S0;s<=S1;s++)for(int n=N0;n<=N1;n++)
    for(int d=0;d<=7&&n+d<=N1;d++)
    for(int x:loc[s][n])for(int y:YGRID)for(int k=0;k<dim[d];k++){
        auto& w=SYS.W;
        assert(MOD[y].ptr[d]);w.bit(MOD[y].ptr[d]+dim[d]*G[x].i+k);
        cout<<n<<" "<<s<<" "<<G[x].i<<" "<<d<<" "<<MOD[y].i<<" "<<k;
        while(w.b4[0]){
            I p=w.top();
            if(!p||!SYS.piv[p]){cout<<" "<<p;w.bit(p);continue;}
            auto row=SYS.get(SYS.piv[p]);
            for(I j=1;j<=*row;++j)w.bit(row[j]);
        }
        cout<<"\n";
    }
}
"""
def dump(k):
 r=body
 for x,y in {'S0':a+k,'S1':b+k,'N0':lo+k,'N1':hi+k,
             'YGRID':'qloc[s][n+d]' if k else 'loc[s+1][n+1+d]',
             'SYS':'B' if k else 'systemJ','MOD':'Q'if k else 'G'}.items():
    r=r.replace(x,str(y))
 return r
def jcode():
 s=(math/'73-doubles'/'left.cc').read_text().split('    expect(198,28')[0]
 s=s.replace('top=202, grade=34','top=202, grade=27')
 return s+dump(0)
def fcode():
 s=j34.comparison()
 s=s.replace('ceilingN=200; ceilingS=34','ceilingN=203; ceilingS=28')
 s=s[:s.index('    dump(argv[4]);')]
 return s+dump(1)
from collections import Counter
sys.path.insert(0,str(Path.cwd()/'data/resolutions/secondary'))
from milnor import Algebra

def prepare(tmp):
 m=M
 alg=Algebra(m)
 src,base=tmp/'res',tmp/'alg'
 v23.upper.resolution(src)
 v23.table(base,12)
 for k,prog in enumerate([jcode,fcode]):
  exe=v23.build(prog(),tmp)
  with (tmp/f'cone{k}.out').open('w') as fp:
   args=[exe,base,src]
   if k:args.extend([v23.data/'lin38.res',tmp/'unused','1'])
   subprocess.run(args,stdout=fp,check=True)
 counts=[]
 with (tmp/'input').open('w') as o:
  print(lo,hi,a,b,m,file=o)
  print(*(len(z)for z in alg.base),file=o)
  for i,x in enumerate(alg.base):
   for j,y in enumerate(alg.base):
    if i+j<=m:print(*(alg.mul(u,v)for u in x for v in y),file=o)
  for t,f in enumerate([src,v23.data/'lin38.res']):
   hd,ids,c=v23.rows(f)
   def keep(n,s):return lo<=n+4*t<=hi and a-t<=s<=b+1-t
   cells=[(n+4*t,s,i)for n,s,i in ids if keep(n,s)]
   counts.append(Counter((n,s)for n,s,i in ids))
   print(len(cells),file=o)
   for n,s,i in cells:
    terms=[]
    for j,mask in c[n-4*t,s,i].items():
     p,q,k=ids[j]
     assert q==s-1
     if keep(p,q) and n+1-p-4*t<=m:terms.append((p+4*t,k,mask))
    print(n,s,i,len(terms),*(z for term in terms for z in term),file=o)
  for k in [0,1]:
   kept=0
   expected=sum(counts[0][n+k,s+k]*counts[k][n+d+(1 if not k else -4),s+1-k]*len(alg.base[d])
                for n in range(lo,hi+1)for s in range(a,b+1)for d in range(min(m,hi-n)+1))
   with (tmp/f'cone{k}.out').open()as fp:
    for line in fp:
      n,s,i,d,j,t,*labels=map(int,line.split())
      if d>m or n-k<lo or n-k+d>hi or not a+k<=s<=b+k:continue
      kept+=1
      if k and (n,s,d)==(201,21,0):assert not labels
      if labels:print(n-k,s-k,i,d,j,t,len(labels),*labels,file=o)
   assert kept==expected
   print(-1,kept,file=o)
def go():
 with TemporaryDirectory()as td:
  t=Path(td)
  subprocess.run(['c++','-O3','-std=c++20','-I',math/'33-secondary',here/'c20cone.cpp','-o',t/'c20cone'],check=True)
  prepare(t)
  with (t/'input').open()as f:subprocess.run([t/'c20cone'],stdin=f,check=True)
if __name__=='__main__':go()
