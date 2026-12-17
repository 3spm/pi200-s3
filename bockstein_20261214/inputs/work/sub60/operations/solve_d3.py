#!/usr/bin/env python3
"""Necessary simultaneous d3 constraints; all parameters remain free.

Domains are universal d2 cycles. Targets are linear representatives.
Products commute modulo conservative upper envelopes for d2 boundaries.
No R-naturality or uncomputed zero differential is assumed.
"""
from pathlib import Path
from collections import defaultdict,Counter
from functools import cache
import hashlib,json,sys,time
HERE=Path(__file__).resolve().parent;WORK=HERE.parents[1]
sys.path[:0]=[str(HERE),str(WORK/'bound_improvement/ledger')]
from common import RightProduct,aff,comb
from query_hidden import load,dimensions,matrix
from ranks import variables
def bits(x):
    while x:
        b=x&-x;x^=b;yield b.bit_length()-1
def xor(xs):
    z=0
    for x in xs:z^=x
    return z
def basis(C):
    piv={}
    for z in C:
        while z:
            k=z.bit_length()-1
            if k in piv:z^=piv[k]
            else:piv[k]=z;break
    return list(piv.values())
def kernel(C):return aff(C,0)[1]
def rank(C):return len(basis(C))
def span(C):
    out=[0]
    for x in basis(C):out +=[y^x for y in out]
    return out
def orth(C,d):
    C=basis(C)
    return kernel([sum(((v>>i)&1)<<j for j,v in enumerate(C)) for i in range(d)])
def proj(C,v):return sum(((h&v).bit_count()%2)<<j for j,h in enumerate(C))
def intersect(A,B,d):
    O=orth(B,d)
    return basis(comb(A,x) for x in kernel([proj(O,a) for a in A]))
def components(col):
    ans=defaultdict(int)
    for j,a in enumerate(col):
        for k in bits(a):ans[k]^=1<<j
    return dict(ans)
def consistent(rows):
    piv={}
    for z in rows:
        while z:
            k=z.bit_length()-1
            if not k:return False
            if k in piv:z^=piv[k]
            else:piv[k]=z;break
    return True
class Linear:
    def __init__(self):self.names={};self.piv={};self.count=Counter()
    def var(self,key):return 1<<self.names.setdefault(key,len(self.names)+1)
    def add(self,z,context):
        self.count[context[0]]+=1
        while z:
            k=z.bit_length()-1
            if not k:raise AssertionError(('INCONSISTENT',context))
            if k in self.piv:z^=self.piv[k]
            else:self.piv[k]=z;return True
        return False
    def reduce(self,z):
        ans=0
        while z:
            k=z.bit_length()-1
            if k in self.piv:z^=self.piv[k]
            else:ans^=1<<k;z^=1<<k
        return ans
    def collapse(self):
        for k in sorted(self.piv):self.piv[k]=self.reduce(self.piv[k]^(1<<k))^(1<<k)
