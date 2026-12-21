"""Global rank bounds for actual longer jumps. Standard-library replay.
Use --generate to search for certificates with the optional C++ optimizer.
Every reported upper bound uses only nonnegative integer row combinations.
"""
from pathlib import Path
import json,math,subprocess,sys,tempfile
from fractions import Fraction
from collections import defaultdict
here=Path(__file__).resolve().parent
root=here.parents[1]
out=root/'outputs'
if not __debug__:raise RuntimeError('Use assertions')
# 12 through 37. The nondivisible C2 in F38 is kept separately.
cap=dict(enumerate([2,6,6,8,3,5,4,5,4,4,1,1,2,2,2,0,0,2,2,0,1,1,1,0,0,1],12))
assert sum(cap.values())==63 and sum(cap[s]for s in range(12,18))==30
grades=list(cap)
edges=[(s,t)for s in grades for t in grades if cap[s] and cap[t] and
       ((t>=s+3 and s>=13)or (t-s==2 and t in (14,15,17,19,24,26)))]
def x(s,t):return f'm{s}.{t}'
def V(tag,s):return tag+str(s)
def v(tag,*ss):return [V(tag,s) for s in ss]
def acc(tag,lo=12,hi=37):return v(tag,*range(lo,hi+1))
def starts(s):return [x(i,j)for i,j in edges if i==s]
def ends(t):return [x(i,j)for i,j in edges if j==t]
def model():
    R={}
    def row(name,c,*parts):
        d=defaultdict(int)
        for coef,items in parts:
            for f in items:d[f]+=coef
        assert name not in R
        R[name]=c,{k:y for k,y in d.items()if y}
    def eq(name,c,*parts):
        row(name,c,*parts)
        row(name+' reverse',-c,*[(-coef,items) for coef,items in parts])
    for t in grades:
        eq(f'grade {t}',cap[t],(1,starts(t)+ends(t)),(1,[V(q,t)for q in 'azi']))
    # z extra outgoing from X, i all other missing length including extra incoming.
    # I is extra outgoing from U201. Include only the low source rows we use.
    for s in range(12,18):
        row(f'incoming from {s} onward',0,(1,acc('I',s,17)),(-1,acc('i',s+2)))
    for s,top in zip(range(12,18),[2,6,5,4,5,3]):
        row(f'stem 201 source {s}',top,(1,v('I',s)))
    # Known split sources. v is the loss through the shared Moore row 12.
    row('split 12',-1,(-1,v('a',12)))
    row('split 13 independent',-1,(-1,v('a',13)))
    for s,c in [(13,3),(14,2),(15,1),(16,1),(17,1)]:
        row(f'split {s}',-c,(-1,v('a',s)+v('I',s)+([]if s<15 else v('v',s))))
    row('shared V12',0,(1,acc('v',15,17)),(-1,v('I',12)))
    row('protected column at 12',1,(1,acc('v',15,17)))
    # Raw order-two symbols from R and explicit lifts, modulo paid B.
    for s,c in [(15,2),(16,2)]:
        row(f'order two {s}',cap[s]-c,(1,starts(s)+v('z',s)),
            (-1,v('I',s)))
    eq('first double',1,(1,[x(12,14)]+v('z',12)))
    for s in [13,15,22,24]:row(f'two step {s}',1,(1,[x(s,s+2)]))
    row('two step 17',2,(1,[x(17,19)]))
    for s in (17,24):
        row(f'short loss {s}',-1,(-1,[x(s,s+2)]+v('z',s)+v('i',s+2)))
    # Y-target deductions y and Moore losses v. Hidden tests use the next Y row.
    tests={16:1,17:4,19:2,20:1,21:3,22:1,24:1,25:1,26:1,29:1,30:1,33:1}
    assert sum(c for s,c in tests.items()if s>=19)==13
    for s,c in tests.items():
        row(f'generator {s}',-c,(-1,starts(s)+v('a',s)+v('z',s)+v('y',s)
           + (v('v',s)if s in (16,17)else [])))
        row(f'Y test capacity {s}',c-(s in (16,17)),(1,v('y',s)))
    # At 17 the hidden test targets 18, at 24 and 26 the targets are 25,27.
    # The other retained tests are primary.
    for u in range(16,34):
        charged=[s for s in tests if s+(s in (17,24,26))<=u]
        if charged:row(f'Y before {u+1}',0,(1,v('y',*charged)),(-1,acc('z',12,u-2)))
    # In T13 every additional incoming boundary from 13+ inside the prefix
    # lowers both length and double allowance. Loss of the second lift at 12
    # removes an entire double from the prefix.
    pre=[x(s,t)for s,t in edges if t<=17]
    row('truncated at 13',5,(1,pre+v('z',12)+acc('i',12,17)),(-1,v('I',12)+v('y',17)))
    # In the earlier cut at 14 the allowance through 18 is 7 + m.
    # Paid loss at the Y18 target may also drop a primary or hidden R test.
    for s in [13,14]:
        row(f'normalization {s}',0,(1,v('n',s)),(-1,v('I',s)))
        row(f'normalization cap {s}',2,(1,v('n',s)))
    row('truncated at 14',7,(1,[x(s,t)for s,t in edges if t<=18]),(-1,v('n',13,14)+v('y',17)))
    return R

