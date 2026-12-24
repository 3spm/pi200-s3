"""Replay the rational calculations in the fourth-cell splitting proof."""
from fractions import Fraction as F
from math import factorial

def mul(a,b,n):
    return [sum((a[i]*b[k-i] for i in range(k+1)
                 if i<len(a) and k-i<len(b)), F(0)) for k in range(n)]

sinh_over_t=[F(1,factorial(i+1)) if i%2==0 else F(0) for i in range(4)]
two_sinh=[F(2,factorial(i)) if i%2 else F(0) for i in range(4)]
ch=mul(sinh_over_t,two_sinh,4)
assert ch==[0,2,0,F(2,3)]
pure=ch[:]
pure[3]-=2*F(1,3)
assert pure==[0,2,0,0]
# Chern roots s,-s of the tautological quaternionic line.
qline=[F(2,factorial(2*i)) for i in range(1,3)]
assert qline==[1,F(1,12)]
R=lambda v: (v.denominator & 1)==1
real_top=lambda v: R(v/2)
assert [k for k in range(8) if real_top(2*k*qline[1])]==[0,4]
assert R(4*qline[1]) and not real_top(4*qline[1])
print("PASS: pure degree-four lift and real top-lattice test; k=0 mod 4.")
