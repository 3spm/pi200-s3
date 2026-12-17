"""Check the stable chart and finite comparison inputs to k13.md."""
from pathlib import Path
from collections import Counter,defaultdict
from hashlib import sha256
from zipfile import ZipFile
from io import BytesIO
import json,sys
P=Path(__file__).resolve().parent
W=P.parents[1]/"work"
B=W/"baer"
Z=Path(sys.argv[1]).expanduser() if len(sys.argv)>1 else Path.home()/"Downloads/Pi200-work-log.zip"
def chart(data):
    return json.loads(data.decode().split("=",1)[1].strip().rstrip(";"))
with ZipFile(W/"sources/PI200_section217_certificate.zip") as z:
    with ZipFile(BytesIO(z.read("section202_input.zip"))) as y:S0=y.read("central/S0.js")
with ZipFile(Z) as z:C2=z.read("work/sub60/orientation/sources/C2.js")
assert sha256(C2).hexdigest()=="cce5ed28c96eb7d92c38afebc0273f6038bd7c62b8aaecd88dfee5711d889f42"
S,M=map(chart,(S0,C2))
def pos(J,i):
    b=J["bullets"][i]
    return round(b["x"]),round(b["y"])
def rows(J,n,s=None):
    return [i for i,b in enumerate(J["bullets"]) if round(b["x"])==n and (s is None or round(b["y"])==s)]
def surv(J,n):
    return sorted((pos(J,i)[1],i)for i in rows(J,n) if J["bullets"][i]["l"]==9000)
def arrows(J,i,r,k):
    assert J["bullets"][i]["l"]==10000-r
    assert any(d["i"]==i and d["j"]==[k] and d["r"]==r for d in J["diffs"])
    n,s=pos(J,i);assert pos(J,k)==(n-1,s+r)
def mul(i,w,k):
    n,s=pos(S,i);assert pos(S,k)==(n+w,s+1)
    assert [a["p"] for a in S["prods"][str(i)]if a["p"] and pos(S,a["p"][0])==(n+w,s+1)]==[[k]]
    assert [w,1] in S["degs_factors"]
def mat(p):
    ds=Counter();action=defaultdict(int);C=[]
    with p.open() as F:
        next(F)
        for line in F:
            n,s,j,count,*L=map(int,line.split())
            assert count*2==len(L) and j==ds[n,s]
            ds[n,s]+=1;C.append((n,s,j))
            for i,x in zip(L[::2],L[1::2]):
                m,f,k=C[i];w=n+1-m
                if x&1 and w in (1,2,4,8):
                    assert s==f+1
                    action[m,f,k,w]^=1<<j
    return ds,action
U,_=mat(B/'y170_20.res');Q,H=mat(B/'q110.res')
assert [(s,U[70,s])for s in range(1,16)if U[70,s]]==[(10,1),(13,1)]
assert U[71,8]==1
def unit(n,s):
    return [[n-1,s+2,0],[n,s,0]]
x,y,z=unit(57,6),unit(64,7),unit(71,8)
eq=json.loads((P/'k13u.json').read_text())
for a in [[None,x],[x,y],[y,z]]:assert a in eq
def q(n,s):
    d={}
    for l in (P/'k13q.txt').read_text().splitlines():
        r,a,b,k,i,*v=map(int,l.split())
        if (a,b)!=(n,s):continue
        assert i==0 and v in ([r],[0,r])
        d[k]=len(v)-1
    assert len(d)==Q[n-4,s-1] and U[n,s]==1
    return sum(v<<k for k,v in d.items())
assert q(70,13)==4
def cells(n,s):
    d=[]
    for l in (B/'q110.ids').read_text().splitlines():
        a,b,i,c,j=map(int,l.split())
        if (a,b)==(n,s):
            assert i==len(d)
            d.append(c)
    return d
assert cells(66,12)==[0,1,1] and cells(67,9)==[0,0]
assert Q[58,9]==1 and H[58,9,0,2]==0
assert Q[59,11]==0
assert Q[66,5]==1 and cells(66,5)==[1]
assert rows(M,66,5)==[426]and (5,426)in surv(M,66)
for n in [56,57,58,59,62,65,66,67]:
    for s in range(20):assert Q[n,s]==len(rows(M,n,s))
assert sorted(M["bullets"][i]["l"]for i in rows(M,66,12))==[3,9000,9000]
assert rows(S,67,9)==[632,633]and all(S['bullets'][i]['l'] in (4,9997) for i in [632,633])
assert rows(S,66,12)==[675,676]
arrows(S,633,3,675)
mul(655,0,676);mul(656,0,676)
assert rows(S,66,11)==[655,656]
# High correction and two optional stage truncations.
for n in [56,57]:
    for i in rows(M,n):
        if pos(M,i)[1]>=19:assert M['bullets'][i]['l']in (9000,2,3,4,9998,9997,9996)
assert len(surv(S,56))==1 and len(surv(S,57))==3
assert [s for s,i in surv(M,57)if s>=19]==[27,28,29]
assert surv(S,57)[0]==(10,446)
assert surv(M,58)[0]==(9,369)
cuts=[]
for n,t in [(57,11),(65,13)]:
    for i in rows(M,n+1):
        s=pos(M,i)[1]
        if s>=t:continue
        l=M["bullets"][i]["l"]
        if l>9000:
            r=10000-l
            assert 2<=r and s+r<t
            cuts.append([n+1,s,i,r])
assert cuts==[[58,6,329,4],[66,6,441,2],[66,7,469,2]]
# Stable 2-divisibility calculation.
assert not surv(S,61)
assert len(surv(S,62))==len(surv(M,62))==4
assert [i for s,i in surv(S,65) if s<11]==[457,458,540,591,614]
assert [i for s,i in surv(S,66) if s==12]==[676]
assert surv(S,58)==[(8,422),(30,933)]
prods=[(376,3,446),(418,1,457),(388,3,458),(462,3,540),(422,7,591),
       (614,0,636),(655,0,676),(457,1,498),(476,0,498)]
for i,w,k in prods:
    mul(i,w,k)
    assert S["bullets"][k]["l"]==9000
    assert i==476 or S["bullets"][i]["l"]==9000
arrows(S,476,2,499)
assert rows(S,65,5)==[499]and rows(S,66,4)==[498]
print(json.dumps(dict(sphere_sha256=sha256(S0).hexdigest(),moore_sha256=sha256(C2).hexdigest(),
    U70_before16=[10,13],U71_d2_8=[1],q_U70_13=[4],moore66_12_cells=cells(66,12),
    cuts=cuts,products=prods,sphere={n:surv(S,n)for n in [56,57,58,61,62,65,66]},
    moore={n:surv(M,n)for n in [56,57,58,59,62,65,66]},scope="high correction and conditional removal of U(70,13)"),indent=1))
