"""Checks for the two cases of tail33.md. Run python3 -B tail33check.py."""
from bthird import *
from verify import R as Comparison
from split_rank import fixed
import os, runpy
A=Comparison(m)
t=c.Common(m.at(1))
t.match()
t.commute(('j','k','coextension','extension'))
t.add_known()
t.system.add(1^(1<<2381)) # next_agent/credit31
def U(n,s):return t.P('U',n,s)
def third(n,s):return lift(t,('U',n,s))
def D(n,s):return fixed(u.m[n,s,0])
def image(n,s):return basis(D(n+1,s-2))
def same(a,b):return rank(a)==rank(a+b)==rank(b)
def R(n,s,x):
    mat=A.mat(n,s)
    assert all(not symbols([mat[i]]) for i in bits(x))
    return apply(evaluate(mat,1),x)
def ordinary_checks():
    assert D(200,31)==[8]*3 and fixed(u.m[200,31,1])==[32,64,32]
    assert not any(u.h[200,31]+u.h[200,32])
    assert same(image(200,33),[32,64])
    assert same(image(199,33),[8])
    assert D(200,33)==[23,0,2,0,4,0,0,0]
    assert U(200,33).reps==[2,8,128]
    assert [R(200,33,x) for x in [2,8,128,32,64]]==[7,0,32,8,0]
    assert rank([7,32,2,8])==4
    assert U(201,29).reps==[2,8] and third(201,29)==[{0:5},{}]
    assert R(201,29,8)==0
    mat=A.mat(201,29)
    assert evaluate(mat,1)==[1,8,8,0,0]
    assert all(not symbols([x])for x in mat[1:]) and not symbols([mat[0][:3]+mat[0][4:]])
    assert D(200,29)==[8,0,0,0,0] and same(image(200,29),[8])
    assert U(200,30).reps==[1,2,4,16,32] and same(image(200,30),[64])
    assert third(200,30)[1]=={0:2}
    assert U(201,27).reps==[2,4,8]
    for v,y in zip(third(201,27)[1:],[32,16],strict=True):
        assert v[0]==y and all(not x&48 for i,x in v.items() if i)
    assert U(201,30).reps==[4,16] and third(201,30)==[{},{}]
    assert R(201,30,4)==4
    assert fixed(A.mat(201,33))==[68,4,0,64,0,0]
    assert D(199,34)==[0,16,0,0,0,0,0]
    assert same(image(199,34),[1,4,72,64])
    assert U(200,31).reps==[3] and third(200,31)==[{0:32}]
    print('PASS ordinary ranks, incoming columns, hidden doubles and R.')
def sphere_checks():
    work=here.parents[1]/'work'
    olddir=os.getcwd()
    try:
        V=runpy.run_path(str(work/'baer/ranks.py'))['variables']([work/'baer/cmp200_36.txt'])[199,34]
        assert len(V)==9*7
        for j in [0,2,3,4,5,6]:
            assert [V[5,j],V[6,j],V[7,j]]==[0,int(j==2),int(j==4)]
            if j!=5:assert V[8,j]==int(j==6)
        H=runpy.run_path(str(work/'lower/check_eta.py'))
        S=H['data']('lin38.ids')
        M=H['data']('../baer/q198.ids')
        assert S[194,33]==[(0,j)for j in range(268,272)]
        assert M[195,33][5:]==[(1,j)for j in range(268,272)]
        assert H['hopf']('lin38.res',S)(194,33,1)==[0]*4
        D2=H['load']('lsub3.json',S)
        assert D2(194,33)==[2,0,0,0] and D2(195,31)==[2,0,0,8]
        L=runpy.run_path(str(work/'package/first.py'))
        assert L['dim'][194,33]==4 and rank(L['D'](194,33))==1 and rank(L['D'](195,31))==2
        C=runpy.run_path(str(work/'lower/stable.py'))
        assert C['place'](14608)==(194,33) and C['place'](15239)==(193,37)
        assert C['ads'][14608]==dict(i=14608,j=[15239],r=4)
        print('PASS pinch detects the sole sphere E3 line. Its d4 is nonzero.')
    finally:os.chdir(olddir)
if __name__=='__main__':
    ordinary_checks()
    sphere_checks()
