"""Project the proved global rank inequalities to a,b with and without a late-rank budget."""
from jumpflow import *
import csv
def objective(w,u,e=0):
    # The extra line in the tail is added back after exact projection.
    a={k:u for k in acc('a')}
    a.update({x(i,j):w for i,j in edges})
    if e:a.update({f'e4.{t}':-e for t in grades if cap[t] and t>=16})
    return {k:c for k,c in a.items()if c}
def run():
    R=build()
    pairs=[(1,0),(1,1),(2,1),(3,1),(3,-1),(0,-1)]
    obj={(w,u,0):objective(w,u) for w,u in pairs}
    for w in range(1,9):
        for u in [-1,0,1,2,3]:
            if 2*u>=w:continue
            obj[w,u,1]=objective(w,u,1)
    G={f'{w},{u},{e}':z for (w,u,e),z in obj.items()}
    for d in range(3,15):
        G[f'b + D{d}']={x(i,j):1+int(j-i>=d) for i,j in edges}
        G[f'b - D{d}']={x(i,j):1-int(j-i>=d) for i,j in edges}
        G[f'D{d} - E4']={**goals()[f'at least {d}'],**{f'e4.{t}':-1 for t in grades if cap[t]and t>=16}}
    path=here/'jump-region-dual.json'
    gen='--generate'in sys.argv
    if gen:
        C=solve(R,G)
        verify(R,G,C)
        path.write_text(json.dumps(C,indent=1)+'\n')
    val=verify(R,G,json.loads(path.read_text()))
    # Reuse the exact dual weights with fewer projected rows.
    six={20,25,30,32,34,37}
    tighter={'3,1,1':six,'3,0,1':six|{18},'4,0,1':six|{16,18}}
    goals_small={k:{c:v for c,v in G[k].items()if not c.startswith('e4.') or int(c[3:])in support}for k,support in tighter.items()}
    weights=json.loads(path.read_text())
    strong=verify(R,goals_small,{k:weights[k]for k in tighter})
    assert strong=={'3,1,1':79,'3,0,1':72,'4,0,1':97}
    print('PASS restricted late-rank tests in 6, 7 and 8 rows')
    rhs={(w,u,e):val[f'{w},{u},{e}']+u for w,u,e in obj}
    assert [rhs[w,u,0]for w,u in pairs]==[26,61,64,87,70,-3]
    assert rhs[1,0,1]==22 and rhs[3,1,1]==80 and rhs[3,-1,1]==67
    def write(f,s):
        if gen:f.write_text(s)
        assert f.read_text()==s
    def read(f):return {(int(x['a']),int(x['b']))for x in csv.DictReader((out/f).open())}
    def table(T):
        return 'a,b,a+b,a+2b,a+3b\n'+''.join(f'{a},{b},{a+b},{a+2*b},{a+3*b}\n'for b,a in sorted((b,a)for a,b in T))
    first=read('Pi200-transfer-allowed.csv')
    prev=read('Pi200-b-allowed.csv')
    now={(a,b)for a in range(65)for b in range(33)if all(w*b+u*a<=c for (w,u,e),c in rhs.items()if not e)}
    assert len(now)==953 and now=={(a,b) for a,b in prev if 3*b-a<=70}
    assert len(first)==960 and first>=prev and prev-now=={(4,25),(7,26)}
    write(out/'Pi200-jump-allowed.csv',table(now))
    write(out/'Pi200-jump-excluded.csv',table(first-now))
    line='upper_limit_E4,upper_b,upper_a_plus_3b,pairs,upper_D3,upper_D4,upper_D5,upper_D8\n'
    def dr(d,r):return min(val[f'D{d} - E4']+r,U[f'at least {d}'])
    U=verify(model(),goals(),json.loads((here/'jump-dual.json').read_text()))
    for r in range(27):
        T={(a,b)for a,b in now if all(w*b+u*a<=c+r*e for (w,u,e),c in rhs.items())}
        bmax=max(b for a,b in T)
        h=max(a+3*b for a,b in T)
        row=[r,bmax,h,len(T)]+[dr(d,r)for d in [3,4,5,8]]
        line+=','.join(map(str,row))+'\n'
    assert T==now
    write(out/'Pi200-jump-projection.csv',line)
    print('PASS',len(val),'integer combinations. Remaining',len(now),'from',len(first),'latest loss',sorted(prev-now))
    print('Weighted ranks',[(k,v)for k,v in rhs.items()if k[1]==0])
    print('Joint and short',list(val.values())[-36:])
    print(line.splitlines()[:9])
if __name__=='__main__':run()
