"""Exact projections under the individual hypotheses of j27.md."""
import w
if not __debug__:
    raise RuntimeError('Keep assertions enabled')

# Reproduce the checkpoint used in j27.md.
r=[row[:8] for row in w.possibilities(before21=True,details=True)]
assert [p[:4] for p in r]==list(w.possibilities(before21=True))
P={p[0] for p in r}
assert len(P)==30


def project(case,condition,n,m,byh):
    q=[(p,h)for p,t,h,z,u,v,s,e in r if condition(u,v,s,e)]
    pairs={p for p,h in q}
    assert (len(q),len(pairs))==(n,m)
    assert [len({p for p,h in q if h==i})for i in range(4)]==byh
    print('PASS',case,n,'rows',m,'pairs',byh)
    return pairs


a=project('a nonzero',lambda u,v,s,e:u and (s[2]!='S' or (v and not e)),192,23,[16,13,10,0])
assert P-a=={(26,4),(28,3),(30,2),(31,1),(32,0),(32,1),(33,0)}
project('a nonzero and S30=1',lambda u,v,s,e:u and s[2]=='S' and v and not e,18,9,[0,7,5,0])
project('ordinary extra arrival at 30',lambda u,v,s,e:u and s[2]=='I',87,18,[13,10,5,0])
