#!/usr/bin/env python3
"""Full affine-primary audit of the candidate H(U20120[8]) obstruction."""
from pathlib import Path
from functools import lru_cache
from collections import Counter,defaultdict
import argparse,hashlib,json,sys,time
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
sys.path.insert(0,str(HERE))
import mixed_secondary_v1 as B
W=B.W

def pa(row):return {frozenset()if k==()else frozenset({k})for k in row}
def pm(a,b):
    p=set()
    for x in a:
        for y in b:p.symmetric_difference_update({x|y})
    return p
def replace(poly,normal,fixed=frozenset()):
    ans=set()
    for mon in poly:
        value={frozenset()}
        for k in mon:value=pm(value,pa(normal.one(k)-fixed))
        ans.symmetric_difference_update(value)
    return ans

def build(full):
    start=time.monotonic();paths=[]
    if full:u,m,J,_=B.setup()
    else:u=B.Primary(W/'prime2/w27.res');m=B.Primary(W/'lower/m200.res');J=B.Joint()
    if full:
        for p in[W/'sub60/products/moore128.json',W/'sub60/orientation/moore_low28.json']:B.load_hidden(J,'m',p);paths.append(p)
    scalar=[W/'bound_improvement/ledger/local_nu_baseline18.txt',W/'sub60/operations/nu_low27_width18.txt']
    for p in scalar:B.load_comparison(J,p);paths.append(p)
    p=W/'delta/comparison/nu_sq4_low27_width18.txt';known=B.load_comparison4(J,p);paths.append(p)
    if full:
        for p in[W/'sub60/operations/nu_d2_join.json',W/'sub60/operations/square_closure_eta.json']:
            for r in json.loads(p.read_text())['new_relations']:J.add({tuple(v)for v in r['row']})
            paths.append(p)
    p=W/'upper_restart/delta/nu_annihilator_naturality.json';paths.append(p)
    for r in json.loads(p.read_text())['new_linear_relations']:J.add({tuple(v)for v in r['row']})
    reps,_=B.names97(scalar)
    p=ROOT/'numerical_upper_workspace/differentials/run400/current_relations.json';paths.append(p)
    masks=json.loads(p.read_text())['comparison_relations_hex']
    p=ROOT/'low_band_workspace/geometry/named_constraints.json';paths.append(p)
    masks+=json.loads(p.read_text())['comparison_relations_hex']
    for r in masks:J.add({reps[i]for i in B.bits(int(r,16))})
    if full:J.add({('u',201,30,0,5)});J.add({('u',201,30,0,7)})
    for tag,p in[('u',HERE/'u_v4/u_v4_28.json'),('m',W/'delta/nonlinear/coefficient/moore_v4_28.json')]:
        B.load_v4(J,tag,p);paths.append(p)
    print('UNFIXED_BASE',len(J.piv),'seconds',time.monotonic()-start,flush=True)
    return u,m,J,B.Normal(J),known,reps,paths

