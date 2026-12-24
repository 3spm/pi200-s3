"""Exact Steenrod coefficient and complex Bott-lattice checks."""
from fractions import Fraction as F
from math import comb
N=5
def mul(a,b):
    return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(N)]
def power(a,j):
    z=[F(1), *([F(0)]*(N-1))]
    for _ in range(j):
        z=mul(z,a)
    return z

# Cartan formula on the mod-two Thom module.
assert comb(3,1)%2==comb(2,2)%2==1
assert comb(2,1)%2==0
# Divide 4 log(1+x) by 1-(1+x)^(-2), canceling x first.
a=[F(4*(-1)**i,i+1) for i in range(N)]
b=[F((-1)**i*(i+2)) for i in range(N)]
g=[]
for i in range(N):
    g.append((a[i]-sum(b[j]*g[i-j] for j in range(1,i+1)))/b[0])
assert g==[2,2,F(-1,3),0,F(1,15)]
psi=[F(0),F(3),F(3),F(1),F(0)]
gpsi=[sum(c*t[i] for c,t in zip(g,[power(psi,j) for j in range(N)]))
      for i in range(N)]
thom=[F(1)+1+1]+[F((-1)**i*(comb(i+1,i)+comb(i+3,i))) for i in range(1,N)]
assert mul(gpsi,thom)==[3*t for t in g]
R=lambda x:x.denominator%2==1
assert all(map(R,g))
assert [k for k in range(16) if R(F(k,240))]==[0]
print("PASS: both Steenrod projections, the integral degree-two lift, and the stem-7 e-invariant lattice test.")
