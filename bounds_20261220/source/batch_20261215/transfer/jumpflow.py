"""Bounds on long jumps versus projected Moore ranks.
The integer certificates need only Python. Use --generate for the search.
"""
from jumps import *
early={15:1,17:1,19:2,26:1}
third_excluded={22,32,34,37}
later={21:1,22:1,23:2,24:1,25:1,27:2,29:1,30:1,31:1,33:1,35:1,36:1}
def build():
    R=model()
    def upper(label,d,tt,cost,sources):
        terms=[x(i,j)for i,j in edges if j in tt and j-i>=d]
        a={k:1 for k in terms}
        for s in sources:a[V('z',s)]=-1
        for t in tt:a[f'e{d}.{t}']=-1
        R[label]=(cost,a)
    for t in grades:
        if not cap[t] or t<16:continue
        upper(f'page two {t}',3,[t],early.get(t,0),[])
        if t in (17,19,26):
            upper(f'late cycle {t}',3,[t],int(t==19),[t-2])
    # All intervals of targets for r=3. The source intervals are [t-3,t-2].
    T=[t for t in grades if cap[t] and t>=17 and t not in third_excluded]
    for t in third_excluded:upper(f'page three zero {t}',4,[t],0,[])
    for i,t in enumerate(T):
        for j in range(i,len(T)):
            tt=T[i:j+1]
            sources=sorted({q for r in tt for q in (r-3,r-2)})
            c=sum(later.get(s,0)for s in sources)+int(19 in tt)
            upper(f'window {t} to {tt[-1]}',4,tt,c,sources)
    # At these targets the entire immediate quotient has a short explicit bound.
    middle={r['t']:r['cap'] for r in json.loads((here/'jumpcones.json').read_text())['rows']}
    assert middle=={17:3,19:3,20:1,21:2,25:0,29:1,30:0}
    middle.update({16:2,18:3})
    for f,c in {**middle,**dict.fromkeys(third_excluded,0)}.items():
        R[f'pinch through third {f}']=c,{**{k:1 for k in ends(f)},f'e4.{f}':-1}
    return R
def targets():
    ans={}
    for d in (3,4):
        for w,k,r in [(1,1,1),(1,1,0),(2,1,0),(3,1,0),(4,1,0),(5,1,0),(8,1,0)]:
            z={x(i,j):w for i,j in edges if j-i>=d}
            for t in grades:
                if cap[t]and t>=16:z[f'e{d}.{t}']=-k
            if r:
                for s in grades:z[V('z',s)]=-r
            ans[f'{d},{w},{k},{r}']=z
    return ans
def run():
    R=build();G=targets()
    path=here/'jump-flow-dual.json'
    if '--generate'in sys.argv:
        C=solve(R,G)
        verify(R,G,C)
        path.write_text(json.dumps(C,indent=1)+'\n')
    C=json.loads(path.read_text())
    val=verify(R,G,C)
    print('PASS',len(C),'projected-rank bounds')
    print(val)
    ans={}
    for d in (3,4):
        assert val[f'{d},1,1,1']<=({3:2,4:9}[d])
        ans[d]=[]
        for E in range(26):
            bounds=[25]+[(b+E)//int(k.split(',')[1])for k,b in val.items()if k.startswith(str(d)+',')and k.endswith(',0')]
            ans[d].append(min(bounds))
        print('D',d,ans[d])
    f=out/'Pi200-jump-sensitivity.csv'
    txt='projected_rank_limit,rank_at_least_3_if_E3_limited,rank_at_least_4_if_E4_limited\n'+''.join(f'{u},{ans[3][u]},{ans[4][u]}\n'for u in range(26))
    if '--generate'in sys.argv:f.write_text(txt)
    assert f.read_text()==txt
if __name__=='__main__':run()