class Model:
    def __init__(self):
        self.start=time.monotonic()
        self.paths=[WORK/'secondary'/f'q{s}.json' for s in range(19,49)]
        self.paths +=[WORK/'prime2'/f'w{s}.json' for s in (22,25,27,30,35)]
        self.paths +=[HERE/'u_low27_hidden28.json',WORK/'bound_improvement/closure/u_hidden35.json']
        self.E=load(self.paths);self.D=dimensions(WORK/'prime2/w27.res')
        high=dimensions(WORK/'prime2/wid35.res')
        assert all(self.D[k]==v for k,v in high.items() if k in self.D)
        self.D.update(high)
        self.moore_paths=[WORK/'sub60/products/moore128.json',WORK/'bound_improvement/closure/m_hidden37.json',WORK/'sub60/orientation/moore_low28.json']
        ME=load(self.moore_paths);MD=dimensions(WORK/'lower/m200.res')
        MC=matrix(ME,MD,197,29,0)
        assert all(v in(0,1) for col in MC for v in col)
        self.moore_boundary_columns=[sum(v<<j for j,v in enumerate(col)) for col in MC]
        assert self.moore_boundary_columns==[4,64,4,40,0]
        self.close_d2_square()
        self.PL=RightProduct(WORK/'prime2/w27.res');self.PH=RightProduct(WORK/'prime2/wid35.res')
        self.L=Linear();self.K={};self.V={}
        for n in range(157,205):
            for s in range(10,33):
                if any(k not in self.D for k in [(n,s),(n-1,s+2),(n-1,s+3)]):continue
                K=self.cycles(n,s)
                if not K:continue
                self.K[n,s]=K
                self.V[n,s]=[[self.L.var((n,s,i,j)) for j in range(self.D[n-1,s+3])] for i in range(len(K))]
        print('model',len(self.K),'nodes',len(self.L.names),'coefficients','seconds',round(time.monotonic()-self.start,1),flush=True)
        self.product_path=HERE/'d3_products.json'
        self.product_cache=json.loads(self.product_path.read_text()) if self.product_path.exists() else {}
    def close_d2_square(self):
        original=self.E;A=Linear();stats=[]
        def mul(a,b):
            out=set()
            for i in bits(a):
                for j in bits(b):
                    m=tuple(sorted({k for k in(i,j) if k}))
                    out.symmetric_difference_update((m,))
            return out
        for iteration in range(5):
            old=len(A.piv);quad={};nonzero=0
            @cache
            def cells(n,s):
                return [[A.reduce(v) for v in col] for col in matrix(original,self.D,n,s,0)]
            for n in range(158,205):
                for s in range(10,32):
                    if any(k not in self.D for k in((n,s),(n-1,s+2),(n-2,s+4))):continue
                    P,Q=cells(n,s),cells(n-1,s+2)
                    for i,col in enumerate(P):
                        for j in range(self.D[n-2,s+4]):
                            poly=set()
                            for k,v in enumerate(col):poly ^=mul(v,Q[k][j])
                            if poly:nonzero+=1
                            while poly:
                                top=max(poly,key=lambda m:(len(m),m))
                                if len(top)<=1:
                                    z=xor(1<<(m[0] if m else 0) for m in poly)
                                    A.add(z,('D2_square',n,s,i,j));break
                                if top in quad:poly ^=quad[top]
                                else:quad[top]=poly;break
            # The boundary rank is at least three, and comparison to the
            # exact Moore B2 puts its image in a three-dimensional space.
            # Feed the resulting exact boundary plane back into D2.
            C=[[A.reduce(v) for v in col] for col in matrix(original,self.D,201,30,0)]
            upper=basis(v for col in C for v in components(col).values())
            assert self.rank_bounds(C)['lower']==3
            N=[96,5,0,4,24,138,8,160,32];O=orth(self.moore_boundary_columns,8)
            tight=basis(comb(upper,x) for x in kernel([proj(O,comb(N,u)) for u in upper]))
            assert rank(tight)==3
            for i,col in enumerate(C):
                for h in orth(tight,9):A.add(xor(col[j] for j in bits(h)),('D2_Moore_boundary',i,h))
            stats.append({'iteration':iteration,'nonzero_polynomials':nonzero,'quadratic_rank':len(quad),'new_linear':len(A.piv)-old})
            if len(A.piv)==old:break
        def entry(x,y):return A.reduce(original(x,y))
        entry.stats=original.stats;self.E=entry;self.d2_square_stats=stats
        C=matrix(entry,self.D,201,30,0)
        self.d2_20130_fixed=all(v in(0,1) for col in C for v in col)
        self.d2_20130=[sum(v<<j for j,v in enumerate(col)) for col in C] if self.d2_20130_fixed else C
        print('D2 square closure',stats,flush=True)
        print('D2_U20130 fixed',self.d2_20130_fixed,'columns',self.d2_20130,flush=True)
    @cache
    def d2(self,n,s):return matrix(self.E,self.D,n,s,0)
    @cache
    def cycles(self,n,s):
        C=self.d2(n,s);stride=max((v.bit_length() for c in C for v in c),default=1)
        return kernel([sum(v<<(j*stride) for j,v in enumerate(c)) for c in C])
    @cache
    def bounds(self,n,s):
        d=self.D[n,s]
        if (n+1,s-2) not in self.D:return [],[1<<i for i in range(d)]
        C=self.d2(n+1,s-2);cc=[components(c) for c in C]
        const=[c.get(0,0) for c in cc];upper=basis(v for c in cc for v in c.values())
        ix={k:j for j,k in enumerate(sorted({k for c in cc for k in c if k}))}
        packed=[xor(v<<(ix[k]*d) for k,v in c.items() if k) for c in cc]
        lower=basis(comb(const,x) for x in kernel(packed))
        if (n,s)==(200,32):
            # D2-square leaves a four-plane of possible boundaries, but
            # naturality with the fixed Moore comparison cuts it to a
            # three-plane. The exact affine D2 rank is already three.
            assert self.rank_bounds(C)['lower']==self.rank_bounds(C)['upper']==3
            N=[96,5,0,4,24,138,8,160,32];O=orth([4,64,40],8)
            tightened=basis(comb(upper,x) for x in kernel([proj(O,comb(N,u)) for u in upper]))
            assert rank(tightened)==3
            assert all(aff(tightened,v)[0] is not None for v in lower)
            return tightened,tightened
        return lower,upper
    @cache
    def necessary_cycles(self,n,s):
        d=self.D[n,s]
        if (n-1,s+2) not in self.D:return [1<<i for i in range(d)]
        cc=[components(c) for c in self.d2(n,s)]
        tests=orth(basis(v for c in cc for k,v in c.items() if k),self.D[n-1,s+2])
        return kernel([proj(tests,c.get(0,0)) for c in cc])
    def row(self,n,s,x):
        if not x:return [0]*self.D[n-1,s+3]
        c=aff(self.K[n,s],x)[0]
        assert c is not None,('not a universal cycle',n,s,x)
        return [xor(self.V[n,s][i][j] for i in bits(c)) for j in range(self.D[n-1,s+3])]
    def member(self,R,origin,directions,context):
        for h in orth(directions,len(R)):
            self.L.add(xor(R[j] for j in bits(h))^((h&origin).bit_count()%2),context)
    def structural(self):
        for (n,s),K in self.K.items():
            for x in K:self.member(self.row(n,s,x),0,self.necessary_cycles(n-1,s+3),('target_cycle',n,s,x))
            for x in intersect(self.bounds(n,s)[0],K,self.D[n,s]):
                for z in self.row(n,s,x):self.L.add(z,('source_boundary',n,s,x))
        # E4(U;200,28)=0 is an established baseline theorem. All its E3
        # classes are incoming d3 boundaries, so its outgoing d3 is zero.
        for x in self.K.get((200,28),[]):
            for z in self.row(200,28,x):self.L.add(z,('E4zero_20028',x))
    def seeds(self):
        self.seed_paths=sorted((WORK/'sub60/orientation').glob('*d3_constraints*.json'))
        total=used=0
        for path in self.seed_paths:
            for item in json.loads(path.read_text())['rows']:
                n,s=item['source']
                for case in item['cases']:
                    total+=1;x=case['source_mask']
                    if (n,s) not in self.K:continue
                    assert aff(self.K[n,s],x)[0] is not None
                    self.member(self.row(n,s,x),case['target_affine_origin'],case['target_affine_directions']+self.bounds(n-1,s+3)[1],('seed',path.name,n,s,x));used+=1
        self.member(self.row(200,25,2),1,self.bounds(199,28)[1],('out25',))
        # Old interval-theorem credits, in the fresh comparison coordinates.
        for n,s,x,h,value,label in [
            (201,25,8,8,1,'I28'),
            (201,27,4,8,0,'p31'),(201,27,4,16,0,'p31'),(201,27,4,32,1,'p31'),
            (201,27,8,8,0,'m30'),(201,27,8,16,1,'m30'),(201,27,8,32,0,'m30')]:
            assert all((h&b).bit_count()%2==0 for b in self.bounds(n-1,s+3)[1])
            R=self.row(n,s,x)
            self.L.add(xor(R[j] for j in bits(h))^value,('baseline',label,n,s,x,h))
        self.member(self.row(200,29,2),1,self.bounds(199,32)[1],('baseline','Q2_29'))
        self.member(self.row(200,30,2),2,self.bounds(199,33)[1],('baseline','Q2_30'))
        for z in self.row(201,29,8):self.L.add(z,('baseline','m33_doubled_d3_zero'))
        self.nu_paths=[WORK/'bound_improvement/ledger/local_nu_baseline18.txt',HERE/'nu_low27_width18.txt']
        V=variables(self.nu_paths)
        N=[96,5,0,4,24,138,8,160,32]
        assert [[V[200,32][j,i] for j in range(8)] for i in range(9)]==[[(x>>j)&1 for j in range(8)] for x in N]
        assert [V[201,29][j,1] for j in range(5)]==[0,0,0,0,1]
        R=self.row(201,29,2)
        NR=[xor(R[i] for i,col in enumerate(N) if col>>j&1) for j in range(8)]
        self.member(NR,8,[4,64,40],('baseline','m30_at32'))
        print('seeds',used,'/',total,'rank',len(self.L.piv),flush=True)
    @cache
    def product(self,n,s,w,r):
        if s+r<=27:
            if n<156 or not(10<=s<=s+r<=27):return None
            P=self.PL
        else:
            if n<160 or not(13<=s<=s+r<=35):return None
            P=self.PH
        if n+w>204 or (n+w,s+r) not in self.D:return None
        key=','.join(map(str,(n,s,w,r)))
        if key not in self.product_cache:
            self.product_cache[key]=[P.multiply(n,s,1<<j,w,r,0) for j in range(self.D[n,s])]
        C=self.product_cache[key]
        assert len(C)==self.D[n,s] and all(x<(1<<self.D[n+w,s+r]) for x in C)
        return C
    def factors(self):
        cp=WORK/'continuation/products/chart/S0.js'
        self.chart=json.loads(cp.read_text().split('=',1)[1].strip().rstrip(';'));self.factor_chart_path=cp
        rows=defaultdict(list)
        for i,b in enumerate(self.chart['bullets']):rows[round(b['x']),round(b['y'])].append(i)
        ans=[]
        for w in range(28):
            for r in range(1,10):
                ids=rows[w,r]
                if len(ids)!=1:continue
                assert len(self.PL.S.rows[w,r])==1,(w,r,ids)
                if (not rows[w-1,r+2] and not rows[w-1,r+3]) or self.chart['bullets'][ids[0]]['l']<=9996:ans.append((w,r))
        assert (20,4) in ans
        return ans
    def naturality(self):
        factors=self.factors();self.used_factors=factors
        print('factors',factors,flush=True)
        count=inputs=restricted=0
        for (n,s),K in sorted(self.K.items()):
            for w,r in factors:
                dest=(n+w,s+r)
                if dest not in self.K:continue
                A=self.product(n,s,w,r);B=self.product(n-1,s+3,w,r)
                if A is None or B is None:continue
                images=[comb(A,x) for x in K];OD=orth(self.K[dest],self.D[dest])
                sub=kernel([proj(OD,x) for x in images]);restricted += len(sub)!=len(K)
                # Include both possible boundary ambiguities. We never
                # infer a raw zero from quotient naturality.
                ambiguity=basis(self.bounds(n+w-1,s+r+3)[1]+[comb(B,x) for x in self.bounds(n-1,s+3)[1]])
                for c in sub:
                    x=comb(K,c);y=comb(images,c);left=self.row(*dest,y);source=self.row(n,s,x)
                    right=[xor(source[i] for i,col in enumerate(B) if col>>j&1) for j in range(self.D[n+w-1,s+r+3])]
                    self.member([a^b for a,b in zip(left,right)],0,ambiguity,('product',n,s,w,r,x));inputs+=1
                count+=1
                if count%500==0:
                    print('naturality',count,'edges',inputs,'inputs','rank',len(self.L.piv),'seconds',round(time.monotonic()-self.start,1),flush=True)
                    self.save_products()
        self.save_products();self.naturality_stats=dict(edges=count,inputs=inputs,restricted_domain_edges=restricted)
    def save_products(self):self.product_path.write_text(json.dumps(self.product_cache,sort_keys=True)+'\n')
    def quotient_matrix(self,n,s):
        Q=orth(self.bounds(n-1,s+3)[1],self.D[n-1,s+3]);C=[]
        for x in self.K[n,s]:
            R=self.row(n,s,x)
            C.append([self.L.reduce(xor(R[j] for j in bits(h))) for h in Q])
        return C,Q
    @staticmethod
    def rank_bounds(C):
        if not C:return dict(lower=0,upper=0,free=0)
        d=len(C[0]);m=len(C);const=[sum((v&1)<<j for j,v in enumerate(col)) for col in C]
        changes=defaultdict(int)
        for i,col in enumerate(C):
            for j,v in enumerate(col):
                for k in bits(v&~1):changes[k]^=1<<(i*d+j)
        L=basis(changes.values());c=sum(v<<(i*d) for i,v in enumerate(const))
        all_image=basis(x for v in L for x in [(v>>(i*d))&((1<<d)-1) for i in range(m)])
        lower=max(rank(const+all_image)-rank(all_image),int(aff(L,c)[0] is None))
        upper=min(m,d,rank(const+all_image));exact=False
        if len(L)<=14:
            vals=[rank([(v>>(i*d))&((1<<d)-1) for i in range(m)]) for v in (c^v for v in span(L))]
            lower=min(vals);upper=max(vals);exact=True
        elif lower==1 and d<=12:
            possible=False
            for v in range(1<<d):
                tests=orth([v],d)
                if consistent([xor(col[j] for j in bits(h)) for col in C for h in tests]):possible=True;break
            if not possible:lower=2
        return dict(lower=lower,upper=upper,free=len(L),exact_range=exact,constant_columns=const,variation_image=all_image)
    def scan(self,label):
        self.L.collapse();out=[]
        for n in (200,201):
            for s in range(10,33):
                if (n,s) not in self.K:continue
                C,Q=self.quotient_matrix(n,s);rb=self.rank_bounds(C);forced=[]
                for x,col in zip(self.K[n,s],C):
                    comp=components(col);v=comp.get(0,0);change=[z for k,z in comp.items() if k]
                    if aff(change,v)[0] is None:forced.append({'source_mask':x,'constant':v,'directions':basis(change)})
                out.append(dict(source=[n,s],target=[n-1,s+3],domain_cycles=self.K[n,s],source_B2_lower=self.bounds(n,s)[0],target_B2_upper=self.bounds(n-1,s+3)[1],target_quotient_tests=Q,rank=rb,forced_nonzero_columns=forced))
                print(label,n,s,'rank',rb['lower'],rb['upper'],'matrixfree',rb['free'],'forced',len(forced),flush=True)
        return out
    def export_solution(self,path):
        self.L.collapse();raw={};used=set()
        for key in self.K:
            C,Q=self.quotient_matrix(*key);raw[key]=(C,Q)
            used.update(k for col in C for v in col for k in bits(v&~1))
        names={v:k for k,v in self.L.names.items()};order=sorted(used)
        ix={k:j+1 for j,k in enumerate(order)}
        pack=lambda z:hex((z&1)^xor(1<<ix[k] for k in bits(z&~1)))
        rows={}
        for (n,s),(C,Q) in raw.items():
            lower,upper=self.bounds(n-1,s+3)
            qp=[proj(Q,1<<i) for i in range(self.D[n-1,s+3])]
            section=[aff(qp,1<<j)[0] for j in range(len(Q))]
            image_upper=basis(upper+[comb(section,v) for col in C for v in components(col).values()])
            cycles_exact=(rank(self.necessary_cycles(n,s))==len(self.K[n,s]) or
                          self.D[n,s]-self.rank_bounds(self.d2(n,s))['lower']==len(self.K[n,s]))
            full_upper=image_upper if cycles_exact else basis(upper+self.necessary_cycles(n-1,s+3))
            rows[f'{n},{s}']={
                'source_dimension':self.D[n,s],'source_cycles':self.K[n,s],
                'source_D2_fixed':all(v in(0,1) for col in self.d2(n,s) for v in col),
                'source_cycles_exact':cycles_exact,
                'source_B2_lower':self.bounds(n,s)[0],
                'target':[n-1,s+3],'target_dimension':self.D[n-1,s+3],
                'target_B2_upper':upper,'target_B2_is_exact':rank(lower)==rank(upper),
                'quotient_tests':Q,'columns_hex':[[pack(v) for v in col] for col in C],
                'B3_upper_at_target':image_upper,'full_B3_upper_at_target':full_upper}
        obj={'scope':'Necessary shared affine d3 quotient matrices. Bit0 is the constant; bit j>=1 is global parameter j. A zero column proves an actual E3 zero only when target_B2_is_exact is true. B3_upper_at_target bounds the image from universal source cycles and is complete when source_cycles_exact is true. full_B3_upper_at_target always bounds the full incoming B3, using the necessary target cycle space for uncovered source cycles.',
             'free_parameter_names':[list(names[k]) for k in order],'rows':rows}
        path.write_text(json.dumps(obj,indent=2)+'\n')
        print('exported',path.name,len(order),'shared parameters',len(rows),'rows',flush=True)

