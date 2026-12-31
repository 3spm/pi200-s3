"""A marked comparison from a Moore source, on the layers from grade 16."""
from pathlib import Path
import gzip,json,sys
from collections import defaultdict
from functools import cache,reduce
from operator import xor
here=Path(__file__).resolve().parent
math=Path('math').resolve()
sys.path[:0]=[str(math/'75-h'),str(math/'41-incoming37')]
import mixed_low as m
from milnor import Algebra,bits
import h30B
high='--tail' in sys.argv
dim,cmp=h30B.comparison(36 if high else 30)
tau=cmp[198,14,1002,2]
sources=['70-grade21/primary','73-doubles/extra'] if high else ['45-no15/primary']
raw=[item for path in sources for item in json.loads(gzip.decompress((math/(path+'.json.gz')).read_bytes()))]
assert len({(n,s,i) for n,s,i,v in raw})==len(raw)
# Cell x = (stem in V, physical grade, block, ordinary index)
# block 0 = bottom, 1 = Moore top, 2 = target with physical shift 2
def back(x):
 n,s,k,i=x
 return n+(k>0),s-2*(k==2),i
def name(x):
 n,s,i=back(x);return {199:'Y',200:'X',201:'Z',202:'W'}.get(n,str(n)+'.')+str(s)+'/'+str(1<<i)+['b','t','*'][x[2]]
def deg(x,y):return y[0]+1-x[0]
def toggle(d,x,m):
 m^=d.get(x,0)
 if m:d[x]=m
 elif x in d:del d[x]
@cache
def alg():return Algebra(22)
@cache
def conn(p,d):
 a=alg()
 return reduce(xor,(1<<a.num[t-1] for t in a.vec(p,d) if t&63),0)
@cache
def mult(a,b,d,e):
 if not d:return b if a else 0
 if not e:return a if b else 0
 return alg().mulvec(a,b,d,e)
class Tower:
 def __init__(self,lo,hi,left,right,sign=1):
    self.lo,self.hi,self.l,self.r,self.sign=lo,hi,left,right,sign
    # include all boundary h0 pairs
    u={}
    for n,s,i,col in raw:
      for k in range(3):
         q=n-(k>0),s+2*(k==2),k,i
         if lo-1<=q[0]<=hi+1 and left-1<=q[1]<=right+1:
            u[q]=col
    mat={x:{} for x in u}
    for y,col in u.items():
       n,s,k,i=y
       for d,j,v in col:
          if d<=21:
             x=n+1-d,s-1,k,j
             if x in u:toggle(mat[y],x,v)
          if k==1 and d<=22:
             x=n+2-d,s-1,0,j
             if x in u:toggle(mat[y],x,conn(v,d))
    self.inc=inc={v:{v}for v in u}
    self.proj=proj={v:{v}for v in u}
    piv=[]
    for n in range(lo,hi+2):
      for s in range(left-1,right+1):
        bot=[(n,s,0,i)for i in range(dim[n,s]) if (n,s,0,i)in mat]
        top=[(n-1,s+1,1,j)for j in range(dim[n,s+1]) if (n-1,s+1,1,j)in mat]
        for y in top:
           pivot=next((x for x in bot if x in mat[y]),None)
           if pivot is None:continue
           x=pivot;assert mat[y][x]==1;bot.remove(x)
           # cancel x -> y by a row and column elementary operation in stable Steenrod modules
           for a in bot:
             if a in mat[y]:inc[a]^=inc[x]
           rest={b for b in top if b in mat and b!=y and x in mat[b]}
           for a,lst in proj.items():
             if y in lst:lst.remove(y);lst.symmetric_difference_update(rest)
           for b,tail in mat.items():
             if b==y or x not in tail:continue
             t=tail.pop(x)
             for a,v in mat[y].items():
                if a==x or deg(a,b)>21:continue
                toggle(tail,a,mult(t,v,deg(x,b),deg(a,y)))
           del mat[x],mat[y];piv.append((x,y))
           for b in mat:
             if b[1]==y[1]+1:mat[b].pop(y,None)
    self.piv=piv
    good=lambda x:lo<=x[0]<=hi and left<=x[1]<=right
    self.mat=A={y:{x:v for x,v in mat[y].items()if good(x)}for y in mat if good(y)}
    self.lst=L=sorted(A,key=lambda z:(z[1],z[0],z[2],z[3]))
    self.by=by=defaultdict(list)
    for x in L:by[x[:2]].append(x)
    assert max(map(len,by.values()))<32
    self.id={x:i for v in by.values()for i,x in enumerate(v)}
    self.check()
 def check(self):
    A=self.mat
    for y,I in A.items():
       q={}
       for b,r in I.items():
          assert 1<=deg(b,y)<=21 and b[1]+1==y[1]
          for a,t in A[b].items():
             if deg(a,y)+1>22:continue
             toggle(q,a,mult(r,t,deg(b,y),deg(a,b)))
       assert not q,(name(y),[(name(z),t)for z,t in q.items()])
 def cols(self):
    return [(y[0],y[1],self.id[y],[(deg(x,y),self.id[x],m)for x,m in self.mat[y].items()])for y in self.lst]
 def nc(self,n,s,k,i,j):
    # The primary morphism after changing the diagonal by 1+t.
    if k==0:return cmp[n,s,1000+j,i]^cmp[n,s,2000+j,i]^((tau^self.sign) if i==j else 0)
    assert k==1
    return cmp[n+1,s,j,i]
 def chart(self):
    known={}
    paths=['44-doubling/ordinary28','70-grade21/ordinary'] if high else ['45-no15/ordinary']
    for path in paths:
     for line in (math/(path+'.txt')).read_text().split('\n-1')[0].splitlines():
       n,s,i,r,*terms=map(int,line.split());d={}
       for t,m in zip(terms[::2],terms[1::2]):
          if not high and t in (5,6):continue
          if not high and t==2:t=0
          toggle(d,t,m)
       assert known.setdefault((n,s,i),d)==d
    free={}
    def var(key):return free.setdefault(key,2000000+len(free))
    second=[]
    for x in self.lst:
       n,s,k,i=x
       if n<=self.lo or s>self.r-2:continue
       out={}
       for x0 in self.inc[x]:
         C=known.get(back(x0))
         if C is None:
            no,so,_=back(x0)
            C={var(('sphere',back(x0),j)):1<<j for j in range(dim[no-1,so+2])}
         for t,mask in C.items():
            for j in bits(mask):
               y=n-1,s+2,k,j
               for b in self.proj[y]:
                  if b not in self.id:continue
                  toggle(out,t,1<<self.id[b])
         if k in (0,1):
            for j in range(dim[n,s]):
               y=n-1,s+2,2,j
               v=self.nc(*x0,j)
               for t in bits(v):toggle(out,0 if t==0 else var(('N',t)),1<<self.id[y])
       if k==0:
          for y in self.by[n-1,s+2]:
             if y[2]==1:toggle(out,var(('off',x,y)),1<<self.id[y])
       second.append(' '.join(map(str,[n,s,self.id[x],len(out),*(v for pair in out.items()for v in pair)])))
    self.free=free
    return '\n'.join(second)+'\n-1\n-1\n'

