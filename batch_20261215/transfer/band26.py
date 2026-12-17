from moorer import *
useR()
t.tx.add((1<<2433)^1)
first12.vals=V(t)
for s in range(18,30):
 for k,n in [(0,202),(0,201),(0,200),(1,201),(1,200)]:
  show(k,n,s)
  print('dim',P.dim[n,s], 'raw',P.raw(k,n,s)[0],'cycles',compose(P.raw(k,n,s)[0],t.spaces(k,n,s)[0][0]),'B2',compose(P.raw(k,n,s)[0],t.spaces(k,n,s)[1][1]),'h0',P.Q(n,s,1),'eta',P.Q(n,s,2))