class Symbolic(B.Mixed):
    def __init__(self,*a,**kw):
        super().__init__(*a,**kw);self.used_primary={};self.used_secondary={};self.Vc_terms=[]
    @lru_cache(None)
    def cp(self,q,p,op):
        d=q[0]-p[0];key=('nu'if not d else f'nu{d}.{op}',p[0],p[1],p[2],q[2])
        assert key in self.known,key
        expr=self.N.one(key);self.used_primary[key]=expr;return frozenset(pa(expr))
    @lru_cache(None)
    def vp(self,kind,g,z,op):
        value=self.v(kind,g,z,op);self.used_secondary[kind,g,z,op]=value
        return frozenset(pa(value))
    @lru_cache(None)
    def ct(self,q,limit):
        return tuple((p,self.A.base[d][a],d,self.cp(q,p,a))for d in range(limit+1)
                     for p in self.P.rows[q[0]-d,q[1]]for a in range(len(self.A.base[d]))if self.cp(q,p,a))
    @lru_cache(None)
    def sr(self,q,p):
        degree=q[0]+1-p[0];paths=[];A=self.A
        for h,a,da in self.dterms('Q',q,degree):
            dc=degree-da
            if h[1]!=p[1]or h[0]-p[0]!=dc:continue
            for op,b in enumerate(A.base[dc]):
                t=self.cp(h,p,op)
                if t:paths.append((a,b,t,1))
        for h,a,dc,t in self.ct(q,min(degree,self.width)):
            for z,b,dd in self.dterms('P',h,degree-dc):
                if z==p:paths.append((a,b,t,-1))
        lo=[set()for _ in A.base[degree]];hi=[set()for _ in lo];Y=defaultdict(dict)
        for a,b,t,sgn in paths:
            mask=A.mul(a,b)
            for j in B.bits(mask):
                hi[j].symmetric_difference_update(pm(lo[j],t))
                if sgn<0:hi[j].symmetric_difference_update(t)
                lo[j].symmetric_difference_update(t)
            for j in B.bits(A.two.get((a,b),0)):hi[j].symmetric_difference_update(t)
            for u,v in A.ycomponent(a,b):
                for j in B.bits(v):Y[u].setdefault(j,set()).symmetric_difference_update(t)
        assert not any(lo),('symbolic comparison chain identity fails',q,p,lo)
        for j,v in enumerate(hi):Y[-1][j]=v
        self.stats['symbolic_signed_primary_relations']+=1
        return tuple((u,A.base[degree-A.corr_deg(u)][j],frozenset(poly))for u,terms in Y.items()for j,poly in terms.items()if poly)
    def mixed(self,q,z,g):
        A=self.A;parts={name:[set()for _ in A.base[g]]for name in('dH','Hd','cV','Vc','A1','A2')}
        def add(name,mask,poly):
            for j in B.bits(mask):parts[name][j].symmetric_difference_update(poly)
        for e in range(g):
            for p in self.P.rows[q[0]-e,q[1]-1]:
                for zz,b,d in self.dterms('P',p,g-e):
                    if zz!=z or d+e!=g:continue
                    for op,a in enumerate(A.base[e]):add('dH',A.mul(a,b),pa({self.h(q,p,op)}))
        for h,a,d in self.dterms('Q',q,g):
            e=g-d
            if h[0]-z[0]!=e or h[1]!=z[1]+1:continue
            for op,b in enumerate(A.base[e]):add('Hd',A.mul(a,b),pa({self.h(h,z,op)}))
        for e in range(g+1):
            for h in self.Qrows[q[0]+1-e,q[1]-2]:
                for op,b in enumerate(A.base[g-e]):
                    t=self.cp(h,z,op)
                    if t:
                        for ov,a in enumerate(A.base[e]):add('cV',A.mul(a,b),pm(t,self.vp('Q',q,h,ov)))
        for p,a,d,t in self.ct(q,g):
            for op,b in enumerate(A.base[g-d]):
                product=pm(t,self.vp('P',p,z,op));mask=A.mul(a,b)
                self.Vc_terms.append({'primary_target':p,'primary_degree':d,'primary_Milnor':A.num[a],
                     'secondary_degree':g-d,'secondary_Milnor':op,'product_mask':mask,
                     'primary_factor':serial(t),'secondary_factor':serial(self.vp('P',p,z,op)),
                     'product':serial(product)})
                add('Vc',mask,product)
        for h,a,d in self.dterms('Q',q,g+1):
            e=h[0]+1-z[0]
            if not 0<=e<=self.width:continue
            for u,w,poly in self.sr(h,z):
                delta=A.correction(a,u);dv=A.deg[a]+A.corr_deg(u)-1;mask=0
                for v in A.vec(delta,dv):mask^=A.mul(v,w)
                add('A1',mask,poly)
        for p,a,d,t in self.ct(q,g):
            if d:add('A2',A.obstruction(a,self.psquare(p,z)),t)
        rows=[B.symmetric(v[j]for v in parts.values())for j in range(len(A.base[g]))]
        return rows,parts

