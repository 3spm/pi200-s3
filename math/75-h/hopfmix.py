"""Secondary scalar test for the stabilized Hopf comparison."""
from collections import defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory
import gzip
import json
import subprocess
import sys

if not __debug__:
    raise RuntimeError('Keep assertions enabled')
here = Path(__file__).resolve().parent
math = here.parent
sys.path.insert(0, str(math/'74-theory'))
import j34
upper = j34.upper
data = upper.comparison.data
sys.path.insert(0, str(data/'thirdpage'))
from kappa import Algebra, Resolution, bits

A = Algebra(12)
one = ((),(),-1)


class Primary:
    def __init__(self, columns):
        self.out = defaultdict(dict)
        self.inc = defaultdict(dict)
        self.g = defaultdict(list)
        for y, col in columns.items():
            n,s,i = y
            self.g[n,s].append(y)
            for x,b in col.items():
                assert x[1]+1 == s and x[0] <= n
                if n+1-x[0] <= 12:
                    self.out[x][y] = b
                    self.inc[y][x] = b


def ordinary():
    raw = json.loads(gzip.decompress((math/'44-doubling/primary28.json.gz').read_bytes()))
    return Primary({(n,s,i):{(n+1-d,s-1,j):b for d,j,b in col}
                    for n,s,i,col in raw})


def comparison(work):
    src,alg,cc,exe,output = (work/t for t in ('res','alg','check.cc','check','out'))
    upper.resolution(src)
    upper.comparison.powers(alg,upper.Algebra(12))
    code = j34.comparison().replace('ceilingN=200; ceilingS=34',
                                    'ceilingN=202; ceilingS=27')
    # Reduce all operation entries required on the indicated strip.
    cc.write_text(code[:code.index('    dump(argv[4]);')]+r"""
    ofstream out(argv[4]);
    for(int s=21;s<=27;++s) for(int n=192;n<=202;++n)
      for(int d=0;n+d<=202;++d) for(int v:loc[s][n])
       for(int u:qloc[s][n+d]) for(int k=0;k<dim[d];++k){
        auto& w=B.W; w.bit(Q[u].ptr[d]+G[v].i*dim[d]+k);
        out<<n<<" "<<s<<" "<<G[v].i<<" "<<n+d-5<<" "<<s-1<<" "<<Q[u].i<<" "<<k;
        while(w.b4[0]){
            I i=w.top();
            if(!i || !B.piv[i]){out<<" "<<i; w.bit(i);continue;}
            auto row=B.get(B.piv[i]);
            for(I j=1;j<=*row;++j) w.bit(row[j]);
        }
        out<<"\n";
       }
}
""")
    subprocess.run(['c++','-std=c++17','-O2','-I',data/'baer',cc,'-o',exe],check=True)
    subprocess.run([exe,alg,src,data/'lin38.res',output,'1'],check=True)
    values = {}
    for line in output.read_text().splitlines():
        n,s,i,m,t,j,k,*v = map(int,line.split())
        assert len(v)==len(set(v))
        values.setdefault(((n,s,i),(m,t,j)),{})[k] = set(v)
    def F(x,y):
        assert x[1]==y[1]+1
        if x[0]>y[0]+5:
            return {}
        r = values[x,y]
        assert len(r)==len(A.base[y[0]+5-x[0]])
        return {k:v for k,v in r.items() if v}
    return F


def reduce_row(row, pivots):
    r = set(row)
    while r and max(r) in pivots:
        r ^= pivots[max(r)]
    return r


def secondary(C,lo,hi,first,last,chart):
    """No gauge. Use just the unshifted signed equations through degree 7."""
    pivots = {}
    def add(r):
        v = reduce_row(r,pivots)
        if v:
            assert max(v)!=one
            pivots[max(v)] = v
    if chart:
        for line in (math/'44-doubling/ordinary28.txt').read_text().splitlines():
            if line=='-1':
                break
            n,s,i,r,*terms = map(int,line.split())
            if not(lo<n<=hi and first<=s<=last-2):
                continue
            if r and not(r==1 and terms[0]==0):
                continue
            for y in C.g[n-1,s+2]:
                v = {((n,s,i),y,0)}
                if r and (terms[1]>>y[2])&1:
                    v.add(one)
                add(v)
    for d in range(1,8):
        for s in range(first,last-2):
            for n in range(lo,hi+1):
                m = n+d-2
                if not lo<=m<=hi:
                    continue
                for x in C.g[n,s]:
                    for z in C.g[m,s+3]:
                        rows = [set() for _ in A.base[d]]
                        for y,b in C.out[x].items():
                            e = m+1-y[0]
                            if e<0:
                                continue
                            for k in range(len(A.base[e])):
                                for i in bits(A.mulvec(1<<k,b,e,d-e)):
                                    rows[i] ^= {(y,z,k)}
                        for y,b in C.inc[z].items():
                            e = y[0]+1-n
                            if e<0:
                                continue
                            for k in range(len(A.base[e])):
                                for i in bits(A.mulvec(b,1<<k,d-e,e)):
                                    rows[i] ^= {(x,y,k)}
                            # The section of the two initial arrows is
                            # taken before the final left correction.
                            paths = []
                            for v,h in C.out[x].items():
                                if v in C.inc[y]:
                                    for p in A.vec(h,v[0]+1-n):
                                        for q in A.vec(C.inc[y][v],y[0]+1-v[0]):
                                            paths.append((q,p))
                            if paths:
                                sec = A.secprod(paths,e+1)
                                for p in A.vec(b,d-e):
                                    for i in bits(A.obstruction(p,sec)):
                                        rows[i] ^= {one}
                        for r in rows:
                            add(r)
    return pivots


