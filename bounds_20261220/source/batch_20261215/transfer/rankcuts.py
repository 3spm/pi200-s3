"""Projected rank bounds on actual doubles, with exact integer dual proofs."""
from longer import *
from jumpflow import build
def extra(R,name,c,*parts):
 A=defaultdict(int)
 for p in parts:
    f,ks=p if isinstance(p,tuple)else (1,p)
    for k in ks:A[k]+=f
 R[name]=c,{k:d for k,d in A.items()if d}

import csv
def early(t):return f'e4.{t}'
T=[s for s in grades if cap[s] and s>=16]
def program():
    R=build()
    R.update(core())
    for t in T:
        extra(R,f'actual {t}',0,[early(t)],(-1,ends(t)))
        if t in (17,19,21,22,23,26,33):extra(R,f'short share {t}',0,[early(t)],(-1,[x(i,j)for i,j in edges if j==t and i<=t-4]))
    for t,h in [(17,2),(19,2),(21,1),(26,1),(29,0),(33,0)]:
        extra(R,f'partial {t} image',h,ends(t),(-1,[early(t)]))
    extra(R,'short collection at 26',0,ends(26),(-1,[early(26),x(24,26),'z24']))
    extra(R,'partial 24 and 26',2,ends(24)+ends(26),(-1,[early(26)]))
    extra(R,'through 19 and 20',2,[x(17,19),x(17,20)])
    extra(R,'start26 partial',1,[x(26,29),x(26,30)])
    extra(R,'late collection at 26',0,ends(26),(-1,['e5.26',x(24,26),'z24']))
    extra(R,'late 26',1,ends(26),(-1,['e5.26']))
    extra(R,'late 30',0,ends(30),(-1,['e5.30']))
    extra(R,'surplus at 17',1,ends(17),(-1,[early(17),'q17a']))
    extra(R,'two tests at 17',0,ends(17),(-1,[early(17),'q17a','y17']))
    extra(R,'obstruction 14',0,['q17a'],(-1,['z14']))
    for key in ['early Y']+['Y before '+str(j)for j in range(19,35)]:
        R[key][1]['q17a']=1
    for j in T:extra(R,f'late subset {j}',0,[f'e5.{j}'],(-1,[early(j)]))
    extra(R,'third at 20',0,ends(20),(-1,[early(20),'y20']))
    extra(R,'fifth18',3,ends(18),(-1,['e5.18']))
    extra(R,'fourth at 20',2,ends(20),(-1,['e5.20','y20']))
    extra(R,'new at 20',1,[early(20)],(-1,['e5.20','I16','i19']))
    extra(R,'new pair at 20',3,[early(20)]+ends(19),(-1,['e5.20','I16',early(19)]))
    extra(R,'tight projection 19',0,[x(17,20)],(-1,['y20','i19']))
    extra(R,'late 33',0,ends(33),(-1,['e5.33','i32']))
    extra(R,'block at 18',1,[x(18,21),x(18,22)])
    extra(R,'share 21 and 22',1,ends(21)+ends(22),(-1,[early(21),'e5.22']))
    return R
def objective(a,b):
    return {**{x(i,j):b for i,j in edges if b},**{k:a for k in acc('a') if a}}
