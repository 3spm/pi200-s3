"""Combine the sigma calculation and the new rank cuts."""
from split import *
import subprocess
def main():
    cdir=BASE/'batch_20261215/c17'
    fresh=subprocess.check_output([sys.executable,'-B',str(cdir/'verify.py')])
    proof=json.loads(fresh)
    assert proof==json.loads((cdir/'result.json').read_text())
    assert proof['bit128_of_d3_on_U202_15']==[0]*7
    assert rank(proof['nu_cone_test_zero_on']+[proof['eta_cone_bit2_zero_on']])==7
    import c17
    from tempfile import TemporaryDirectory
    from contextlib import redirect_stdout
    from io import StringIO
    with TemporaryDirectory() as d,redirect_stdout(StringIO()):
        old=c17.HERE
        try:
            c17.HERE=Path(d)
            c17.check()
        finally:
            c17.HERE=old
    stats=check(with17=True)
    for z in ('primary','mixed'):
        print(z,{k:x for k,x in stats[z].items() if isinstance(x,int)})
    assert stats['tests']==[1,3,2,1,1,1,1]
    assert (stats['mixed']['max_b'],stats['mixed']['max_H'])==(27,93)
    assert stats['mixed']['min_a_at_L0']==15
    Path(__file__).with_suffix('.json').write_text(json.dumps(stats,indent=2)+'\n')
if __name__=='__main__':main()
