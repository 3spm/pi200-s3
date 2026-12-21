from low import Chart,W
V=Chart(3,12,W/'wide')
def cells(n,s):return V.row(n,s)
def vanish(n,s):return all(not cells(n,f)for f in range(1,s+1))
def hop(n,s,k):return tuple(V.op(n,s,k))
