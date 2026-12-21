"""Uniform d3 calculation for the cutoff at 13. See plane16.md.
Use python3 -B plane16check.py with the project inputs.
"""
from jumpcones import *
from verify import R, fixed
from functools import cache

# No d2 boundaries into the new source row are imposed. The target
# quotients of all the d3's use incoming rows at 13 and above.
class Third12(c.Third):
    def __init__(self,M,P,left,high):
        super().__init__(M,P,left,high)
        for k in c.tags:
            for n in range(max(left,162+k),204):
                z,b=self.source(k,n,12),self.target(k,n-1,15)
                self.alloc[k,n,12]=(self.num,len(z),len(b))
                self.num+=len(z)*len(b)
    @cache
    def spaces(self,k,n,s):
        if s==12:
            return c.extremes(self.m[k,n,s],False),([],units(self.P.dim2(k,n,s)))
        return super().spaces(k,n,s)

def setup():
    oldclass=c.Third
    try:
        c.Third=Third12
        t=input_model()
    finally:
        c.Third=oldclass
    for a in json.loads((old/'swarm/right_extension.json').read_text())['xor']:
        t.tx.add(int(a,16))
    ops=[('lift',(1,0,14,1,((1,0,1),))),
         ('dual',(0,1,15,1,((0,0,1),))),
         ('extension',(1,1,15,1,((0,0,1),(1,1,1),(1,0,1))))]
    t.commute(operations=lambda:iter(ops))
    return t

def data(t,vals,k,n,s):
    key=k,n,s
    to=k,n-1,s+3
    P=t.P
    z,h=t.spaces(*key)[0]
    assert rank(z)==rank(h)==rank(z+h)
    inputs=compose(P.raw(*key)[0],z)
    targets=P.raw(*to)[0]
    D=compose(targets,t.target(*to).boundaries)
    cols={x:{a:apply(targets,v)for a,v in col.items()}
          for x,col in zip(inputs,columns(t,vals,key),strict=True)}
    assert len(cols)==rank(inputs)
    return cols,D

def main():
    with contextlib.redirect_stdout(io.StringIO()):
        t=setup()
    P=t.P
    r=R(m)
    vals=V(t)
    for k,n,s in [(0,185,12),(0,184,12),(0,201,13),(1,201,13),(1,200,14),(0,201,16)]:
        assert not any(fixed(t.m[k,n,s]))
    assert t.tx.reduce(1<<1095)==0
    a,B=data(t,vals,0,185,12)
    b,C=data(t,vals,0,184,12)
    assert not B and C==[12]
    assert a=={1:{1155:8},2:{1156:2,1158:8},4:{},8:{},16:{}}
    assert b=={1:{},2:{0:16}}
    assert fixed(r.mat(185,12))==[0,1,0,0,0]
    assert fixed(r.mat(184,15)[:4])==[0,16,32,0]
    assert all(not (v&16) for v in C)
    # The fifth R column is immaterial on the actual third image.
    assert apply(fixed(r.mat(184,15)[:4]),a[2][1156])==16
    assert apply(fixed(r.mat(184,15)[:4]),a[2][1158])==0
    assert b[1]=={}
    t.tx.add(1<<1156)
    print('d3 R = R d3 on U(185,12)[2] modulo <12> forces p1156 = 0')
    vals=V(t)
    z,B=data(t,vals,0,201,13)
    w,C=data(t,vals,1,201,13)
    assert B==C==[4] and z=={x:({2389:2} if x==1 else {}) for x in units(6)}
    assert set(w)==set(units(12))
    assert all(w[x]==z[x] for x in units(6))
    assert all(not(v&~(8|4096)) for x in units(12) if x>64 for v in w[x].values())
    assert not any(P.Q(200,15,1))
    assert P.raw(1,200,16)[0][:4]==units(4)
    assert fixed(r.mat(201,16))==[1,0,2,4,0]
    assert not any(P.Q(200,13,1))
    assert fixed(t.m[0,201,15])==[10,0,0,0,0]
    assert fixed(r.mat(201,13))==[16,16,4,0,0,0]
    assert fixed(r.mat(201,15))[1]==40
    assert fixed(r.mat(201,17))[1]==112
    for s in range(13,18):print('R',s,fixed(r.mat(201,s)))
    print('PASS. V13 without bottom 1 has pure image in <4,8,delta*2> including d2.')
if __name__=='__main__':main()
