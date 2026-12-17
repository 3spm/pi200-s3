"""Third-page Moore boundary envelope from finite-source naturality."""
from bshort import *
import third as c,secondary as sec
from binary import *
from moore import combination
from pathlib import Path
import gzip,hashlib,tempfile,contextlib,io
from zipfile import ZipFile
def coeffs():
    f=here/'cones-b.json.gz'
    if '--archive' in sys.argv:
        with tempfile.TemporaryDirectory()as name:
            sec.HERE=Path(name)
            sec.load()
            import pickle
            with gzip.open(sec.HERE/'coefs.pkl.gz','rb')as src:M,_=pickle.load(src)
        if '--write' in sys.argv:
            f.write_bytes(gzip.compress(json.dumps([[k,n,s,mat]for(k,n,s),mat in M.items()],separators=(',',':')).encode(),mtime=0))
    d={(k,n,s):cols for k,n,s,cols in json.loads(gzip.decompress(f.read_bytes()))}
    if '--archive' in sys.argv:assert M==d
    return d
def input_model():
    with ZipFile(here/'seven-inputs.zip')as a,ZipFile(here/'cells.zip')as b,tempfile.TemporaryDirectory()as name:
        class Join:
            def read(self,key):return b.read(key)
            def open(self,key):return (a if key in a.namelist()else b).open(key)
        sec.HERE=Path(name)
        P=c.Primary(Join())
    M=coeffs()
    c.closure(M)
    t=c.Third(M,P,left=173,high=29)
    for name in ('r_join','hidden_right','fiber_wide','compatibility_joint','fiber_sigma','fiber_left','beta','mixed196','direct694'):
        for v in json.loads((old/'swarm'/(name+'.json')).read_text())['xor']:t.tx.add(int(v,16))
    for bit in [2407,2251]:t.tx.add((1<<bit)^1)
    t.match()
    t.commute()
    return t
def V(t):
    # Solve pivots in increasing order. Fresh formal variables follow
    # the external chart, with bit zero reserved for a constant.
    nxt=6382
    vals=[]
    for a in range(t.num):
        if a not in t.piv:
            nxt+=1
            w=1<<nxt
        else:
            deps,b=t.piv[a]
            w=t.tx.reduce(b)
            for j in deps:
                assert j<a
                w^=vals[j]
        vals.append(w)
    return vals

def columns(t,vals,key):
    k,n,s=key
    Q=t.target(k,n-1,s+3)
    start,d,h=t.alloc[key]
    out=[]
    for i in range(d):
        a={}
        for j,v in enumerate(Q.reps):
            for b in bits(vals[start+i*h+j]):a[b]=a.get(b,0)^v
        out.append({b:y for b,y in a.items()if y})
    return out


def certify(t,vals,f):
    P=t.P
    a=1,201,f-3
    b=1,200,f
    lo,hi=t.spaces(*a)[0]
    assert rank(lo)==rank(hi)==rank(lo+hi)
    def raw(k,y):return apply(P.raw(*k)[0],y)
    left=compose(P.raw(*a)[0],lo)
    assert len(left)==rank(left)
    d={x:{i:raw(b,v)for i,v in col.items()}for x,col in zip(left,columns(t,vals,a),strict=True)if col}
    h=P.Q(200,f-1,1)
    assert h==u.h[200,f-1]
    Q=compose(P.raw(*b)[0],t.target(*b).boundaries)
    B=chart[f'201,{f-3}']
    assert B['target_B2_is_exact']
    N=P.dim[200,f]
    T=units(N)
    assert N==u.dim[200,f]
    def pre(span):
        return basis([y&((1<<N)-1)for y in kernel(T+h+Q+span)])
    def upper(d):return basis([v for col in d.values()for v in col.values()])
    def top(k):
        z=k&((1<<P.dim[201,f-3])-1)
        assert z==k and z in B['source_cycles']
        assert B['source_cycles_exact']
    paid=B['target_B2_upper'][:]
    extra=0
    rem=d.copy()
    if f==17:
        assert chart_value(B,8,64)==1<<2407 and paid==[10]
        S=pre(upper(d))
        assert rank(S)==5 and all(Solver(S).contains(x)for x in [1,4,10,34,64])
        # Paid independent ordinary d3 on 8 is in the space by naturality.
        assert set(d[8].values())=={34,4}
        ans=len(S)-2
    else:
        if f==19:
            assert set(d)<={1,2,32}
            for k in (1,2):
                if k in d:top(k);rem.pop(k)
            extra=int(bool(rem));rem={}
        if f==20:
            assert set(d)=={2,8,144}
            top(2);rem.pop(2)
            assert set(rem[144].values())=={64} and 64>=1<<N
            extra=1;rem.pop(8)
        if f==21:
            assert len(d)<=2
            extra=len(d);rem={}
        if f==25:
            assert set(d)=={32}
            assert d[32].get(0)==8 and N==3
            assert not any(v&8 for k,v in d[32].items()if k)
            assert not Q and not any(h)
            rem={}
        if f==30:
            assert paid==[64]
            for x,y in [(4,32),(8,16)]:
                top(x)
                assert d[x]=={0:y}
                paid.append(y)
        S=pre(upper(rem))
        ans=rank(S+paid)-rank(paid)+extra
    return dict(t=f,V=left,columns=d,H=h,W2=Q,envelope=S,paid=paid,free_columns=extra,cap=ans)
def run():
    with contextlib.redirect_stdout(io.StringIO()):
        t=input_model()
        vals=V(t)
    caps={17:3,19:3,20:1,21:2,25:0,29:1,30:0}
    rows=[certify(t,vals,f)for f in caps]
    assert {r['t']:r['cap']for r in rows}==caps
    s=json.dumps(dict(variables=t.num,pivots=len(t.piv),rows=rows),indent=1)+'\n'
    file=here/'jumpcones.json'
    if '--write'in sys.argv:file.write_text(s)
    assert file.read_text()==s
    print('PASS',t.num,'third-page coefficients,',len(t.piv),'pivots. Projected limits',caps)
if __name__=='__main__':run()