def check(U,S,F,pu,ps,tests,target,expected):
    # Each mask selects a sum of Milnor coefficients in the total row.
    unknown = set()
    cu,cs = defaultdict(set),defaultdict(set)
    for x,y,mask in tests:
        n,s,_ = x
        m,t,_ = y
        assert t==s+1
        d = m+6-n
        assert 0 < mask < 1<<len(A.base[d])
        def hit(value):
            return (value & mask).bit_count() % 2
        # Three possible positions of F on a primary three-arrow path.
        for v in U.out[x]:
            for w in U.out[v]:
                assert not F(w,y)
            for w in S.inc[y]:
                assert not F(v,w)
        for w in S.inc[y]:
            for v in S.inc[w]:
                assert not F(x,v)
        # Unknown secondary comparison on either side of a primary arrow.
        for v,b in U.out[x].items():
            e = m+5-v[0]
            if e>=0:
                for k in range(len(A.base[e])):
                    if hit(A.mulvec(1<<k,b,e,d-e)):
                        unknown ^= {(v,y,k)}
        for v,b in S.inc[y].items():
            e = v[0]+5-n
            if e>=0:
                for k in range(len(A.base[e])):
                    if hit(A.mulvec(b,1<<k,d-e,e)):
                        unknown ^= {(x,v,k)}
        # Coefficientwise in the free labels of F. Label zero denotes one.
        for h in range(n-1,m+6):
            e = h+1-n
            for v in U.g[h,s+2]:
                for i,r in F(v,y).items():
                    for k in range(len(A.base[e])):
                        if hit(A.mulvec(1<<i,1<<k,d-e,e)):
                            for b in r:
                                cu[b] ^= {(x,v,k)}
            for v in S.g[h-4,s-1]:
                for i,r in F(x,v).items():
                    for k in range(len(A.base[d-e])):
                        if hit(A.mulvec(1<<k,1<<i,d-e,e)):
                            for b in r:
                                cs[b] ^= {(v,y,k)}
    assert unknown == {(target[0],target[1],0)}
    result = set()
    for rows,piv in [(cu,pu),(cs,ps)]:
        for b,r in rows.items():
            w = reduce_row(r,piv)
            assert not w or w=={one}, (b,w)
            if w:
                result ^= {b}
    assert result==expected
    print('PASS',sum(t[2].bit_count() for t in tests),'rows isolate',target,
          'with',len(result),'remaining primary labels',flush=True)


def verify(F):
    U = ordinary()
    S = Primary(Resolution(data/'lin38.res',180,198).d)
    pu = secondary(U,189,203,20,28,True)
    # An equation ending in stem m can pass through m+1 via a scalar.
    ps = secondary(S,188,197,20,27,False)
    a,b = (194,24,0),(196,25,1)
    P = [((195,23,1),a,3),((198,23,0),a,1),((198,23,2),a,1)]
    R = [((195,24,3),b,3),((199,24,1),b,2)]
    check(U,S,F,pu,ps,P,((199,24,1),a),
          F((196,25,0),a).get(1,set()) ^ F((196,25,1),a).get(1,set()))
    check(U,S,F,pu,ps,P+R,((201,25,1),b),
          F((199,26,0),b).get(0,set()) ^ F((199,26,1),b).get(0,set()))
    assert all(not F((201,25,1),z) for z in S.g[196,24])
    assert all(not F(v,b) for v in U.g[201,26])
    assert len(U.g[199,26])==6
    assert all(not F(v,b) for v in U.g[199,26] if v[2] in (0,2,4,5))
    print('PASS the mixed top entry on Y26 with bit 8 zero reads only bit 2')


if __name__=='__main__':
    with TemporaryDirectory() as tmp:
        verify(comparison(Path(tmp)))
