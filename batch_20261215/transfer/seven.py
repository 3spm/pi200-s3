"""Seven double tests. Run in the transfer directory with python3 -B seven.py."""
from verify import *
from goals2 import testgoals,nu,eta
from hproof import hgoals
from inputs import HOME_ZIP
from binary import kernel, compose,basis
from itertools import product
import gzip,sqlite3
if not __debug__:raise RuntimeError('Enable assertions')
def xor_witnesses(z):
 total=set()
 for t,k in enumerate((nu,eta,O,O)):
    with gzip.open(here/f'tests{t}.json.gz','rt')as f:d=json.load(f)
    if z is not None:
        raw=z.read(k)
        assert hashlib.sha256(raw).hexdigest()==d['sha256']
        lines=raw.splitlines()
    assert set(map(int,d['rows']))==set().union(*d['proofs'])
    for i,r in d['rows'].items():
        if z is not None:assert json.loads(lines[int(i)].rstrip(b','))==r
        total.add((k,i))
    for g,ids in zip((hgoals if t==3 else testgoals)(k),d['proofs'],strict=True):
        a=set()
        for i in ids:a.symmetric_difference_update(readrow(d['rows'][str(i)]))
        assert a==g
 print('PASS',len(total),'distinct original rows, 54 XOR identities')
 return len(total)
def table(P):
 U=P.Q
 assert P.dim[204,18]==1 and P.dim[203,20]==5
 assert U(200,18,4)==[0,1,1,0,0] and U(200,19,4)==[4,0,0,0,24]
 assert P.raw(4,204,18)[0]==[2,12,16,32] and P.raw(4,203,20)[0]==[1,2,16,32,64,128]
 assert U(200,20,4)==[2,0,0,0]
 assert U(200,20,2)==[0,0,2,0] and U(200,21,2)==[0,16,0,0,0,16]
 assert P.dim[202,20]==3 and P.dim[201,22]==5
 assert P.raw(2,202,20)[0]==[1,8,16,64] and P.raw(2,201,22)[0]==[1,2,4,8,64,256]
 assert P.dim[202,21]==4 and P.dim[201,23]==6
 assert U(200,21,2)==[0,16,0,0,0,16] and U(200,22,2)==[0,16,0,32]
 assert P.raw(2,202,21)[0]==[1,2,16,544,64,128,256] and P.raw(2,201,23)[0]==[1,2,4,8,64]
 assert P.dim[202,23]==4 and P.dim[201,25]==6
 assert not any(U(200,23,2)+U(200,24,2))
 assert P.raw(2,202,23)[0]==units(9) and P.raw(2,201,25)[0]==units(8)
 m,_=constrained(CERT/'wide_affine.json.gz')
 A=R(m)
 for s,X in [(19,[8,8,0,0,23]),(20,[0,0,4,4])]:
    assert fixed(A.mat(200,s))==X
    assert not any(fixed(m.data.m[200,s,0]))
 assert fixed(m.data.m[200,18,0])==[0,0,1,0,0]
 assert fixed(m.data.m[200,17,0])==[0]*7
 assert fixed(m.data.m[200,21,0])==[0,1,0,0,1,0]
 assert all(not any(fixed(m.data.m[n,s,0])) for n,s in [(202,19),(204,19),(202,23)])
 assert fixed(m.data.m[202,21,0])==[0]*4
 assert fixed(A.mat(200,21))==[0,20,26,0,0,16]
 assert rank(compose(fixed(A.mat(200,21)),[1,4,8,18,32]))==3
 assert fixed(m.data.m[202,20,0])==[10,0,0]
 # Extra tests are independent even before removing uncharged source losses.
 assert rank([8,8,0,0,23])==2 and apply([8,8,0,0,23],3)==0
 assert apply(U(200,19,4),3)==4
 for useR,e1,v1,h in product((0,1),repeat=4):
    # Tests [12], [4], [1]. The hidden test applies on the literal eta kernel.
    masks=[q for q,a in [(12,useR),(4,e1),(1,v1)]if a]
    assert rank(masks)==sum([useR,e1,v1])
    assert all(dot(v,2)==0 for v in masks) and apply(U(200,20,2),2)==0
    assert rank(masks+[2]*h)==sum([useR,e1,v1,h])
 for Q in ([],[1],[2],[3],[1,2]):
    # Coordinates in the projected plane are [1] and [4], in this order.
    test18=all(q&1==0 for q in Q)
    test19=rank(Q+[2])>rank(Q)
    assert test18+test19==2-rank(Q)
 print('PASS cone bases, first and next symbols, simultaneous ranks')