def goals():
    def obj(f):return {x(s,t):f(t-s) for s,t in edges if f(t-s)}
    A={f'at least {d}':obj(lambda j:int(j>=d))for d in range(3,26)}
    A.update({f'exact {d}':obj(lambda j:int(j==d))for d in range(3,25)})
    A.update({f'3 through {d}':obj(lambda j:int(3<=j<=d))for d in range(4,10)})
    A['total distance']=obj(lambda j:j)
    A['excess over two']=obj(lambda j:j-2)
    for d in [4,5,6,7,8,9,10,12,14,16]:
        A[f'long and at least {d}']=obj(lambda j:int(j>=3)+int(j>=d))
    return A
def solve(R,G):
    names=list(R)
    cols=sorted(set(k for c,a in R.values()for k in a))
    lines=[f'{len(R)} {len(cols)} {len(G)}']
    def vec(a):return ' '.join(str(a.get(k,0))for k in cols)
    lines.extend(str(c)+' '+vec(a) for c,a in R.values())
    lines.extend(vec(a)for a in G.values())
    with tempfile.TemporaryDirectory()as temp:
        exe=Path(temp)/'jumpopt'
        subprocess.run(['c++','-std=c++17','-O3',str(here/'jumpopt.cpp'),'-o',str(exe)],check=True)
        ans=subprocess.run([str(exe)],input='\n'.join(lines)+'\n',text=True,capture_output=True,check=True)
    def cert(s):
        z=[Fraction(t).limit_denominator(100000)for t in s.split()[:len(names)+1]]
        den=math.lcm(*(v.denominator for v in z))
        return dict(den=den,numerator=int(z[0]*den),rows={k:int(f*den)for k,f in zip(names,z[1:],strict=True)if f})
    return {key:cert(line)for key,line in zip(G,ans.stdout.splitlines(),strict=True)}
def verify(R,G,C):
    assert set(G)==set(C)
    values={}
    for key,target in G.items():
        z=C[key]; den=z['den']
        assert isinstance(den,int) and den>0
        total=0;coef=defaultdict(int)
        for k,vv in z['rows'].items():
            assert isinstance(vv,int) and vv>0
            b,a=R[k];total+=vv*b
            for j,u in a.items():coef[j]+=vv*u
        assert total==z['numerator']
        for j,q in target.items():coef[j]-=den*q
        assert all(c>=0 for c in coef.values()),(key,[(j,c)for j,c in coef.items()if c<0])
        values[key]=total//den
    return values
def run():
    R=model();G=goals();path=here/'jump-dual.json'
    if '--generate'in sys.argv:
        C=solve(R,G)
        verify(R,G,C)
        path.write_text(json.dumps(C,indent=1)+'\n')
    C=json.loads(path.read_text())
    val=verify(R,G,C)
    rows=['minimum_jump,total_rank_cap,exact_jump_rank_cap']
    for d in range(3,26):rows.append(f"{d},{val[f'at least {d}']},{val.get(f'exact {d}',0)}")
    f=out/'Pi200-jump-bounds.csv'
    txt='\n'.join(rows)+'\n'
    if '--generate'in sys.argv:f.write_text(txt)
    assert txt==f.read_text()
    print('PASS',len(C),'integer combinations,',len(R),'inequalities,',len(edges),'possible jump cells')
    print('cumulative',list(val.values())[:23])
    print('exact',list(val.values())[23:45])
    print('joint',list(val.values())[45:])
if __name__=='__main__':run()