from tempfile import TemporaryDirectory
import subprocess

def run():
 stems,grades,widths=(190,204),(13,20),(12,11,9,7)
 if high:stems,grades=(190,203),(27,35)
 lo,hi=stems;a,b=grades
 t=Tower(*stems,*grades)
 if high:
    for i in range(3):
       y=(199,31,1,i)
       assert t.proj[y]=={y} and y in t.id
    assert len(t.lst)==1965 and len(t.piv)==25
 else:
    for y in t.by[200,16]:
       assert t.inc[y]=={y}
    assert len(t.lst)==1589 and len(t.piv)==38
 chart=t.chart()
 print('V cells',len(t.lst),'canceled',len(t.piv),'variables',len(t.free),flush=True)
 m.ordinary.stems=stems;m.ordinary.grades=grades
 with TemporaryDirectory() as tmp:
    d=Path(tmp)
    with (d/'inputs').open('w')as f:
       m.tables(f,alg());m.ordinary.primary(f,t.cols(),alg(),charts=chart)
       for x in t.lst:print(int(x[2]==2),file=f)
    (d/'window.hpp').write_text(f"""
constexpr int left_stem={lo},right_stem={hi},first_grade={a},last_grade={b};
constexpr int max_gap={len(widths)}, secondary_width={widths[0]}, keep_width={widths[1]};
constexpr int band_width[max_gap+1]={{0,21,{','.join(map(str,widths[1:]))}}};
""")
    m.patch(d)
    def one_placement():
       p=d/'test.cpp';src=p.read_text()
       for u,v in [('s.solve(true,l);',''),('for (int p=0; p<=max_gap-2; ++p) {','for (int p=0; p==0; ++p) {'),('if (h==1) p=0;','p=0;'),('for (int p=0; p<=max_gap-g; ++p) stage(g,p);','stage(g,0);')]:
           assert src.count(u)==1
           src=src.replace(u,v)
       p.write_text(src)
    one_placement()
    refine=(math/'67-chi/refine.hpp').read_text().split('const Rows& factors=')[1]
    (d/'stage.hpp').write_text('const Rows& factors='+refine)
    labels=','.join('"'+name(z)+'"' for z in t.lst)
    (d/'probe.hpp').write_text((here/('h31N.hpp' if high else 'h30N.hpp')).read_text().replace('_SIGMA_',str(math/'66-hidden19/sigma_common.hpp')).replace('_CELLS_',labels))
    subprocess.run(['c++','-std=c++20','-O2','-DPI200_WINDOW','-DPI200_EXTENDED',f'-DPI200_STAGE_EQUATIONS="{d}/stage.hpp"',f'-DPI200_CHECK="{d}/probe.hpp"','-I',d,d/'test.cpp','-o',d/'test'],check=True)
    with (d/'inputs').open()as f:subprocess.run([d/'test'],stdin=f,cwd=d,check=True)
if __name__=='__main__':
    run()