def thirds(P):
 d=chart_rows()
 def row(n,s):
    r=d[f'{n},{s}']
    assert r['source_cycles_exact'] and r['target_B2_is_exact']
    return r
 def trace(name,i):
    return int(json.loads((old/'swarm'/(name+'.json')).read_text())['xor'][i],16)
 def test(n,s,q,T):
    r=row(n,s)
    assert not any(dot(q,z)for z in r['target_B2_upper'])
    assert r['source_cycles']==units(len(T))
    for x,z in zip(r['source_cycles'],T):
        assert chart_value(r,x,q)==z
 f=lambda i:trace('fiber_wide',i)
 k=lambda i:trace('core',i)
 test(202,17,2,[0]*6)
 test(202,19,10,[f(376),f(377),f(365)^f(377),0,k(425)])
 assert row(202,20)['source_cycles']==[2,4]
 assert row(202,20)['target_B2_upper']==[]
 assert all(chart_value(row(202,20),v,8)==0 for v in [2,4])
 assert chart_value(row(200,21),1,8)==1<<2343
 test(202,22,1,[k(427),f(367),0])
 test(204,18,2,[0])
 r=row(200,23)
 assert r['source_cycles']==units(5) and r['target_B2_upper']==[16]
 assert r['quotient_tests']==[1,2,4,8,32]
 for v,p in [(4,2249),(8,2257)]:
    assert [chart_value(r,v,h)for h in r['quotient_tests']]==[0,0,0,0,1<<p]
 assert 2257 in json.loads((here/'result.json').read_text())['newly_forced_ones']
 r=row(204,17)
 assert r['source_cycles']==[1,2,4,8] and r['target_B2_upper']==[]
 assert all(chart_value(r,4,h)==0 for h in [1,4])
 # Partial lift of h4 to the Moore spectrum. The basis is unique.
 with ZipFile(here/'seven-inputs.zip') as z:
    db=sqlite3.connect(':memory:')
    data=z.read('kervaire/C2_AdamsSS_t200.db')
    if '--archive' in sys.argv:
        with ZipFile(os.environ.get('PI200_LIN',Path.home()/'Downloads/kervaire_database.zip')) as external:
            assert external.read('kervaire/C2_AdamsSS_t200.db')==data
    if hasattr(db,'deserialize'):db.deserialize(data)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            file=Path(tmp)/'c.db';file.write_bytes(data)
            sqlite3.connect(str(file)).backup(db)
    def stable(w,s):return list(db.execute('select id,diff,level from C2_AdamsE2_ss where t-s=? and s=?',(w,s)))
    assert stable(15,1)==[(24,None,9000)] and stable(14,3)==[]
    db.close()
 assert P.dim[189,16]==10 and P.dim[188,18]==5 and P.dim[189,18]==8
 assert not any(P.Q(189,17,1))
 assert P.Q(189,16,16)==[0,0,3,0,0,2,0,0,0,8]
 assert P.Q(188,19,16)==[0,8,0,0,0,4,0]
 r=row(189,16)
 assert r['target_B2_upper']==[] and r['source_cycles']==[1,2,4,8,16,64,128,256,512]
 for v,j,image in ((132,189,3),(516,191,11)):
    assert apply(P.Q(189,16,1),v)==0
    assert apply(P.Q(189,16,16),v)==image
    assert chart_value(r,v,32)==k(183)^k(j)
 assert rank([3,11,4])==3
 print('PASS d3 projected ranks at most (1,0,0,0,0,0)')
def count():
 old={(a,b)for a in range(3,62)for b in range(27) if a+b<=61 and a+2*b<=64 and a+3*b<=87}
 assert len(old)==960
 out=[]
 for rho in range(8):
    S=set()
    for I in range(62):
        for O in range(62-I):
            L=64-I-O
            # Enumerate J up to dim U(201,17).
            for J in range(min(O,3)+1):
                low=max(3,10-I-J)
                gm=max(39-I,48-I-min(4,I)-rho)-2*O+2*J
                for b in range(max(0,L-61),min((L-low)//2,L-gm)+1):
                    a=L-2*b
                    assert a+3*b<=80+rho and 3*b<=74+rho
                    S.add((a,b))
    assert S<=old
    item=dict(rho_le=rho,H=max(a+3*b for a,b in S),b=max(b for a,b in S),
       at_L64_min_a=min(a for a,b in S if a+2*b==64),outer_pairs=len(S),excluded=len(old-S))
    print(item);out.append(item)
    if rho==7:assert S==old
 return out
if __name__=='__main__':
 assert hashlib.sha256((here/'seven-inputs.zip').read_bytes()).hexdigest()=='f9fcf862b5e3efef6f0b94db4d234ec1c8a7d590fc1a56aaac746bd39a21ac86'
 with ZipFile(here/'seven-inputs.zip') as a,ZipFile(here/'cells.zip') as b,tempfile.TemporaryDirectory() as tmp:
    class Join:
        def read(self,name):return b.read(name)
        def open(self,name):return (a if name in a.namelist() else b).open(name)
    c.HERE=Path(tmp)
    if '--archive' in sys.argv:
        with ZipFile(HOME_ZIP) as z:
            for k in a.namelist()+b.namelist():
                if k.endswith(('.ids','.res')):assert Join().open(k).read()==z.read(k)
            n=xor_witnesses(z)
    else:n=xor_witnesses(None)
    P=c.Primary(Join())
    table(P);thirds(P)
 ans=dict(raw_rows=n,conditional=count())
 txt=json.dumps(ans,indent=2)+'\n'
 if '--write' in sys.argv:(here/'seven.json').write_text(txt)
 else:assert txt==(here/'seven.json').read_text()
