"""Count the exact effect of single hypothetical rank bounds on the baseline."""
from pathlib import Path
import csv
base=Path(__file__).resolve().parent
pot=[(a,b,a+b,a+2*b,a+3*b)for b in range(26)for a in range(3,62)if a+b<=61 and a+2*b<=64 and a+3*b<=86 and 3*b-a<=66]
assert len(pot)==941
def simulate(pot,tag):
    L=len(pot)
    results=[['region','n_initial','rank','direction','value','ruled_out','percent','remaining']]
    for j,label in enumerate(['a','b','G','L','H','L-G','3b-a']):
        if j==5:continue
        v=[(3*row[1]-row[0]if j==6 else row[j]) for row in pot]
        counts=[]
        for lower in [True,False]:
            dat=[]
            for h in range(min(v),max(v)+1):
                drop=sum((x<h if lower else x>h)for x in v)
                row=[tag,L,label,'minimum' if lower else 'maximum',h,drop,round(100*drop/L,3),L-drop]
                results.append(row)
                dat.append((h,drop))
            if not lower:dat.reverse()
            counts.append([next(((h,d)for h,d in dat if d*100>=L*r),None) for r in [10,25,50]])
        print(label,counts)
    return results
if __name__=='__main__':
    p=simulate(pot,'cutoff-18')
    final=[tuple(map(int,row))for row in list(csv.reader((base/'Pi200-allowed.csv').open()))[1:]]
    if final!=pot:p.extend(simulate(final,'latest')[1:])
    with (base/'Pi200-sensitivity.csv').open('w')as f:csv.writer(f,lineterminator='\n').writerows(p)
