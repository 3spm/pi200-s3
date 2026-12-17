"""Finite records for the RP1_4 class 104 in rp104.md."""
import sqlite3, zipfile, sys
from pathlib import Path
if not __debug__:
    raise RuntimeError('Enable assertions')
path = Path(sys.argv[1]) if len(sys.argv)>1 else Path.home()/'Downloads/kervaire_database.zip'
z=zipfile.ZipFile(path)
conn=sqlite3.connect(':memory:')
def load(n):
    conn.deserialize(z.read('kervaire/'+n+'.db'))
def query(q):
    return list(conn.execute(q))
def ss(n):
    global prefix
    prefix=n+'_AdamsE2_'
    load(n+'_AdamsSS_t'+('200' if n in ('C2','RP1_4') else '261'))
def records(stem):
    return query(f'select s,base,diff,level from {prefix}ss where t-s={stem} order by s,id')
def row(stem,s):
    return [(a,d,l)for t,a,d,l in records(stem)if t==s]
def basis(stem,s):
    return [m for m, in query(f'select mon from {prefix}basis where t-s={stem} and s={s} order by id')]
def unresolved(stem):
    return [(s,a,l)for s,a,d,l in records(stem)if l>9000 and d is None]
def candidates(stem,lo=0):
    return [(s,a)for s,a,d,l in records(stem)if s>=lo and l>5000 and d is None]
def maps(n,t,vals):
    load('map_AdamsSS_'+n+'_t'+str(t))
    for k,x in vals.items():
        assert query(f'select map from map_AdamsE2_{n} where id={k}')==[(x,)]
def cof(n):
    table='cofseq_'+n
    load(table)
    return set(query('select iC,t-s,s,base,diff,level from '+table))
P=[('0',None,9000)]
ss('S0')
assert basis(66,15)==['8,1,9,1,32,1'] and row(66,15)==P
assert unresolved(67)==[(5,'0,1',9993)] # ruled out by the independent sphere data in nu65.md
maps('S0_to_tmf',261,{8:'6,1',9:'8,1',32:'7,1,9,1'})
ss('tmf')
assert basis(66,15)==['5,3,7,2'] and row(66,15)==P
assert not unresolved(67)
assert {'8,1,9,1;5,1,10,1','6,1,10,1;5,2,7,1'}<={r for r, in query('select rel from tmf_AdamsE2_relations')}
assert candidates(65)==[(13,'0'),(13,'1'),(16,'1'),(25,'0'),(33,'0')]
assert not unresolved(66)
T=cof('tmf__tmf_C2__tmf')
assert (0,66,15,'0','0,1',9999)in T and (1,66,16,'0,1','0',1)in T
ss('tmf_C2')
assert sorted(row(66,16))==[('0',None,9000),('1',None,9000)]
assert not unresolved(67)
# The five classes in degree 65 are all in the image of bottom inclusion.
assert candidates(65)==[(13,'0'),(14,'0'),(16,'1'),(25,'1'),(33,'0')]
assert not unresolved(66)
for s,a in candidates(65):
    assert any(c==1 and n==65 and t==s and b==a and d!=None and l<5000 for c,n,t,b,d,l in T)
print('tmf detects d₀e₀m at filtration 15. Its Moore image has exact filtration 16. π64 tmf has no 2-torsion.')
ss('C2')
assert not unresolved(65) and not unresolved(67)
assert row(64,31)==row(64,32)==P
assert basis(64,31)==['159,1,0'] and basis(64,32)==['131']
assert row(66,33)==row(66,34)==P and basis(66,33)==['140'] and basis(66,34)==['1,1,165,1,0']
maps('C2_to_tmf_C2',200,{0:'0',140:'4,8,1'})
maps('S0_to_tmf',261,{1:'1,1',165:'1,1,4,8'})
ss('tmf_C2')
assert row(66,33)==row(66,34)==P and basis(66,33)==['4,8,1'] and basis(66,34)==['1,2,4,8,0']
print('The Moore classes at 33, 34 map to distinct surviving tmf Moore symbols.')
ss('RP1_4')
assert candidates(67,15)==[(16,'0'),(31,'0'),(32,'0'),(33,'0'),(34,'0')]
assert not unresolved(67)
assert unresolved(68)==[(5,'0',9989)]
assert basis(68,5)==['104','93,1,0','92,1,0']
assert not [a for s,a,d,l in records(69)if s<=3 and l>9000 and 10000-l<=5-s]
assert row(67,31)==row(67,32)==P
assert basis(67,31)==['159,1,1'] and basis(67,32)==['199']
maps('RP1_4_to_RP3_4',200,{1:'0',104:'2,1,57',199:'131'})
ss('C2')
assert basis(65,5)==['2,1,57'] and row(65,5)==P and not unresolved(66)
T=cof('S0__C2__S0')
assert (1,65,5,'0','0',10000) in T and (2,64,5,'0','0',0) in T
print('Only possible new outgoing obstruction from 104 is d11 or a jump to 31–34. Pinch detects 31, 32. Class 104 pinches to νD₃.')
conn.close()
z.close()
