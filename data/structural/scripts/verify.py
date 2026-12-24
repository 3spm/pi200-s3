"""Offline audit. All paths are relative to the checkpoint, no optimizer or external package."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
from zipfile import ZipFile
import csv, hashlib, json, sys

if not __debug__:
    raise RuntimeError('Run with assertions enabled.')
BASE = Path(__file__).resolve().parents[1]
OUTPUTS = BASE.parent / 'outputs'
RELEASE = BASE.parent / 'bounds_20261220'
RESULTS = BASE / 'results'


def artifact(archive, suffix):
    with ZipFile(OUTPUTS / archive) as z:
        names = [n for n in z.namelist() if n.endswith('/' + suffix)]
        assert len(names) == 1, (archive, suffix)
        return z.read(names[0])


def rank(vectors):
    pivots = {}
    for x in vectors:
        while x:
            k = x.bit_length()
            if k not in pivots:
                pivots[k] = x
                break
            x ^= pivots[k]
    return len(pivots)


def pairs_and_chart():
    bts = (OUTPUTS / 'Pi200-allowed.csv').read_bytes()
    returned = 'Pi200-Targets-partial-checks.zip'
    for path in RELEASE.glob('Pi200-*.csv'):
        assert path.read_bytes() == (OUTPUTS / path.name).read_bytes(), path.name
    assert (RELEASE / 'Pi200-allowed.csv').read_bytes() == bts
    assert artifact(returned, 'allowed.csv') == bts
    assert len(json.loads((RELEASE / 'certificates.json').read_bytes())) == 161
    # These are the six projected restrictions, not claims that every pair is realizable.
    rows = [tuple(map(int, r)) for r in list(csv.reader(bts.decode().splitlines()))[1:]]
    expected = [(a,b,a+b,a+2*b,a+3*b) for b in range(23) for a in range(3,58)
                if a+b <= 57 and a+2*b <= 59 and a+3*b <= 78 and 3*b-a <= 57]
    assert rows == expected and len(rows) == len(set(rows)) == 787
    assert [a for a,b,*_ in rows if b == 22] == [9,10,11,12]
    ranges = [(min(z),max(z)) for z in zip(*rows)]
    assert ranges == [(3,57),(0,22),(3,57),(3,59),(3,78)]
    chart = {tuple(k):v for k,v in json.loads(artifact(returned,'chart.json'))}
    # This is a cropped, specialized chart. Do not infer a zero from an absent row.
    x,z = chart[0,201,23],chart[0,200,26]
    assert x['raw'] == [1,2,4,8,16,32] and z['raw'] == [1,2,4,8]
    assert z['in2']==[[],[]] and all(not y for _,y in z['2'])
    assert x['in2']==[[],[]] and all(not y for _,y in x['2'])
    # The raw partial chart still leaves a bit free. Its value is supplied by the
    # separate nine-cell proof, never by specializing the input here without evidence.
    assert dict(x['3'])[1]=={'0':1} and dict(x['3'])[16]=={'0':8}
    assert dict(x['3'])[4]=={'556':4}
    conditional_ranks = {j: rank([1,4,8^(4*j)]) for j in (0,1)}
    assert conditional_ranks == {0:3,1:3}
    assert dict(chart[0,201,26]['3'])[2] == {'0':16}
    assert 16 not in chart[0,200,29]['in2'][1]
    assert rank([16]+chart[0,200,29]['in2'][1])>rank(chart[0,200,29]['in2'][1])
    # Lambda(3) starts with index <=2. A length zero word is empty in stem three.
    max_degree = [3+2*(2**s-1) for s in range(7)]
    assert max_degree[0]==3 and max_degree[-1]==129 and all(n<200 for n in max_degree)
    # Ancillary filtration range calculation for the high split proof.
    bottoms = list(range(16,193,8))
    assert len(bottoms)==23 and all(b+9+(4-1)<=2*b-2 for b in bottoms)
    assert 1+4*len(bottoms)==93
    def q2(s):
        k,t = divmod(s,4)
        return 8*k+(-1,1,2,3)[t]
    L = max(s for s in range(1,201) if q2(s)<=197)
    assert (L,q2(L),q2(L+1))==(99,195,199)
    for k in range(1,26):
        assert q2(4*k)<=8*k<q2(4*k+1)
    for p in (3,5,7,11,13):
        assert all(((2*p-2)*k+2)//(2*p-2)==k for k in range(1,101))
    print('Original, release and partial-return pair tables match. SHA256',hashlib.sha256(bts).hexdigest())
    print('Candidate pairs',len(rows),'ranges for a,b,a+b,a+2b,a+3b',ranges)
    print('Rank check conditional on the nine-cell proof',conditional_ranks)
    print('Empty word degree 3. High split filtration arithmetic 93. Stable range d=197 gives L=99.')
    return rows


def logp(n,p):
    e = 0
    assert n>0
    while n%p==0:
        n//=p
        e+=1
    assert n==1
    return e


def group_check(p,exps):
    """Enumerate actual subgroups via order-p extensions and every elementary step.
    Powers of quotients are computed from cosets in the original group.
    """
    mod = tuple(p**g for g in exps)
    G = tuple(product(*(range(n) for n in mod)))
    z = (0,)*len(mod)
    zero = frozenset((z,))
    def mul(a,x):
        return tuple((a*i)%n for n,i in zip(mod,x))
    def add(x,y):
        return tuple((i+j)%n for i,j,n in zip(x,y,mod))
    e=max(exps)
    powers=[frozenset(mul(p**u,x) for x in G) for u in range(e+2)]
    subgroups={zero}
    pending=[zero]
    while pending:
        H=pending.pop()
        for x in G:
            if x in H or mul(p,x) not in H:
                continue
            K=frozenset(add(h,mul(i,x)) for h in H for i in range(p))
            assert len(K)==p*len(H)
            if K not in subgroups:
                subgroups.add(K)
                pending.append(K)
    @lru_cache(None)
    def lengths(H):
        # log order of p^u(G/H) computed by literal unions of cosets.
        return tuple(logp(len({add(x,h) for x in P for h in H})//len(H),p) for P in powers)
    @lru_cache(None)
    def digits(H):
        L=lengths(H)
        ranks=[a-b for a,b in zip(L,L[1:])]
        return tuple(sum(r>i for r in ranks) for i in range(len(exps)))
    @lru_cache(None)
    def expH(H):
        return next(u for u in range(e+1) if all(mul(p**u,x)==z for x in H))
    assert digits(zero)==tuple(sorted(exps,reverse=True))
    edges=defaultdict(list)
    C={}
    tests=Counter(groups=1,subgroups=len(subgroups))
    for H in subgroups:
        a=digits(H)
        assert all(0<=i-j<=expH(H) for i,j in zip(digits(zero),a))
        for K in subgroups:
            if not H<=K or not all(mul(p,x) in H for x in K):
                continue
            b=digits(K)
            assert all(0<=i-j<=1 for i,j in zip(a,b))
            tests['elementary_steps']+=1
            edges[H].append(K)
            for u in range(e+1):
                # Kernel of p: p^u(G/K) -> p^(u+1)(G/H) by counting elements.
                reps={add(x,k) for x in powers[u] for k in K}
                kernel={x for x in reps if mul(p,x) in H}
                dim=logp(len(kernel)//len(K),p)
                retained=sum(i==j and j>u for i,j in zip(a,b))
                assert dim==retained==lengths(K)[u]-lengths(H)[u+1]
                C[H,K,u]=dim
                # Independently count the kernel for the epimorphism G/H -> G/K.
                # Its drop from v to v+1 is the right hand side of formula (10).
                def diagonal(v):
                    A={add(x,h) for x in powers[v] for h in H}
                    return logp(len(A & K)//len(H),p)
                assert diagonal(u)==lengths(H)[u]-lengths(K)[u]
                assert diagonal(u)-diagonal(u+1)==sum(i>u for i in a)-sum(i>u for i in b)
                tests['thresholds_including_zero']+=1
    # Check the sharpest combinatorial case, replacing each lower or upper
    # differential tail by the retained count it bounds. Repeated steps allowed.
    for H in edges[zero]:
        for K in edges[H]:
            for M in edges[K]:
                chain=(zero,H,K,M)
                tests['three_step_chains']+=1
                for u in range(1,e+1):
                    c=[C[a,b,u] for a,b in zip(chain,chain[1:])]
                    h=expH(M)
                    high=sum(g>u+h for g in exps)
                    assert sum(max(0,high-r) for r in c)<=h*high
                    for k in (1,2,3):
                        for cols in combinations(range(3),k):
                            assert c[2]<=sum(g>u+k for g in exps)+sum(c[j] for j in cols)
    return tests


def finite_group_audit():
    totals=Counter()
    for p,bound in ((2,5),(3,4)):
        for t in range(1,4):
            for exps in combinations_with_replacement(range(1,bound+1),t):
                if sum(exps)<=bound:
                    totals.update(group_check(p,exps))
    print('Finite abelian group cross-checks',dict(totals))
    return totals


def formal_towers(rows):
    """Construct abstract towers only. No realization as Adams towers is asserted."""
    by_length={}
    cert=[]
    for a,b,g,L,_ in rows:
        n=(L-3)//2
        t=L-3-n
        assert 0<=b<=n<=t
        # A tuple (s,) is C2 born at s. (s,t) is C4 with half at s and double at t.
        cycles=[(12,),(13,),(93,)]+[(15,19)]*b+[(15,)]*(n-b)+[(19,)]*(t-b)
        assert len(cycles)==g and sum(len(v)==1 for v in cycles)==a
        assert all(len(v)==1 or v[1]>=v[0]+2 for v in cycles)
        graded=Counter(y for c in cycles for y in c)
        assert sum(graded.values())==L
        signature=tuple(sorted(graded.items()))
        assert by_length.setdefault(L,signature)==signature
        # K by intersection in a sum of interval modules. Each interval starts
        # just after its source and ends at its target inclusive.
        bars=[(24,26)]*3+[(27,29)]
        def K(s,u):
            return sum(lo==s+1 and hi>=s+1+u for lo,hi in bars)
        d={(s,r):K(s,r-1)-K(s,r) for s in range(30) for r in range(1,5)
           if K(s,r-1)!=K(s,r)}
        assert d=={(23,3):3,(26,3):1} and K(0,1)==0
        # eta_j = 2^j on the included filtration, zero on the intervals.
        # Exponents of G/N_j = 2^j G at stages 0,1,2 and then forever zero.
        q0=[len(x) for x in cycles]
        q1=[max(x-1,0) for x in q0]
        q2=[0]*g
        assert q1.count(1)==b and max(q1)<=1
        assert all(sum(x==y and x>1 for x,y in zip(prev,nxt))==0
                   for prev,nxt in [(q0,q1),(q1,q2),(q2,q2)])
        # All positive-threshold retained counts vanish. For the full estimate
        # ell=93 every input stage j+ell+u is already zero for u>=1.
        assert max(graded)==93 and max(y for x,y in bars)<94
        assert graded[93]==1 and all(93 not in c for c in cycles if len(c)>1)
        assert not K(23,3) and K(23,2)==3
        cert.append((a,b,g,L,n,t,n-b,t-b,93))
    text='a,b,a_plus_b,a_plus_2b,grade15,grade19,singles15,singles19,delay\n'
    text+=''.join(','.join(map(str,row))+'\n' for row in cert)
    print('Algebraic examples',len(cert),'distinct lengths',len(by_length),'comparison-only exclusions',len(rows)-len(cert))
    return text


def sensitivity(rows):
    out=['quantity,threshold,remaining,removed']
    stats={}
    for j,name in enumerate(('a','b','a+b','a+2b','a+3b')):
        for t in range(max(z[j] for z in rows)+2):
            n=sum(z[j]>=t for z in rows)
            out.append(f'{name},{t},{n},{len(rows)-n}')
            stats[name,t]=len(rows)-n
    for name,t in [('b',1),('b',2),('b',3),('a',7),('a+b',17),('a+2b',22),('a+b',6)]:
        print('Hypothetical',name,'>=',t,'would remove',stats[name,t])
    assert [stats['b',t] for t in (1,2,3)]==[55,109,162]
    return '\n'.join(out)+'\n'


def save_or_verify(name,content):
    bts=content.encode('utf-8')
    path=RESULTS/name
    if sys.argv[1:]==['--write']:
        path.write_bytes(bts)
    assert path.read_bytes()==bts, name


if __name__=='__main__':
    assert sys.argv[1:] in ([],['--write'])
    rows=pairs_and_chart()
    totals=finite_group_audit()
    save_or_verify('finite-checks.json',json.dumps(dict(totals),indent=2,sort_keys=True)+'\n')
    save_or_verify('formal-examples.csv',formal_towers(rows))
    save_or_verify('sensitivity.csv',sensitivity(rows))
    print('PASS. The calculations concern the stated algebra and inherited inequalities only.')
