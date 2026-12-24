"""Check the same pure primary detector on the real, complex and quaternionic sources."""
from pathlib import Path
p=Path(__file__).with_name('replay-orderfour-four-cell-exhaustive.py')
g={}
exec(p.read_text().split("if '--candidate'",1)[0],g)
for a in (1,2,4):
 D=tuple(range(153,202,a));n=len(D)
 op={(i,j):int(not ((j-i)&~(48//a+i))) for j in range(n) for i in range(j)}
 E=g['matrices'](D,op)
 cols=[E[0,i][1]^E[0,i][2] for i in range(1,n)]
 assert cols==[0]*(n-2)+[2]
 print('PASS',a,'source cells',n-1,'apex coefficient',cols[-1])