S=[16,17,18,19,20,21,22,25,26,29,30,32,33,34,37]
cost={(f'e5.{t}' if t in (18,22,26,30) else early(t)):-1 for t in S}
weights=[(0,w) for w in range(1,7)]+[(1,3),(-1,3),(1,4),(1,5),(-1,4)]
def objectives():
    G=targets()
    for a,b in [(0,1),(1,3),(1,4),(-1,3),(0,2),(0,3),(0,4),(0,5),(0,6)]:
        G[f'early {a},{b}']={**objective(a,b),**{early(t):-1 for t in T}}
    for d in range(3,12):
        G[f'early D{d}']={**G[f'at least {d}'],**{early(t):-1 for t in T}}
    for d in [0,3,4,5,6,7,8]:
        G[f'no fifth {d}']={**(G['b'] if not d else G[f'at least {d}']),**{f'e5.{t}':-1 for t in T}}
    for d in [0,3,4,5,6,7,8]:
        G[f'mix {d}']={**(G['b'] if not d else G[f'at least {d}']),**cost}
    for a,b in weights:
        G[f'mixed {a},{b}']={**objective(a,b),**cost}
    G['late pair']={**{x:1 for s in (32,33)for x in ends(s)},'e5.33':-1}
    tight={k:v for k,v in cost.items() if k not in ('e4.32','e4.33')}
    G['fourteen targets']={**G['b'],**tight,'e5.33':-1}
    G['H eight targets']={**objective(1,3),**{k:-1 for k in cost if int(k.split('.')[1]) in (19,20,25,29,30,32,34,37)}}
    for w,ss in ((3,(19,20,25,29,30,34,37)),(1,(20,34,37)),(2,(20,25,26,29,30,32,33,34,37)),(1,(19,20,21,22,25,26,29,30,34,37))):
        G[f'{w}b on {len(ss)}']={**objective(0,w),**{k:-1 for k in cost if int(k.split('.')[1]) in ss}}
    return G

def table(U):
    with (out/'Pi200-longer-allowed.csv').open() as f:
        prev=[tuple(map(int,row))for row in list(csv.reader(f))[1:]]
    assert len(prev)==951
    data=['rank_cap,b_max,a_plus_3b_max,3b_minus_a_max,pairs_remaining,D3,D4,D5,D6,D7,D8']
    for r in range(26):
        pairs=[(a,b)for a,b,*_ in prev if all(u*(a-1)+w*b<=U[f'mixed {u},{w}']+r for u,w in weights)]
        B=max(b for a,b in pairs)
        row=[r,B,max(a+3*b for a,b in pairs),max(3*b-a for a,b in pairs),len(pairs)]
        row+=[min(B,U[f'at least {d}'],U[f'mix {d}']+r)for d in range(3,9)]
        data.append(','.join(map(str,row)))
    return '\n'.join(data)+'\n'
def main():
    R=program();G=objectives()
    path=here/'rankcuts.json'
    if '--generate'in sys.argv:
        C=solve(R,G)
        U=verify(R,G,C)
        path.write_text(json.dumps(C,indent=1)+'\n')
    C=json.loads(path.read_text())
    U=verify(R,G,C)
    old=verify(core(),targets(),json.loads((here/'longer.json').read_text()))
    for k,v in U.items():
        if k not in old or old[k]!=v:print(k,old.get(k),v)
    f=out/'Pi200-rankcuts.csv'
    if '--generate' in sys.argv:f.write_text(table(U))
    assert f.read_text()==table(U)
    assert U['b']==25 and U['H']+1==87 and U['3b-a']-1==70
    assert U['b+1D5']+U['at least 5']==70
    assert (U['exact 3'],U['3 through 4'],U['mix 0'],U['mix 8'])==(18,24,16,4)
    assert U['late pair']==1 and U['fourteen targets']==17
    assert U['3b on 7']==70 and U['H eight targets']==76
    f=out/'Pi200-rankcuts-global.csv'
    rows=['minimum_jump,D,J,b_plus_D,b_plus_2D']
    for d in range(3,20):
        capD=U[f'at least {d}']
        once=min(U['b']+capD,U[f'b+1D{d}'])
        twice=min(once+capD,U[f'b+2D{d}'])
        rows.append(','.join(map(str,[d,capD,U[f'exact {d}'],once,twice])))
    result='\n'.join(rows)+'\n'
    if '--generate' in sys.argv:f.write_text(result)
    assert f.read_text()==result
    print('PASS',len(C),'integer certificates and both rank tables')
    return R,G,C,U
if __name__=='__main__':main()
