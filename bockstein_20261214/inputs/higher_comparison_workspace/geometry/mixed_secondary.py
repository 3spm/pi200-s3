#!/usr/bin/env python3
"""Bounded mixed secondary comparison with both Nassau corrections.

The primary map is fixed in its saved affine family. All compatible secondary
coefficients and H tracks remain free. A finite solution does not claim a
geometric realization or a common extension of the current d3 point.
"""
from pathlib import Path
from functools import lru_cache
from collections import Counter,defaultdict
import argparse,hashlib,json,sys,time
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
W=ROOT/'upper_merged_workspace/work'
sys.path[:0]=[str(W/'sub60/operations'),str(W/'upper_restart/delta'),str(ROOT/'low_band_workspace/geometry')]
from common import setup,load_hidden,Joint,Primary,comb
from join_nu_d2 import load_comparison
from join_nu_annihilator import load_comparison4
from full_nu_cone import names97
from kappa import Resolution
from milnor import Algebra

def bits(x):
    while x:
        b=x&-x;yield b.bit_length()-1;x^=b
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def symmetric(rows):
    out=set()
    for r in rows:out.symmetric_difference_update(r)
    return out

class Normal:
    def __init__(self,J):self.J=J;self.memo={():frozenset({()})}
    def one(self,key):
        if key in self.memo:return self.memo[key]
        stack=[(key,False)]
        while stack:
            k,ready=stack.pop()
            if k in self.memo:continue
            if k not in self.J.piv:self.memo[k]=frozenset({k});continue
            deps=self.J.piv[k]-{k}
            if ready:self.memo[k]=frozenset(symmetric(self.memo[v]for v in deps))
            else:
                stack.append((k,True));stack.extend((v,False)for v in deps if v not in self.memo)
        return self.memo[key]

def load_v4(J,tag,path,maxdegree=8):
    count=0
    # The C++ exporter writes one equation per line; stream large degree8
    # exports rather than retaining their complete nested JSON in memory.
    for line in path.open():
        line=line.strip().rstrip(',')
        if line in('[',']',''):continue
        eq=json.loads(line)
        row=set()
        for v in eq:
            if v is None:k=()
            else:
                (m,t,j,op),(n,s,i)=v;d=m+1-n;assert t==s+2 and 0<=d<=maxdegree
                name=tag if d==0 else f'{tag}h{d}'if d<=2 else f'{tag}h{d}.{op}'
                k=(name,n,s,i,j)
            row.symmetric_difference_update({k})
        J.add(row);count+=1
    return count

