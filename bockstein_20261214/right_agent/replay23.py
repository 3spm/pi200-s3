"""Independent replay of the second line hitting U(200,23).
python3 -B replay23.py [--archive path_TO_master.zip | --rebuild path_TO_master.zip]
"""
from cert23 import O,E,E0,R,HERE,sha,key,claims,make
from collections import defaultdict,Counter
from pathlib import Path
from zipfile import ZipFile
import argparse,json

def lowbits(x):
    while x:
        yield (x&-x).bit_length()-1
        x &= x-1

def add(cols,x):
    a=0
    for i in lowbits(x):a^=cols[i]
    return a

def raw(z):
    src=E0+'merged.res'
    ids=E0+'ceta.ids'
    D=Counter();idx=[];A=defaultdict(int);cells=defaultdict(list)
    with z.open(src)as f:
        h=list(map(int,next(f).split()))
        assert h==[10,35,160,204,4704]
        for line in f:
            n,s,i,b,*r=map(int,line.split())
            assert i==D[n,s] and b*2==len(r)
            idx.append((n,s,i));D[n,s]+=1
            for u,v in zip(r[::2],r[1::2],strict=True):
                m,t,j=idx[u]
                assert t==s-1
                if 199<=m<=203 and 20<=t<=24:
                    A[m,t,n-m+1,j,i]^=v
    with z.open(ids)as f:
        for line in f:
            n,s,i,c,j=map(int,line.split())
            if (n,s) in ((203,21),(203,22),(202,24)):
                assert i==len(cells[n,s])
                cells[n,s].append([c,j-sum(D[m,s]for m in range(n-2*c))])
    return dict(hashes={p:sha(z.read(p))for p in (src,ids)},
        dims=[[n,s,D[n,s]] for s in range(20,26) for n in range(199,205)],
        terms=[[*k,v] for k,v in sorted(A.items()) if k[2]<=3],
        cells=[[*k,v] for k,v in sorted(cells.items())])

def check_xors(p,z=None):
    totals={}
    for name in R:
        rec=p[name]
        if z:
            source=z.read(name);assert sha(source)==rec['sha256']
            lines=source.splitlines()
            for i,eq in rec['lines'].items():assert json.loads(lines[int(i)].rstrip(b','))==eq
        eqs={int(i):[key(t)for t in eq]for i,eq in rec['lines'].items()}
        claims0={}
        for a,q,indices in rec['proofs']:
            x=set()
            for i in indices:
                for v in eqs[i]:x.symmetric_difference_update((v,))
            assert x==({tuple(a),()}if q else {tuple(a)})
            claims0[tuple(a)]=q
        assert claims0==dict(claims(name))
        totals[name]=claims0
        print(name,len(eqs),'source rows',len(claims0),'verified coordinates')
    return totals

def run(prim,proof,z=None):
    bits=check_xors(proof,z)
    D={(n,s):v for n,s,v in prim['dims']}
    A={(m,t,d,j,i):v for m,t,d,j,i,v in prim['terms']}
    def op(n,s,d,bit=0):
        return [sum(((A.get((n,s,d,j,i),0)>>bit)&1)<<i for i in range(D[n+d-1,s+1]))for j in range(D[n,s])]
    def V(n,s,d,j):
        return sum(bits[O][d,n,s,j,i]<<i for i in range(D[n+d-1,s+2]))
    def unit(j):return 1<<j
    C={(n,s):v for n,s,v in prim['cells']}
    assert (D[201,20],D[201,21],D[201,22],D[200,23],D[202,20])==(6,2,5,5,3)
    assert op(201,20,1)==[0,0,0,0,2,0]
    assert op(201,20,3,1)==[2,2,2,0,0,0]
    assert op(202,20,2)==[2,0,0]
    assert op(201,21,1)==op(201,21,3,1)==[0,0]
    assert op(200,23,1)==[0,0,0,0,0] and op(200,23,3,1)==[0,8,0,0,0]
    for n,s in [(203,21),(203,22),(202,24)]:
        B=op(n-1,s-1,2);H=op(n-2,s,2)
        # All selected Ceta bases are coordinate kernels modulo coordinate images.
        assert all(not x&(x-1)for x in H+B)
        assert len(set(H)-{0})==sum(bool(x)for x in H)
        assert C[n,s]==[[0,j] for j in range(D[n,s])if (1<<j)not in B]+[[1,j]for j,x in enumerate(H)if not x]
    assert C[203,22]==[[0,j]for j in range(4)]+[[1,j]for j in range(5)]
    assert C[202,24][3]==[0,3]
    assert all(not V(201,21,0,i)for i in range(2))
    assert all(not V(201,20,0,i)for i in [0,1,2,3,5])
    eta=sum(bits[E][0,203,22,i,3]<<i for i in range(9))
    assert eta==176==11<<4
    results=[]
    for i in (0,1,2,3,5):
        x=unit(i);y=int(i<3)
        assert not add(op(201,20,1),x)
        assert add(op(201,20,3,1),x)==add(op(202,20,2),y)
        w=V(201,20,1,i)^(V(202,20,0,0) if y else 0)
        result=((eta>>4)&w).bit_count()%2
        print('U20120',x,'middle',y,'obstruction',w,'[2]d3',result)
        results.append(result)
    assert results==[1,0,1,0,0]
    # The final x=32 value is already the literal zero in the ordinary chart.
    assert results[-1]==0
    return dict(scope='Uniform conditional U(201,20) d3 test 2 from the extension of 2 over eta and the actual Ceta secondary differential.',xor=[hex((1<<(2433+5*i))^q)for i,q in zip([0,1,2,3],results[:4],strict=True)],notes='See right_agent/second23.md and replay23.py.')

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--archive',type=Path)
    ap.add_argument('--rebuild',type=Path)
    args=ap.parse_args()
    f=HERE/'second23_primary.json'
    if args.rebuild:
        with ZipFile(args.rebuild)as z:
            make(z)
            f.write_text(json.dumps(raw(z),indent=1)+'\n')
    prim=json.loads(f.read_text())
    proof=json.loads((HERE/'second23_xor.json').read_text())
    if args.archive or args.rebuild:
        with ZipFile(args.archive or args.rebuild)as z:
            assert raw(z)==prim
            chart=json.loads(z.read('work/sub60/operations/d3_joint_solution.json'))['rows']['201,20']
            j=chart['quotient_tests'].index(2)
            assert chart['source_cycles']==[1,2,4,8,16,32]
            assert [int(row[j],16)for row in chart['columns_hex']]==[1<<k for k in (2433,2438,2443,2448,2453)]+[0]
            out=run(prim,proof,z)
    else:out=run(prim,proof)
    (HERE/'second23_rows.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':main()
