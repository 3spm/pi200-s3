"""Share independent ordinary d3 rows and label the source of every addition."""
from report_hidden import *
from family import Affine
from pathlib import Path
def core():
    t=combine(False)
    stages=[('ordinary',431),('coefficient_and_primary',431+len(t.extra))]
    for p in sorted(CERT.glob('left-hidden*.json')):
        if '-8-' in p.name:
            apply_equations(t,p,False)
            stages.append((p.name,431+len(t.extra)))
    # projection comprises exactly pivots at or below bit 6382
    data={k:r for k,r in t.system.pivots.items()if k<=6382}
    assert len(data)==431+len(t.extra)
    out=dict(scope='Conditional on inherited hypotheses. The last left-hidden terms also assume the suspension-composition mixed comparison. Independent of selected assignments and loss branches.',
        xor=[hex(r)for k,r in sorted(data.items())],
        stages=stages,additions=[dict(source=list(tag),row=hex(v))for tag,v in t.extra])
    name=BASE/'swarm/core.json'
    name.with_suffix('.tmp').write_text(json.dumps(out,indent=1)+'\n')
    name.with_suffix('.tmp').replace(name)
    print('shared',len(data),'different',len([r for r in data.values() if dot(t.point,r)]))
    print('endpoint lock',lock(t))
if __name__=='__main__':core()