def build(args):
    start=time.monotonic();u,m,J,_=setup();paths=[]
    for p in[W/'sub60/products/moore128.json',W/'sub60/orientation/moore_low28.json']:
        load_hidden(J,'m',p);paths.append(p)
    scalar=[W/'bound_improvement/ledger/local_nu_baseline18.txt',W/'sub60/operations/nu_low27_width18.txt']
    for p in scalar:load_comparison(J,p);paths.append(p)
    p=Path(args.primary_export).resolve()if args.primary_export else W/'delta/comparison/nu_sq4_low27_width18.txt'
    known=load_comparison4(J,p);paths.append(p)
    for p in[W/'sub60/operations/nu_d2_join.json',W/'sub60/operations/square_closure_eta.json']:
        for r in json.loads(p.read_text())['new_relations']:J.add({tuple(v)for v in r['row']})
        paths.append(p)
    p=W/'upper_restart/delta/nu_annihilator_naturality.json';paths.append(p)
    for r in json.loads(p.read_text())['new_linear_relations']:J.add({tuple(v)for v in r['row']})
    reps,values=names97(scalar)
    p=ROOT/'numerical_upper_workspace/differentials/run400/current_relations.json';paths.append(p)
    masks=json.loads(p.read_text())['comparison_relations_hex']
    p=ROOT/'low_band_workspace/geometry/named_constraints.json';paths.append(p)
    masks+=json.loads(p.read_text())['comparison_relations_hex']
    for r in masks:J.add({reps[i]for i in bits(int(r,16))})
    J.add({('u',201,30,0,5)});J.add({('u',201,30,0,7)})
    counts={}
    secondary=[('u',Path(args.u_secondary).resolve()if args.u_secondary else HERE/'u_v4/u_v4_28.json'),
               ('m',Path(args.m_secondary).resolve()if args.m_secondary else W/'delta/nonlinear/coefficient/moore_v4_28.json')]
    for tag,p in secondary:
        if tag=='m'and args.wait_m_receipt:
            ready=Path(args.wait_m_receipt).resolve();deadline=time.monotonic()+1800
            if not ready.exists():print('WAITING_FOR_SECONDARY_RECEIPT',ready,flush=True)
            while not ready.exists():
                assert time.monotonic()<deadline,'Moore export receipt timeout';time.sleep(1)
            assert json.loads(ready.read_text())['exit_code']==0
        print('LOADING_SECONDARY',tag,p,flush=True)
        counts[tag]=load_v4(J,tag,p);paths.append(p)
        print('LOADED_SECONDARY',tag,counts[tag],'rank',len(J.piv),flush=True)
    # Fixed comparison choice: original q1,...,q97 all zero.
    for i,k in reps.items():
        if i:J.add({k})
    N=Normal(J);fixed=set()
    for k in known:fixed.update(N.one(k)-{()})
    assert not any(k[0].startswith('u')or k[0].startswith('m')for k in fixed)
    paths +=[W/'prime2/w27.res',W/'lower/m200.res']
    paths +=[W/'secondary'/f'q{s}.json'for s in range(19,49)]
    paths +=[W/'prime2'/f'w{s}.json'for s in(22,25,27,30,35)]
    paths +=[W/'bound_improvement/closure/u_hidden35.json',W/'sub60/operations/u_low27_hidden18.json',
             W/'sub60/operations/u_low27_hidden28.json',W/'bound_improvement/closure/m_hidden37.json']
    receipt={'base_rank':len(J.piv),'secondary_input_equations':counts,'fixed_positive_comparison_parameters':len(fixed),
             'original_97_comparison_assignment_hex':'0x1','comparison_constraints_hex':masks,
             'input_sha256':{str(p.relative_to(ROOT)):sha(p)for p in paths},'setup_seconds':time.monotonic()-start}
    print('SETUP',json.dumps({k:v for k,v in receipt.items()if k!='input_sha256'}),flush=True)
    return u,m,J,N,fixed,known,receipt

