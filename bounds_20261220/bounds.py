"""Exact integer certificates for the new bounds. Standard Python 3.11 or later."""
import sys
from pathlib import Path
BASE=Path(__file__).resolve().parent
PROJECT=BASE/'source'
TRANSFER=PROJECT/'batch_20261215/transfer'
sys.path.insert(0,str(TRANSFER))
from plane16 import plus, extra, ends, starts, acc, x, edges, grades, cap, objectives, objective, solve, verify
import csv,json,subprocess,math
if not __debug__:raise RuntimeError("Run with assertions enabled")

def restrictions():
    R=plus()
    extra(R,'E13',0,['delta'])
    extra(R,'joint tests through 17',-3,(-1,acc('a',15,17)+acc('I',15,17)))
    extra(R,'joint tests through 16',-2,(-1,acc('a',15,16)+acc('I',15,16)))
    for s,h in ((17,4),(18,7)):
        prefix=[x(i,j) for i,j in edges if j<=s]+['z12']
        extra(R,f'prefix at {s}',h,prefix,(-1,['y17']))
        extra(R,f'cost at {s}',h,prefix+acc('i',15,s),(-1,['y17','I12']))
        extra(R,f'protected at {s}',h+1,prefix+acc('i',15,s),(-1,['y17']))
    for h,cost in [(3,['I12']),(4,[])]:
        extra(R,f'test at 18 cap {h}',h,ends(18)+['i18']+acc('v',15,17),(-1,cost))
    extra(R,'motion to 18',3,ends(18),(-1,acc('i',15,17)))
    prefix20=[x(i,j) for i,j in edges if j<=20]
    extra(R,'relative through 20',12,prefix20,(-1,['y17','y19','y20','I13','I14','I17']))
    extra(R,'no shared Moore test cost',0,acc('v',15,17))
    extra(R,'no incoming at 15',0,['i15'])
    extra(R,'single possible incoming at 16',1,['i16'])
    extra(R,'complete split test through 16',-3,(-1,acc('a',15,16)+acc('I',15,16)))
    extra(R,'complete split test through 17',-4,(-1,acc('a',15,17)+acc('I',15,17)))
    extra(R,'complete cutoff through 17',4,[x(i,j) for i,j in edges if j<=17]+['z12']+acc('i',15,17),(-1,['y17']))
    extra(R,'no doubles at 16',0,ends(16))
    extra(R,'no extra at 16',0,['i16'])
    extra(R,'no extra at 17',0,['i17'])
    extra(R,'normalized comparison through 17',1,ends(17))
    extra(R,'normalized comparison through 20',6,ends(17)+ends(18)+ends(20),
          (-1,['y20','z12','I13','I17']+acc('i',15,20)))
    extra(R,'outgoing fourth differential at 24',-1,(-1,['z24']))
    extra(R,'third incoming rank at 26',-1,(-1,['i26']))
    extra(R,'incoming third differential at 29',-1,(-1,['i29']))
    extra(R,'two outgoing third differentials at 33',-1,(-1,['z33']))
    for s in range(12,18):
        extra(R,f'two late sources separate from {s} through 17',-2,acc('I',s,17),(-1,acc('i',s+2)))
    for u in range(26,34):
        tag=f'Y before {u+1}'
        cost,row=R[tag]
        assert cost==0 and row['z24']==-1
        R[tag]=(-1,row)
    extra(R,'second outgoing third differential at 21',-1,(-1,['z21']))
    for u in range(23,34):
        tag=f'Y before {u+1}'
        cost,row=R[tag]
        assert row['z21']==-1
        R[tag]=(cost-1,row)
    return R

def rows():
    G=objectives()
    # The unmodeled high order-two summand adds u to u*(a-1)+w*b.
    for u,w in [(-1,3),(1,1),(1,2),(1,3),(1,0),(0,1),(0,3)]:
        G[f'projection {u} {w}']=objective(u,w)
    return G

def check():
    R=restrictions()
    G=rows()
    path=BASE/'certificates.json'
    generate='--generate' in sys.argv
    if generate:
        C=solve(R,G)
        verify(R,G,C)
        path.write_text(json.dumps(C,indent=1)+'\n')
    C=json.loads(path.read_text())
    U=verify(R,G,C)
    limits={(int(k.split()[1]),int(k.split()[2])):v+int(k.split()[1]) for k,v in U.items() if k.startswith('projection ')}
    print('PASS',len(C),'integer certificates')
    print('Bounds for u*a+w*b by (u,w)',limits)
    with (PROJECT/'outputs/Pi200-plane16-allowed.csv').open() as f:
        rd=csv.reader(f);header=next(rd)
        prev=[tuple(map(int,line))for line in rd]
    assert prev==[(a,b,a+b,a+2*b,a+3*b)for b in range(26) for a in range(3,62) if a+b<=61 and a+2*b<=64 and a+3*b<=87 and 3*b-a<=68]
    def allowed(a,b,*_):return all(u*a+w*b<=v for (u,w),v in limits.items())
    def emit(name,lines):
        path=BASE/(name+'.csv')
        body=''.join(','.join(map(str,line))+'\n' for line in lines)
        if generate:path.write_text(body)
        assert path.read_text()==body
    allowed_rows=[row for row in prev if allowed(*row)]
    removed=[row for row in prev if not allowed(*row)]
    assert len(prev)==948 and len(allowed_rows)+len(removed)==948
    emit('Pi200-allowed',[header]+allowed_rows)
    emit('Pi200-excluded',[header]+removed)
    with (BASE/'Pi200-previous812.csv').open() as f:
        rd=csv.reader(f);assert next(rd)==header
        old=[tuple(map(int,line))for line in rd]
    assert len(old)==812 and old==[r for r in prev if r[2]<=58 and r[3]<=60 and r[4]<=79 and 3*r[1]-r[0]<=58 and r[1]<=22]
    assert all(r in old for r in allowed_rows)
    emit('Pi200-newly-excluded',[header]+[row for row in old if row not in allowed_rows])
    print('Pairs',len(prev),'to',len(allowed_rows))
    print('At b maximum',[row[:2]for row in allowed_rows if row[1]==max(r[1]for r in allowed_rows)])
    jumps=[['minimum_jump','D','J','b_plus_D','b_plus_2D']]
    once,twice=2*U['b'],3*U['b']
    for d in range(3,20):
        capD=U[f'at least {d}']
        once=min(once,U['b']+capD,U[f'b+1D{d}'])
        twice=min(twice,once+capD,U[f'b+2D{d}'])
        jumps.append([d,capD,U[f'exact {d}'],once,twice])
    emit('Pi200-jumps',jumps)
    print('PASS integer pair list, exclusions and jump bounds')
    return U

if __name__=='__main__':check()
