"""Early Moore comparison of the three grade-13 alpha inputs."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
if not __debug__:
    raise RuntimeError('Use assertions')
here=Path(__file__).resolve().parent
math=here.parent
from mixed_low import run
sys.path.insert(0,str(math/'41-incoming37'))
import stable as st

def check_primary(path):
    from functools import reduce
    from operator import xor
    forms,cols,free={0:1},{},0
    for line in path.read_text().splitlines():
        v,n,s,j,i,k,*row=map(int,line.split())
        if row:
            assert row.pop()==v
            forms[v]=reduce(xor,(forms[a] for a in row),0)
        else:
            free+=1
            forms[v]=1<<free
        cols[n,s,j,i,k]=forms[v]
    for k in [0,1]:
        target={j for n,s,j,i,d in cols if (n,s,d)==(185+k,12,k)}
        assert target==set(range(1 if k==0 else 3))
        for i in [1,2,3]:
            for j in target:
                assert cols[185+k,12,j,i,k]==0
    print('PASS scalar and Sq1 comparison on the ordinary Moore input',flush=True)

def products():
    S=st.Resolution(st.res/'lin38.res')
    M=st.Resolution(st.res/'q198.res')
    def column(G,n,s,d):
        return [sum(1<<j for m,t,j in G.rows[n+d-1,s+1]
                    if G.d[m,t,j].get(x,0)&1) for x in G.rows[n,s]]
    assert column(M,182,12,8)==[0,2,0]
    assert column(M,189,14,8)==[0]*7
    assert column(M,181,13,16)==[8,0,68]
    assert column(S,181,13,8)==[10,0,16]
    assert column(S,188,14,8)==[467,288,0,0,0,0]
    assert column(S,180,14,16)==[4,128,0,0,0]
    assert column(S,180,12,1)==[0,2,0]
    assert column(S,181,12,1)==[0,4,0]
    lin={(n,s,k):1<<i for n,s,i,t,k in
         (map(int,row.split()) for row in (st.res/'lin38.ids').read_text().splitlines())}
    labels={(s,1<<i):(t,lin[n-t,s,k]) for n,s,i,t,k in
            (map(int,row.split()) for row in (st.res/'q198.ids').read_text().splitlines())
            if n==181 and s in [12,13]}
    assert labels[12,1][0]==labels[13,2][0]==0
    assert labels[12,4]==(1,1) and labels[12,8]==(1,4)
    print('PASS Moore and sphere primary products and retained labels',flush=True)

def main():
    products()
    head=here/'a29ordinary.hpp'
    with TemporaryDirectory() as td:
        tmp=Path(td)
        run(head,(174,193),(9,20),(13,12,10,8,6),moore=True)
        head=here/'a29ordinary_q.hpp'
        st.stems,st.grades=(164,190),(8,20)
        Q=st.Resolution(st.res/'q198.res')
        primary=tmp/'moore'
        with primary.open('w')as f:
            st.tables(f,st.Algebra(22));st.primary(f,Q)
        st.run(primary,head,stems=st.stems,grades=st.grades,widths=(16,15,13,11,9),
               max_gap=5,extended=True)
        sys.path.insert(0,str(math/'74-global'))
        import lift
        lift.check_comparison=check_primary
        lift.comparison(tmp)

if __name__=='__main__':
    main()