def serial(poly):return [[list(k)for k in sorted(mon)]for mon in sorted(poly,key=lambda v:(len(v),tuple(sorted(v))))]

def main(args):
    start=time.monotonic();u,m,J,N,known,reps,paths=build(args.full)
    C=Symbolic(u,m,N,set(),known,4);q=(203,22,1);z=(201,20,3);g=3;op=1
    rows,parts=C.mixed(q,z,g);row=rows[op]
    expected={frozenset(),frozenset({('zh0.0',201,20,3,3)}),frozenset({('zh0.0',201,20,3,0)})}
    remainder=row^expected
    answer={'scope':__doc__,'full_inherited_scalar_family':args.full,'source_Q':q,'target_P':z,'operation_degree':g,
            'Milnor_index':op,'uniform_candidate_equation_proved':not remainder,
            'full_equation':serial(row),'remainder_after_candidate':serial(remainder),
            'parts':{k:serial(v[op])for k,v in parts.items()},'base_affine_rank':len(J.piv),
            'unfixed_comparison':True,'monomial_counts':dict(Counter(len(mon)for mon in row)),
            'statistics':dict(C.stats),'input_sha256':{str(p.relative_to(ROOT)):B.sha(p)for p in paths}}
    answer['Vc_factor_terms']=C.Vc_terms
    answer['primary_dependencies']=[{'coordinate':list(k),'normal_form':[list(v)for v in sorted(a)]}for k,a in sorted(C.used_primary.items())]
    answer['secondary_dependencies']=[{'kind':kind,'source_chain':g,'target_chain':z,'operation_index':op,
             'normal_form':[list(v)for v in sorted(a)]}for(kind,g,z,op),a in sorted(C.used_secondary.items())]
    def matrix(tag,n,s,source_masks,dimension):
        columns=[]
        for x in source_masks:
            coords=[B.symmetric(N.one((tag,n,s,i,j))for i in B.bits(x))for j in range(dimension)]
            if all(v in(set(),{()})for v in coords):columns.append(sum(bool(v)<<j for j,v in enumerate(coords)))
            else:columns.append([[list(k)for k in sorted(v)]for v in coords])
        return columns
    answer['gate_matrices']={
        'N0_U20120_input8':matrix('nu',201,20,[8],m.D[197,19]),
        'D2_U20120_input8':matrix('u',201,20,[8],u.D[200,22]),
        'N0_U20121':matrix('nu',201,21,[1<<i for i in range(u.D[201,21])],m.D[197,20]),
        'N0_U20023':matrix('nu',200,23,[1<<i for i in range(u.D[200,23])],m.D[196,22]),
        'D2_M19720':matrix('m',197,20,[1<<i for i in range(m.D[197,20])],m.D[196,22]),
        'D2_U20121':matrix('u',201,21,[1<<i for i in range(u.D[201,21])],u.D[200,23])}
    # A separate re-reduction must recover the previously found fixed-primary
    # equation. It is a cross-check, never a substitute for uniformity.
    fixedJ=B.Joint();fixedJ.piv=J.piv.copy();fixedJ.count=J.count
    for i,k in reps.items():
        if i:fixedJ.add({k})
    NN=B.Normal(fixedJ);fixed=set()
    for k in known:fixed.update(NN.one(k)-{()})
    rr=replace(row,NN,fixed)
    answer['fixed_primary_reduction']=serial(rr)
    answer['fixed_primary_recovers_candidate']=rr==expected
    answer['seconds']=time.monotonic()-start;answer['source_sha256']=B.sha(Path(__file__))
    output=HERE/('candidate_uniform_full.json'if args.full else'candidate_uniform_weak.json')
    output.write_text(json.dumps(answer,indent=2)+'\n')
    print('RESULT',json.dumps({k:v for k,v in answer.items()if k not in('input_sha256','parts','full_equation','remainder_after_candidate','fixed_primary_reduction')}),flush=True)
    print('REMAINDER',json.dumps(serial(remainder)),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--full',action='store_true');main(p.parse_args())