class Mixed:
    def __init__(self,u,m,N,fixed,known,width):
        self.u,self.m,self.N,self.fixed,self.known=u,m,N,fixed,known
        self.width=width;self.A=Algebra(width+2);self.A.test();self.stats=Counter();self.used_c={};self.used_v={}
        self.P=Resolution(W/'prime2/w27.res');M=Resolution(W/'lower/m200.res')
        self.Qrows=defaultdict(list);self.Qd={}
        for(n,s),gs in M.rows.items():self.Qrows[n+4,s+1]=[(n+4,s+1,i)for _,_,i in gs]
        for g,ds in M.d.items():
            q=(g[0]+4,g[1]+1,g[2]);self.Qd[q]={(h[0]+4,h[1]+1,h[2]):v for h,v in ds.items()}
    @lru_cache(None)
    def nf(self,key):return frozenset(self.N.one(key)-self.fixed)
    @lru_cache(None)
    def c(self,q,p,op):
        d=q[0]-p[0];assert q[1]==p[1]and 0<=d<=self.width
        key=('nu'if not d else f'nu{d}.{op}',p[0],p[1],p[2],q[2])
        assert key in self.known,('missing primary comparison coefficient',key)
        val=self.nf(key);assert val in(frozenset(),frozenset({()})),(key,val)
        self.used_c[key]=int(bool(val));return int(bool(val))
    @lru_cache(None)
    def cterms(self,q,maxd):
        return tuple((p,self.A.base[d][a],d)for d in range(maxd+1)
                     for p in self.P.rows[q[0]-d,q[1]]for a in range(len(self.A.base[d]))if self.c(q,p,a))
    @lru_cache(None)
    def dterms(self,kind,g,maxd):
        ds=self.P.d[g]if kind=='P'else self.Qd[g]
        return tuple((h,self.A.base[d][a],d)for h,v in ds.items()
                     if 1<=(d:=g[0]+1-h[0])<=maxd for a in bits(v))
    @lru_cache(None)
    def v(self,kind,g,z,op):
        e=g[0]+1-z[0];assert g[1]==z[1]+2 and 0<=e<=self.width
        tag='u'if kind=='P'else'm'
        name=tag if not e else f'{tag}h{e}'if e<=2 else f'{tag}h{e}.{op}'
        source=z if kind=='P'else(z[0]-4,z[1]-1,z[2])
        key=(name,source[0],source[1],source[2],g[2]);value=self.nf(key)
        self.used_v[key]=value;return value
    def h(self,q,p,op):
        e=q[0]-p[0];assert q[1]==p[1]+1 and 0<=e<=self.width
        return(f'zh{e}.{op}',p[0],p[1],p[2],q[2])
    def signed_relation(self,paths,degree):
        lo=hi=0;Y=Counter()
        for a,b,sgn in paths:
            assert self.A.deg[a]+self.A.deg[b]==degree
            x=self.A.mul(a,b);hi^=(lo&x)^self.A.two.get((a,b),0)
            if sgn<0:hi^=x
            lo^=x
            for u,v in self.A.ycomponent(a,b):Y[u]^=v
        assert not lo,('primary comparison is not a chain map',degree,lo,paths)
        Y[-1]=hi;self.stats['signed_primary_relations_checked']+=1
        return tuple((u,x)for u,v in Y.items()for x in self.A.vec(v,degree-self.A.corr_deg(u)))
    @lru_cache(None)
    def r(self,q,p):
        d=q[0]+1-p[0];paths=[]
        # The signed relation c d_Q - d_P c; signs affect the mu0 carry.
        for h,a,da in self.dterms('Q',q,d):
            dc=d-da
            if h[1]!=p[1]or h[0]-p[0]!=dc:continue
            for op,b in enumerate(self.A.base[dc]):
                if self.c(h,p,op):paths.append((a,b,1))
        for h,a,dc in self.cterms(q,min(d,self.width)):
            for z,b,dd in self.dterms('P',h,d-dc):
                if z==p:paths.append((a,b,-1))
        return self.signed_relation(paths,d)
    @lru_cache(None)
    def psquare(self,g,z):
        degree=g[0]+2-z[0];paths=[]
        for h,a,d in self.dterms('P',g,degree):
            for p,b,e in self.dterms('P',h,degree-d):
                if p==z:paths.append((a,b))
        self.stats['primary_square_relations_checked']+=1
        return tuple(self.A.secprod(paths,degree))
    def equation(self,q,z,g):
        rows=[set()for _ in self.A.base[g]];A=self.A
        def addpoly(mask,expr):
            for j in bits(mask):rows[j].symmetric_difference_update(expr)
        # d_P H: H coefficient first, primary coefficient second.
        for e in range(g):
            for p in self.P.rows[q[0]-e,q[1]-1]:
                for zz,b,d in self.dterms('P',p,g-e):
                    if zz!=z or d+e!=g:continue
                    for op,a in enumerate(A.base[e]):addpoly(A.mul(a,b),{self.h(q,p,op)})
        # H d_Q.
        for h,a,d in self.dterms('Q',q,g):
            e=g-d
            if h[0]-z[0]!=e or h[1]!=z[1]+1:continue
            for op,b in enumerate(A.base[e]):addpoly(A.mul(a,b),{self.h(h,z,op)})
        # c V_Q.
        for e in range(g+1):
            for h in self.Qrows[q[0]+1-e,q[1]-2]:
                dc=g-e
                for op,b in enumerate(A.base[dc]):
                    if self.c(h,z,op):
                        for ov,a in enumerate(A.base[e]):addpoly(A.mul(a,b),self.v('Q',q,h,ov))
        # V_P c.
        for p,a,d in self.cterms(q,g):
            e=g-d
            for op,b in enumerate(A.base[e]):addpoly(A.mul(a,b),self.v('P',p,z,op))
        # First Nassau correction A(alpha_i,r(g_i)).
        for h,a,d in self.dterms('Q',q,g+1):
            e=h[0]+1-z[0]
            if e<0 or e>self.width:continue
            val=A.obstruction(a,self.r(h,z))
            if val:self.stats['first_correction_nonzero']+=1
            addpoly(val,{()})
        # Second Nassau correction A(beta_j,d_P^2(p_j)).
        for p,a,d in self.cterms(q,g):
            if d==0:continue # A(1,-)=0.
            val=A.obstruction(a,self.psquare(p,z))
            if val:self.stats['second_correction_nonzero']+=1
            addpoly(val,{()})
        return rows

