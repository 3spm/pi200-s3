"""Adams coefficient tests for the Moore extension at degrees 170 and 171."""
from rp31 import *
# Coefficients of cone(w) smash P1. The inner Moore label is the low bit,
# the outer spectator is the high bit, and labels 4,5 are the two cone cells.
def sq(j,k,D):
 if j<4:
  inner,outer=j&1,j>>1
 else:
  inner,outer=4,j-4
 left=[(inner,0)]
 if inner==0:left.extend([(1,1),(4,D)])
 out=[]
 for a,i in left:
  for b in range(outer,2):
   if i+b-outer==k:out.append(a+2*b if a<4 else 4+b)
 return out
def act(j,w,D):
 a={j}
 for k in reversed(w):
  b=set()
  for t in a:b.symmetric_difference_update(sq(t,k,D))
  a=b
 return a
def transform(n,f,D,z):
 out=[0,0]
 for j,u in enumerate(z):
  r=n+j.bit_count()
  for i,g in enumerate(cells(r,f)):
   if not (u>>i&1): continue
   for o in (0,1):
    m=n+D-1+o
    cap=(m+f+1)//2
    shift=sum(count(m+1-p,cap)for p,_ in G[f][:g])
    for k,q in enumerate(cells(m,f+1)):
     v=G[f+1][q][1]>>shift
     for a,w in enumerate(words(m+1-r,cap)):
      if v>>a&1 and o+4 in act(j,w,D):out[o]^=1<<k
 return tuple(out)
for D in [32,64]:
 assert sq(0,1,D)==[2,1] and sq(0,2,D)==[3]
 assert sq(0,D,D)==[4] and sq(0,D+1,D)==[5]
 assert sq(1,1,D)==[3] and sq(2,1,D)==[3] and sq(2,D,D)==[5]
 assert sq(4,1,D)==[5]
assert vanish(76,7) and vanish(77,7) and vanish(78,8)
assert len(cells(77,8))==len(cells(77,9))==len(cells(78,9))==1
assert [len(cells(n,10))for n in range(139,142)]==[3,2,3]
assert all(vanish(n,9)for n in range(139,142))
assert all(vanish(n,10)for n in (170,171))
assert hop(62,7,16)==(1,)
assert hop(76,8,1)==hop(77,8,1)==(0,)
assert hop(139,9,1)==()
for i in range(2):
 assert transform(76,9,64,(2,1,1,i))==(2,1)
for i in range(4):
 for j in range(8):
  assert transform(139,10,32,(2,i,1,j))==(2,1)
for n in range(77,80):
 for m in (171,172):assert (m-n)&(m-n-1)
print('Both Moore coefficients verified.')
