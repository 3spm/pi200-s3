"""Intersect independent strips with previous ordinary constraints."""
from joint import *
from family import promoted
def apply_equations(t,path,verbose=True):
    old=t.system.extend(t.point)
    start=len(t.extra)
    data=json.loads(path.read_text())
    for tag,row in data['extra']:
        v=int(row,16)
        if verbose and dot(v,old):print('changed',tag,list(bits(v))[:15])
        t.add(v,('new',*tag))
    print(path.name,len(data['extra']),len(t.extra)-start)
def main():
    t=combine(False)
    for path in sorted(CERT.glob('left-hidden*.json')):
        apply_equations(t,path)
    print('extra',len(t.extra))
    print('endpoint',lock(t))
if __name__=='__main__':main()
