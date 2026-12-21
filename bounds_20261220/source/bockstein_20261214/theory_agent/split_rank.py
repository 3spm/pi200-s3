"""Run python3 -B theory_agent/split_rank.py from bockstein_20261214.
Theory and explicit convergence assumptions are in split_rank.md.
"""
from pathlib import Path
import sys,json
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from inputs import ROOT,CERT
from family import constrained,chart_rows
from binary import rank,apply
from moore import evaluate,symbols
from r_join import R
from d3flags import chart_value

def fixed(A):
    assert not symbols(A)
    return evaluate(A,1)

def ledger(L0=67,k=5,g0=35):
    # I is extra noncycle rank out of f=13,14 in stem 201.
    # O includes all remaining length slack, including extra losses at f12..15.
    rows=[]
    for I in range(12):
        for O in range(L0+1-I):
            L=L0-I-O
            lo=max(1,k-I)
            hi=min((L-lo)//2,L-g0+2*O)
            if hi<0:continue
            a=L-2*hi
            assert a>=lo and L-hi>=g0-2*O and 3*hi+I<=2*L0-k-g0
            rows.append(dict(I=I,O=O,L=L,a=a,b=hi,G=L-hi))
    top=max(r['b']for r in rows)
    return dict(L0=L0,G0=g0,k=k,max_b=top,attaining=[r for r in rows if r['b']==top])

def check():
    m,_=constrained(CERT/'wide_affine.json.gz')
    r=R(m)
    u=m.data
    def D(n,s):return u.m[n,s,0]
    src=json.loads((ROOT/'work/global_rank_20261214/filtration9/source_vanishing_supplement.json').read_text())
    assert any(x['stem']==201 and x['filtration']==9 and x['invariants']['homology_dimension']==0 for x in src['records'])
    assert [u.dim[201,s]for s in range(10,15)]==[0,0,2,6,7]
    assert u.dim[200,11]==1 and D(200,11)[0][4]==1
    assert not any(u.h[200,12]+u.h[200,13])
    assert fixed(r.mat(201,13))==[16,16,4,0,0,0]
    assert fixed(r.mat(201,14))==[67,56,0,0,0,0,0]
    assert fixed(D(201,13))==[0]*6 and fixed(D(201,14))==[0,0,0,0,4,0,0]
    assert fixed(D(201,15))==[10,0,0,0,0]
    assert chart_value(chart_rows()['201,14'],8,64)==1<<2407
    # The nontriviality of d3 on mask 8 is the independent incoming17 result.
    # All possible earlier boundaries into 14 lie in <2,8,32>.
    assert all(not x or j in [1,3,5]for c in D(201,12)for j,x in enumerate(c))
    T=u.m[200,12,1]
    assert T[0][4]==D(200,12)[0][4] and not T[1][4] and not D(200,12)[1][4]
    assert all(c[0]==0 for c in T)
    assert all(c[2]==1 and c[6]==1 for c in T)
    # Tests 1 and 16 vanish on boundaries and leading doubles, have rank 2 on R14.
    assert [x&17 for x in [67,56]]==[1,16]
    assert rank([16,4])==rank([1,16])==2
    assert rank([10,64])==2
    t=json.loads((HERE/'rank_bound.json').read_text())['table']['IN23=2,OUT21=1,OUT23=1']
    assert t['cap']==67 and t['G0']==38
    res=dict(primary=ledger(),mixed=ledger(g0=38))
    assert [r['max_b']for r in res.values()]==[31,30]
    (HERE/'split_rank.json').write_text(json.dumps(res,indent=2)+'\n')
    print(res)
    return res

if __name__=='__main__':check()

