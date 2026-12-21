"""The two outgoing third differentials at filtration 33. No specialized chart choices."""
from chartcalc import *
import jumpcones as jc
import right33 as rc
from transfer29 import ordinary,L,Algebra
from collections import defaultdict
import hashlib
if not __debug__:raise RuntimeError("Enable checks.")
def overlap():
 dim,rows,z=rc.load()
 C,full=primary()
 assert all(dim[n,s]==full.get((n,s),0) for n in range(153,202)for s in range(24,37))
 A=Algebra(21)
 @cache
 def expand(w):
    if not w:return 1
    a=w[0];tail=w[1:]
    return xor(A.mm[a,A.base[sum(tail)][j]]for j in u.bits(expand(tail)))
 for i in range(22):
    m=[expand(w)for w in rc.words(i)]
    assert rank(m)==len(m)==len(A.base[i])
 new=defaultdict(int);ct=0
 for (s,n,i),lst in rows.items():
    for m,j,a in lst:
        g=n+1-m
        if g>21:continue
        ct+=1
        b=xor(expand(rc.words(g)[p])for p in u.bits(a))
        for l in u.bits(b):new[m,s-1,g,j,l]^=1<<i
 old={k:v for k,v in C.items()if v and 24<=k[1]<36 and 153<=k[0]and k[0]+k[2]-1<=201 and k[2]<=21}
 assert new==old,(len(new),len(old))
 print('PASS overlap with Milnor chart through weight 21,',ct,'blocks')
def lower():
 dim,_,z=rc.load()
 assert dim[153,26]==3
 file,eq=z['loweq']
 assert file=='ab461c6c062ffd03ade94293d7029a64a8d639d07e037b394a0eb083224b23dd'
 assert [i for i,v in eq]==list(range(15771,15782,2))
 # Each equation is a zero sum. Reducing in order must identify columns 0 and 2.
 piv={}
 def nf(v):
    v=set(v)
    while v and max(v)in piv:v.symmetric_difference_update(piv[max(v)])
    return v
 for i,row in eq:
    w=[tuple(g+h)for g,h in row]
    assert len(set(w))==len(w)
    v=nf(w);assert v
    piv[max(v)]=v
 for j in range(3):
    assert not nf([(153,26,j,0,154,24,i)for i in (0,2)])
 print('PASS d2 of mask 5 at 154,24 vanishes')
def stable():
 _,_,z=rc.load()
 name,digest,d=z['lin']
 assert hashlib.sha256(L.Z.read(name)).hexdigest()==digest
 db=L.db('Ceta_AdamsSS')
 q='select id,t-s,s,base,diff,level from Ceta_AdamsE2_ss where (t-s,s) in ((47,5),(46,8),(47,6),(48,3),(46,7)) order by id'
 assert list(map(list,db.execute(q)))==d
 assert L.ss('Ceta',47,st='s=5')==[(5,'1',None,9000),(5,'0','0',9997)]
 assert L.ss('Ceta',46,st='s=8')==[(8,'0','0',3)]
 assert not L.ss('Ceta',48,st='s=3')
 assert L.ss('S0',20,st='s=4')==[(4,'0',None,9000)]
 assert not L.ss('S0',19,st='s in (6,7)')
 print('PASS stable d3 on Ceta has rank 1, g survives')
def test():
 P0=rc.products()
 A=P0[154,24,47,5,2];B0=P0[153,27,47,5,2];C=P0[154,24,46,8,2]
 assert A==[[0]*4,[256,0,0,0]]and B0==[[0]*4,[4,0,0,0]]and C==[[4,0,0,0]]
 assert 256 in raw(201,29,2) and 4 in raw(200,32,2)
 assert not d2(201,29,256,2)and D(201,29,256,2)=={}
 assert not d2(200,32,4,2)
 assert B(201,29,2)==[77,8,64,2128,4192]
 assert all(not parity(y,5)for y in B(201,29,2))
 # y ranges over both stable basis vectors. z is the unknown representative of d3 x.
 poss=set()
 for z in range(16):
    for dy in (1,2,3):
        if all(not parity(app(B0[i],z)^app(C[0],5)*((dy>>i)&1),5)for i in range(2)):
            poss.add((z,dy))
 assert poss=={(z,2)for z in range(1,16,2)}
 print('PASS full Leibniz test, bit 1 of d3 x must be set')
 a,=P0[154,24,20,4];b,=P0[153,27,20,4]
 assert a==[11,2,4,8] and b==[1,2,16,0]and app(a,5)==15
 assert not d2(174,28,15)
 assert D(174,28,15)=={471:1,472:2}and B(174,28)==[64]
 for y in (2,5,8):
    o,bd=ordinary(174,28,y)
    assert bd==[64] and o=={h:([471]if h==1 else [472]if h==2 else [])if y==5 else []for h in (1,2,4,8,16,32)}
 assert all(app(b,z)&1 for z,_ in poss)
 print('PASS the original shared coefficient p471 equals one')
 a,=P0[180,29,20,4];b,=P0[179,32,20,4]
 assert a==[2,4,16,32,64,128,0]and b==[1,2,4,32,64,128]
 assert not d2(180,29,1)and not d2(180,29,32)
 assert ordinary(180,29,1)==({1:[471],2:[471],4:[472],8:[],32:[]},[16])
 assert ordinary(180,29,32)==({1:[],2:[],4:[],8:[],32:[0]},[16])
 def sec(n,s):return u.fixed(jc.u.m[n,s,0])
 assert sec(201,31)==[0,0,32,64,0]and sec(200,33)==[23,0,2,0,4,0,0,0]
 assert sec(200,34)==[0,64,64,64]
 assert sec(199,36)==[1,1,0,32,48,16,0,0]
 assert rank(sec(200,33))==3 and rank(sec(201,31))==2
 assert [app(a,x)for x in (1,32)]==[2,128]
 for q in (0,1):
    L0=[app(b,3^(q<<2)),app(b,32)]
    assert app(b,16)==64
    assert all(not app(sec(199,36),z)for z in L0)
    assert rank(L0+sec(200,34))==2+rank(sec(200,34))
 print('PASS d3 rank at least two at 200,33 independent modulo the full d2 image')
if __name__=='__main__':
 overlap();lower();stable();test()