def main():
    assert __debug__
    M=Model();M.structural();M.seeds();initial=M.scan('seed')
    M.naturality();final=M.scan('closed')
    M.export_solution(HERE/'d3_solution.json')
    files=M.paths+M.seed_paths+M.nu_paths+M.moore_paths+[WORK/'prime2/w27.res',WORK/'prime2/wid35.res',M.factor_chart_path,HERE/'out25_certificate.json',WORK/'bound_improvement/filtration28/row28_certificate.json',WORK/'bound_improvement/ledger/p31_m33_coupling.md',WORK/'thirdpage/q2.md',WORK/'rankopt/m30.md',WORK/'differentials/i28.md']
    report={'scope':__doc__,'initial':initial,'final':final,'naturality':M.naturality_stats,'stable_factors':M.used_factors,'equations':dict(M.L.count),'variables':len(M.L.names),'linear_rank':len(M.L.piv),'free_coefficients':len(M.L.names)-len(M.L.piv),'D2_stats':M.E.stats(),'seconds':round(time.monotonic()-M.start,1),'input_sha256':{str(p.relative_to(WORK)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files}}
    report['D2_square_closure']=M.d2_square_stats
    report['refined_D2_U20130']=M.d2_20130
    report['refined_D2_U20130_fixed']=M.d2_20130_fixed
    report['fresh_Moore_D2_19729']=M.moore_boundary_columns
    (HERE/'d3_simultaneous.json').write_text(json.dumps(report,indent=2)+'\n')
    changed=[{'source':b['source'],'before':a['rank'],'after':b['rank']} for a,b in zip(initial,final) if (a['rank']['lower'],a['rank']['upper'])!=(b['rank']['lower'],b['rank']['upper'])]
    print('RANK CHANGES',json.dumps(changed),flush=True)
    print('DONE',report['seconds'],'seconds; no unresolved coefficient assigned',flush=True)
if __name__=='__main__':main()
