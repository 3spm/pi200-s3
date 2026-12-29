"""A simultaneous lift for the two sigma-square directions at 14."""
import mixed_low as ml
from pathlib import Path
def table():
    O,S=ml.columns((174,201),(9,20),True)
    def hop(C,n,s):
        m=sorted((i,row)for N,S,i,row in C if N==n+7 and S==s+1)
        a=[0 for N,S,i,row in C if N==n and S==s]
        for i,row in m:
            for d,j,c in row:
                if d==8 and c&1:a[j]^=1<<i
        return a

    assert hop(O,186,12)==[1,2,0,0]
    assert hop(O,193,13)==[8,32]
    assert hop(O,185,16)==[4,0,0,0,6]
    assert hop(O,192,17)==[0,0,0]
    assert hop(S,182+3,13+3)==[16,0,0,0]
    assert hop(S,189+3,14+3)==[0]*7
    print("PASS primary sigma-square columns on the ordinary and Moore resolutions",flush=True)

if __name__=='__main__':
    table()
    ml.run(Path(__file__).with_name('a29sigma.hpp'),(174,193),(9,20),(13,12,10,8,6),moore=True)
