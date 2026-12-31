"""The marked comparison with the stable symbol at grade 23."""
if not __debug__:
    raise RuntimeError("Keep assertions enabled")
from pathlib import Path
from tempfile import TemporaryDirectory
import sys,subprocess
base=Path.cwd()/'math'
here=Path(__file__).resolve().parent
sys.path.insert(0,str(base/'75-h'))
import c20tri as t
import eta25 as e
import c20cone as cp
from collections import Counter
import inspect,pickle

def stable(lo,hi,a,b):
 S=e.lower()
 return {(n,s,i):sorted((n+1-p,j,v)for (p,r,j),v in col.items()if s>a and p>=lo and n+1-p<=21)
         for (n,s,i),col in S.d.items()if lo<=n<=hi and a<=s<=b}

def emit(tmpdir,ft,stems,grades,w=19):
 (lo,hi),(a,b)=stems,grades
 data=(t.ordcols if not ft else stable)(lo,hi,a,b)
 cells=sorted([(*k,col)for k,col in data.items()],key=lambda z:(z[1],z[0],z[2]))
 second=[]
 if not ft:
  known=t.chart()
  for n,s,i,col in cells:
   if s>b-2 or n==lo:continue
   v=known.get((n,s,i))
   if v is not None:second.append(f'{n} {s} {i} 1 0 {v}')
 print(ft,len(data),len(second),flush=True)
 t.m.ordinary.stems,t.m.ordinary.grades=stems,grades
 with TemporaryDirectory()as td:
  tmp=Path(td)
  with (tmp/'inputs').open('w')as fp:
   alg=t.m.ordinary.Algebra(22)
   t.m.tables(fp,alg)
   t.m.ordinary.primary(fp,cells,alg,charts='\n'.join(second)+'\n-1\n-1\n')
  (tmp/'window.hpp').write_text(f"""
constexpr int left_stem={lo},right_stem={hi}, first_grade={a},last_grade={b};
constexpr int max_gap=3, secondary_width={w}, keep_width={w};
constexpr int band_width[max_gap+1]={{0,21,{w},0}};
""")
  t.m.patch(tmp)
  (tmp/'tower.hpp').write_text((tmp/'tower.hpp').read_text().replace('n<=204 &&','n<=right_stem &&'))
  (tmp/'pair.cpp').write_text(r'''#include <fstream>
#include "secondary.hpp"
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);alg.read();P.read();Matrix p,v;
 order.start(p);Secondary s;s.solve(false,v);
 ofstream o("labels");
 for(auto &[z,r]:v){
     int x=z>>13,y=z&8191;
     Cell &a=P.cells[x],&b=P.cells[y];
     for(auto &[q,w]:r){
       o<<a.n<<" "<<a.s<<" "<<a.i<<" "<<b.n<<" "<<b.i<<" "<<q-alg.base[P.degree(x,y)];
       for(Id h:w)o<<" "<<h;
       o<<"\n";
     }
 }
}
''')
  subprocess.run(['c++','-std=c++20','-O3','-DPI200_WINDOW','-DPI200_EXTENDED','-I',tmp,tmp/'pair.cpp','-o',tmp/'pair'],check=True)
  with (tmp/'inputs').open()as fp:subprocess.run([tmp/'pair'],stdin=fp,cwd=tmp,check=True)
  (tmpdir/f'dub{ft}.out').write_bytes((tmp/'labels').read_bytes())


def generate(tmp):
 cp.lo,cp.a,cp.b=180,14,27
 cp.body=cp.body.replace('d<=7','d<12')
 src,alg=tmp/'res',tmp/'alg'
 cp.v23.upper.resolution(src)
 cp.v23.table(alg,12)
 for k,prog in enumerate([cp.jcode,cp.fcode]):
  exe=cp.v23.build(prog(),tmp)
  args=[exe,alg,src]
  if k:args.extend([cp.v23.data/'lin38.res',tmp/'unused','1'])
  with (tmp/f'cone{k}.out').open('w')as f:
   subprocess.run(args,stdout=f,check=True)
def readchunks(tmp,c):
 for q in (tmp/f'cone{c}.out').open():
  n,s,i,d,j,k,*r=map(int,q.split())
  yield n,s,i,n+1+d-6*c,j,k,r
def readpure(tmp,z):
 for line in (tmp/f'dub{z}.out').open():
  n,s,i,m,j,k,*v=map(int,line.split())
  yield n,s,i,m,j,k,v
def loadtags(tmp,z):
 return pickle.load((tmp/(z+'.data')).open('rb'))