class Solver:
    def __init__(self):self.names=[()];self.ids={():0};self.P={};self.rows=[];self.where=[]
    def pack(self,row):
        v=0
        for k in row:
            if k not in self.ids:self.ids[k]=len(self.names);self.names.append(k)
            v^=1<<self.ids[k]
        return v
    def add(self,row,where):
        r=self.pack(row);self.rows.append(r);self.where.append(where);v=r
        while v and v.bit_length()-1 in self.P:v^=self.P[v.bit_length()-1]
        if v==1:raise AssertionError(('inconsistent mixed system',where))
        if v:self.P[v.bit_length()-1]=v
    def solve(self,extra):
        P=self.P.copy();added=[]
        for row,where in extra:
            r=self.pack(row);added.append((r,where));v=r
            while v and v.bit_length()-1 in P:v^=P[v.bit_length()-1]
            if v==1:return{'consistent':False,'first_inconsistent_constraint':where}
            if v:P[v.bit_length()-1]=v
        point=1
        for i,r in sorted(P.items()):
            if(r&point).bit_count()&1:point^=1<<i
        assert all(not((r&point).bit_count()&1)for r in self.rows)
        assert all(not((r&point).bit_count()&1)for r,_ in added)
        return{'consistent':True,'rank':len(P),'assignment_hex':hex(point),
               'additional_equations':[{'row_hex':hex(r),'where':w}for r,w in added]}

