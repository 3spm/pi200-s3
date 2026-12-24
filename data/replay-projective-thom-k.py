"""Exact 2-local K-theory obstruction to a stable bottom retraction."""
from fractions import Fraction as F
from math import comb
N=15
def mul(x,y):
    return [sum(x[i]*y[k-i]for i in range(k+1))for k in range(N+1)]
def powers(k):
    return [F((-1)**i*comb(k+i-1,i)) if k else F(i==0) for i in range(N+1)]
def e_power(k):
    s=[F(int(i==0))for i in range(N+1)]
    for _ in range(k):s=mul(s,[F(0),F(3),F(3),F(1)]+[F(0)]*(N-3))
    return s
def eigen(p):
    # g = p log(1+x) / (1-(1+x)^(-p)).
    num=[F(p*(-1)**i,i+1)for i in range(N+1)]
    den=[F((-1)**i*comb(p+i,i+1))for i in range(N+1)]
    out=[]
    for i,n in enumerate(num):
        out.append((n-sum(den[k]*out[i-k]for k in range(1,i+1)))/den[0])
    assert out[0]==1
    # Directly verify the Bott eigenvalue under psi^3; no floating arithmetic.
    coact=[sum(z)for z in zip(powers(0),powers(p),powers(2*p),strict=True)]
    gpsi=[sum(z)for z in zip(*[[c*v for v in e_power(k)]for k,c in enumerate(out)],strict=True)]
    assert mul(gpsi,coact)==[3*t for t in out]
    return out
def v2(d):return (d&-d).bit_length()-1
q=eigen(2)
assert q[:3]==[1,1,F(-1,6)]
bounds=[max(v2(c.denominator)for c in q[:k+1])for k in range(N+1)]
print('For the square line bundle, the normalized bottom weights start',q[:5])
print('v2(bottom degree) must be at least:',bounds)
print('CP^15 minimum necessary divisibility:',2**bounds[-1])
for p in range(2,11,2):
    assert eigen(p)[2]==F(p*(p-3),12)
print('PASS exact Adams-operation equations.')