def addrows(tmp,name,w):
 tags=loadtags(tmp,name)
 pos={v:l for l,k in enumerate(sorted(tags,key=lambda z:(z[1],z[0],z[2]))) for v in (tags[k],)}
 cells={i:t0 for t0,i in pos.items()}
 out=tmp/'rows'
 label={}
 def code(z,i):return label.setdefault((z,i),1000000+len(label))if i else 0
 pure=Counter()
 with out.open('w')as fp:
  # Pure coefficients in extended diagrams. Missing means zero.
  for c in [0,1]:
   for n,s,i,m,j,k,v in readpure(tmp,c):
    if m+1-n>w:continue
    for q in ([0,1]if c==0 else [2]):
     x=pos.get((q,n,s,i));y=pos.get((q,m,s+2,j))
     if x is None or y is None:continue
     print(x,y,k,len(v),*(code(c,z)for z in v),file=fp)
     pure[q]+=1
  # Mixed coefficients of the two primary comparisons
  for c in [0,1]:
   for n,s,i,m,j,k,v in readchunks(tmp,c):
    x=pos.get((c,n,s,i));y=pos.get((c+1,m,s+1-2*c,j))
    if x is None or y is None:continue
    print(x,y,k,len(v),*(code(2+c,z)for z in v),file=fp)
    pure[c+3]+=1
 print('assigned',pure,'labels',len(label),flush=True)
 assert len(label)<7000000

def run(name,stems,grades,widths):
 (lo,hi),(a,b)=stems,grades
 w=widths[0]
 t.m.ordinary.stems,t.m.ordinary.grades=stems,grades
 with TemporaryDirectory()as td:
  tmp=Path(td)
  emit(tmp,0,(183,211),(13,34))
  emit(tmp,1,(165,205),(16,36))
  generate(tmp)
  def comparisons(tmp):return [{(n,s,j,i):v for n,s,i,m,j,k,v in readchunks(tmp,c)if m==n+1-6*c}for c in (0,1)]
  src=inspect.getsource(t.build)
  src=src.replace('assert list(map(len,blk))==[404,424,494]',"pickle.dump(tag,(here/(name+'.data')).open('wb'))").replace('res=estables.load()','res=e.lower()')
  d=dict(t.__dict__,comparisons=comparisons,name=name,here=tmp,e=e,pickle=pickle)
  exec(src,d)
  d['build'](tmp,stems,grades,widths)
  addrows(tmp,name,w)
  t.m.patch(tmp)
  src=inspect.getsource(t.run)
  f=src[src.index('        edits='):src.index('        inc=')]
  exec('if True:\n'+f,dict(tmp=tmp))
  path=tmp/'secondary.hpp'
  p=path.read_text()
  p=p.replace('int h=order.height[x][y];\n                if (diff','if(P.stable[x]==P.stable[y]||P.stable[x]+2==P.stable[y]) return; int h=order.height[x][y];\n                if (diff')
  p='#include <fstream>\n'+p.replace('        System equations;',r'''        System equations;
        if(!diff) {
            ifstream in("rows");
            int x,y,i,l;
            unordered_set<Id> taken;
            while(in>>x>>y>>i>>l){
                assert(P.stable[x]<=P.stable[y]&&P.gap(x,y)==2);
                Id v=label(x,y,i);
                Row r;if(v){r.push_back(v);taken.insert(v);}
                while(l--){Id t;in>>t;r.push_back(t);}
                equations.add(r);
            }
            assert(in.eof());
            for(int d=0;d<=width;++d)P.each(d,2,1,0,[&](int x,int y) {
                if(P.stable[x]!=P.stable[y])return;
                for(int k=0;k<alg.count[d];++k){
                    Id v=P.local(x,y,k);
                    if(!taken.count(v))equations.add({v});
                }
            });
        }''')
  assert 'taken.count' in p and 'P.stable[x]==P.stable[y]||' in p
  path.write_text(p)
  inc=here/'c20term.hpp'
  subprocess.run(['c++','-std=c++20','-O3','-DPI200_WINDOW','-DPI200_EXTENDED',
                   f'-DPI200_CHECK="{inc}"','-I',tmp,tmp/'test.cpp','-o',tmp/'test'],check=True)
  with (tmp/'inputs').open()as fp:subprocess.run([tmp/'test'],stdin=fp,cwd=tmp,check=True)

if __name__=='__main__':
 run('tri',(186,204),(20,31),(16,15,13,11,9,7,5,3,1))