def main(args):
    start=time.monotonic();out=HERE/args.out;out.mkdir(exist_ok=True)
    u,m,J,N,fixed,known,receipt=build(args);C=Mixed(u,m,N,fixed,known,args.width);S=Solver()
    for n in range(args.low,args.high+1):
        for s in range(args.fil_low,args.fil_high+1):
            for q in C.Qrows[n,s]:
                for g in range(args.width+1):
                    for z in C.P.rows[n+1-g,s-2]:
                        for op,row in enumerate(C.equation(q,z,g)):S.add(row,['mixed',*q,*z,g,op])
        print('STEM',n,'equations',len(S.rows),'rank',len(S.P),'names',len(S.names)-1,flush=True)
    base=S.solve([]);assert base['consistent']
    T=json.loads((ROOT/'higher_comparison_workspace/computation/first_obstruction_tests.json').read_text())
    if args.extended:
        extra=json.loads((ROOT/'higher_comparison_workspace/extended_target_gate.json').read_text())
        r=next(v for v in extra['rows']if v['filtration']==24)
        assert r['fixed_raw_Moore_D2_columns']==[0,0,4]
        T['rows'].append({'source':[200,24],'source_basis':r['raw_zero_N0_source_basis_mod_known_B2'],
                          'H0_target_tests':[4],'D2_columns':r['fixed_raw_Moore_D2_columns']})
    gate=[];carries=[];gate_cycles=[]
    for r in T['rows']:
        n,s=r['source'];nc=[]
        for i in range(u.D[n,s]):nc.append(sum(C.c((n,s,j),(n,s,i),0)<<j for j in range(m.D[n-4,s-1])))
        for x in r['source_basis']:
            assert not comb(nc,x)
            for j in range(u.D[n-1,s+2]):
                cycle=symmetric(C.nf(('u',n,s,i,j))for i in bits(x))
                gate_cycles.append((cycle,['gate_source_D2_cycle',n,s,x,j]))
            carry=sum(((sum((nc[i]>>j)&1 for i in bits(x))//2)&1)<<j for j in range(m.D[n-4,s-1]))
            hc=comb(m.H(n-4,s-1,1),carry);dc=comb(r['D2_columns'],hc)
            carries.append({'source':[n,s],'input':x,'binary_lift_carry':carry,'h0_carry':hc,'D2_h0_carry':dc})
            for test in r['H0_target_tests']:
                row={C.h((n,s+1,j),(n,s,i),0)for i in bits(x)for j in bits(test)}
                if(test&hc).bit_count()&1:row.symmetric_difference_update({()})
                gate.append((row,['D2H_zero',n,s,x,test]))
    assert len(gate)==(38 if args.extended else 34)
    cases=[];delta=C.nf(('u',199,14,0,10));guards=[]
    for n in(200,201):
        for i in range(u.D[n,12]):
            for j in range(u.D[n-1,14]):guards.append((C.nf(('u',n,12,i,j)),['low_D2_zero',n,12,i,j]))
    for d in(0,1):
        extras=gate+gate_cycles+guards+[(set(delta)^({()}if d else set()),['delta',d])]
        case=S.solve(extras);case['delta']=d;cases.append(case)
        print('CASE',d,'consistent',case['consistent'],'rank',case.get('rank'),flush=True)
    Hkeys={}
    for s in range(12,27 if args.extended else 20):
        Hkeys[f'200,{s}']=[[C.h((200,s+1,j),(200,s,i),0)for j in range(m.D[196,s])]for i in range(u.D[200,s])]
    for cols in Hkeys.values():
        for col in cols:
            for k in col:S.pack({k})
    exports=[]
    for case in cases:
        if not case['consistent']:continue
        p=int(case['assignment_hex'],16)
        rows={key:{'columns':[sum(((p>>S.ids[v])&1)<<j for j,v in enumerate(c))for c in cs]}for key,cs in Hkeys.items()}
        value={'scope':'One finite mixed secondary solution at fixed primary comparison; exceptional primitive track unresolved.',
               'delta':case['delta'],'rows':rows,'standard_lift_carries':carries,'actual_realization_claimed':False,
               'common_with_current_d3_point_claimed':False}
        file=out/f'H_delta{case["delta"]}.json';file.write_text(json.dumps(value,indent=2)+'\n');exports.append(str(file.relative_to(ROOT)))
        def ev(expr):return sum(1 if not k else(p>>S.ids[k])&1 if k in S.ids else 0 for k in expr)&1
        point={'delta':case['delta'],'primary_coefficients':[[list(k),v]for k,v in sorted(C.used_c.items())],
               'secondary_coefficients':[[list(k),ev(expr)]for k,expr in sorted(C.used_v.items())],
               'H_coefficients':[[list(k),(p>>i)&1]for i,k in enumerate(S.names)if k and k[0].startswith('zh')]}
        (out/f'coefficient_point_delta{case["delta"]}.json').write_text(json.dumps(point)+'\n')
    finite={'scope':__doc__,'free_names':[list(k)for k in S.names[1:]],'equations_hex':[hex(v)for v in S.rows],
            'equation_origins':S.where,'cases':cases,'base_assignment_hex':base['assignment_hex'],
            'zero_obstruction_equations':[{'where':w,'row_hex':hex(S.pack(r))}for r,w in gate],
            'standard_lift_carries':carries,'H_exports':exports}
    (out/'finite.json').write_text(json.dumps(finite)+'\n')
    receipt.update({'width':args.width,'source_Q_rectangle':{'stem':[args.low,args.high],'filtration':[args.fil_low,args.fil_high]},
                    'mixed_equations':len(S.rows),'mixed_rank':len(S.P),'variables':len(S.names)-1,'statistics':dict(C.stats),
                    'cases':[{k:v for k,v in c.items()if k not in('assignment_hex','additional_equations')}for c in cases],
                    'scalar_gate_equations':len(gate),'H_exports':exports,'source_sha256':sha(Path(__file__)),
                    'source_cycle_equations':len(gate_cycles),'nontrivial_source_cycle_equations':sum(bool(r)for r,w in gate_cycles),
                    'finite_sha256':sha(out/'finite.json'),'seconds':time.monotonic()-start,'numerical_gain_booked':0})
    (out/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print('FINAL',json.dumps({k:v for k,v in receipt.items()if k!='input_sha256'}),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--width',type=int,default=2);p.add_argument('--low',type=int,default=196)
    p.add_argument('--high',type=int,default=203);p.add_argument('--fil-low',type=int,default=12)
    p.add_argument('--fil-high',type=int,default=23);p.add_argument('--out',default='mixed2')
    p.add_argument('--primary-export');p.add_argument('--u-secondary');p.add_argument('--m-secondary')
    p.add_argument('--wait-m-receipt')
    p.add_argument('--extended',action='store_true');main(p.parse_args())
